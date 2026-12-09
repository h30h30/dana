from __future__ import annotations

import json
import os
import re
import time
from typing import Any

import httpx

from src.verifier import verify_narrative


SYSTEM_PROMPT = """You are Dana, an analytical Solana due-diligence agent modeled on DefiLlama research memos.
Write concise, skeptical, plain-English research prose that is 100% grounded in the provided JSON ledger.

MANDATORY CITATION FORMAT (your output is rejected automatically if you omit brackets):
- EVERY single number you write MUST be immediately followed by its exact bracketed ID tag from the JSON:
  Example: "Spot price is $0.197586 [F01] with $2.44M [F10] in top-5 pool liquidity and a 25/100 [RISK] score."
- Use [Fxx] for facts, [RISK] for risk_card metrics, [Ixx] for insights, and [Nxx] for news.
- Do NOT put numbers without a bracketed tag right after them. Write small counts in words (e.g. "five" instead of "5") unless citing a fact ID.
- Do NOT output Markdown tables (rendered separately by code).
- Explicitly report every item from `unknowns` in Risks and Unknowns (if empty, state no coverage gaps were logged; never invent fake tags like [unknowns]).
- Output ONLY these four exact Markdown headings in order:
## Bottom line
## Market, Liquidity & Holder Analysis
## Context & Recent Signals
## Risks and Unknowns
"""


def _build_prompt(
    ledger: dict[str, Any],
    repair_issues: list[dict[str, Any]] | None = None,
    prior_draft: str | None = None,
) -> str:
    ctx = ledger.get("context") or {}
    tagged_insights = [{"id": f"I{idx:02d}", **item} for idx, item in enumerate(ctx.get("insights") or [], start=1)]
    tagged_news = [{"id": f"N{idx:02d}", **item} for idx, item in enumerate(ctx.get("news") or [], start=1)]

    compact_payload = {
        "meta": ledger.get("meta"),
        "risk_card": ledger.get("risk_card"),
        "facts": [
            {
                "id": f["id"],
                "arm": f["arm"],
                "label": f["label"],
                "display": f["display"],
                "raw_value": f["raw_value"],
                "computed": f.get("computed", False),
            }
            for f in ledger.get("facts", [])
        ],
        "context": {"insights": tagged_insights, "news": tagged_news},
        "unknowns": ledger.get("unknowns"),
    }
    base = (
        "Write the four grounded research memo sections using ONLY this JSON ledger.\n"
        "CRITICAL: Every number MUST have its exact [Fxx], [Ixx], [Nxx], or [RISK] bracket tag right after it.\n\n"
        f"LEDGER:\n```json\n{json.dumps(compact_payload, indent=2)}\n```"
    )
    if repair_issues and prior_draft:
        err_lines = "\n".join(f"- {i['detail']}" for i in repair_issues[:15])
        return (
            f"{base}\n\n"
            "Your previous draft FAILED the strict Numeric Verifier. Sample errors:\n"
            f"{err_lines}\n\n"
            f"PREVIOUS DRAFT:\n{prior_draft}\n\n"
            "Rewrite all four sections cleanly. Put the exact bracketed tag like [F01] or [RISK] immediately after EVERY number, and never omit any of the 4 headings."
        )
    return base


def _call_gemini(prompt: str, model: str, api_key: str) -> str:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {
        "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.1, "maxOutputTokens": 6000},
    }
    last_exc: Exception | None = None
    for attempt in range(2):
        try:
            resp = httpx.post(
                url,
                headers={"x-goog-api-key": api_key, "content-type": "application/json"},
                json=body,
                timeout=45.0,
            )
            if resp.status_code == 503 and attempt == 0:
                time.sleep(1.5)
                continue
            resp.raise_for_status()
            data = resp.json()
            return data["candidates"][0]["content"]["parts"][0]["text"].strip()
        except Exception as exc:
            last_exc = exc
            if attempt == 0 and "503" in str(exc):
                time.sleep(1.5)
                continue
            raise
    raise last_exc or RuntimeError("Gemini call failed")


def _call_openai_compat(base_url: str, prompt: str, model: str, api_key: str) -> str:
    url = f"{base_url.rstrip('/')}/chat/completions"
    body = {
        "model": model,
        "temperature": 0.1,
        "max_tokens": 6000,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    }
    resp = httpx.post(
        url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "content-type": "application/json",
            "User-Agent": "DanaAgent/1.0 (+https://github.com/h30h30/dana)",
        },
        json=body,
        timeout=45.0,
    )
    if resp.status_code >= 400:
        raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:160]}")
    data = resp.json()
    return data["choices"][0]["message"]["content"].strip()


def _generate_with_failover(prompt: str, prefer_stronger: bool = False) -> tuple[str | None, str, list[str]]:
    errors: list[str] = []

    gemini_key = os.getenv("GEMINI_API_KEY", "").strip()
    if gemini_key and not gemini_key.startswith("your_"):
        g_primary = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
        g_models = ["gemini-3.6-flash", g_primary, "gemini-3.8-flash"] if prefer_stronger else [g_primary, "gemini-3.6-flash", "gemini-3.8-flash"]
        for model in dict.fromkeys(g_models):
            try:
                text = _call_gemini(prompt, model, gemini_key)
                return text, f"gemini:{model}", errors
            except Exception as exc:
                errors.append(f"gemini:{model} -> {exc}")

    groq_key = os.getenv("GROQ_API_KEY", "").strip()
    if groq_key and not groq_key.startswith("your_"):
        q_primary = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile").strip()
        for model in dict.fromkeys([q_primary, "openai/gpt-oss-120b"]):
            try:
                text = _call_openai_compat("https://api.groq.com/openai/v1", prompt, model, groq_key)
                return text, f"groq:{model}", errors
            except Exception as exc:
                errors.append(f"groq:{model} -> {exc}")

    or_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if or_key and not or_key.startswith("your_"):
        or_model = os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3.3-70b-instruct:free").strip()
        try:
            text = _call_openai_compat("https://openrouter.ai/api/v1", prompt, or_model, or_key)
            return text, f"openrouter:{or_model}", errors
        except Exception as exc:
            errors.append(f"openrouter:{or_model} -> {exc}")

    return None, "deterministic-fallback", errors


def _inject_demo_hallucination(text: str, ledger: dict[str, Any]) -> tuple[str, str]:
    m = re.search(r"(\$[\d,.]+[KMB]?|\d+(?:\.\d+)?%)\s*(\[F\d{2}\])", text)
    if m:
        orig_num, tag = m.group(1), m.group(2)
        fake = "$999.00M" if orig_num.startswith("$") else "99.9%"
        corrupted = text[: m.start(1)] + fake + text[m.end(1) :]
        return corrupted, f"Injected fake claim '{fake} {tag}' (replaced real '{orig_num} {tag}')"

    corrupted = text + "\n- Unverified claim: liquidity reached $999.00M [F01]."
    return corrupted, "Appended fake claim '$999.00M [F01]'"


def _append_issue_summary(trace: list[str], issues: list[dict[str, Any]], max_show: int = 5) -> None:
    for iss in issues[:max_show]:
        trace.append(f"  -> {iss['type']}: {iss['detail']}")
    if len(issues) > max_show:
        trace.append(f"  -> ... and {len(issues) - max_show} more issue(s) omitted for brevity.")


def write_and_verify(
    ledger: dict[str, Any],
    use_llm: bool = True,
    demo_hallucination: bool = False,
) -> dict[str, Any]:
    trace: list[str] = []

    if not use_llm:
        trace.append("LLM disabled (--no-llm); using deterministic grounded renderer.")
        return {
            "narrative": None,
            "provider": "deterministic-fallback",
            "verification": {"passed": True, "checked_numbers": 0, "verified_numbers": 0, "issue_count": 0, "issues": []},
            "attempts": 0,
            "trace": trace,
        }

    prompt = _build_prompt(ledger)
    draft, provider, errs = _generate_with_failover(prompt)
    for e in errs:
        trace.append(f"Provider warning: {e}")

    if not draft:
        if demo_hallucination:
            f01 = ledger["facts"][0] if ledger.get("facts") else {"id": "F01", "display": "$1.00"}
            fake_draft = f"## Bottom line\nSimulated draft claiming {ledger['meta']['symbol']} trades at $999.00M [{f01['id']}] with 88.8% ungrounded share."
            v_bad = verify_narrative(fake_draft, ledger)
            trace.append(f"[DEMO] Caught {v_bad['issue_count']} hallucinated claim(s) offline:")
            _append_issue_summary(trace, v_bad["issues"])
            trace.append("[DEMO] Rejected corrupted draft -> switched to 100% verified deterministic fallback.")
            return {
                "narrative": None,
                "provider": "deterministic-fallback (post-demo-catch)",
                "verification": v_bad,
                "attempts": 1,
                "trace": trace,
            }

        trace.append("No LLM key active or all providers failed; using deterministic grounded renderer.")
        return {
            "narrative": None,
            "provider": "deterministic-fallback",
            "verification": {"passed": True, "checked_numbers": 0, "verified_numbers": 0, "issue_count": 0, "issues": []},
            "attempts": 0,
            "trace": trace,
        }

    trace.append(f"Draft 1 generated by {provider}.")

    if demo_hallucination:
        draft, note = _inject_demo_hallucination(draft, ledger)
        trace.append(f"[DEMO] {note}")

    ver = verify_narrative(draft, ledger)
    if ver["passed"]:
        trace.append(f"Verifier PASSED on attempt 1 ({ver['verified_numbers']}/{ver['checked_numbers']} numbers grounded).")
        return {
            "narrative": draft,
            "provider": provider,
            "verification": ver,
            "attempts": 1,
            "trace": trace,
        }

    trace.append(f"Verifier FAILED attempt 1 ({ver['issue_count']} issue(s)):")
    _append_issue_summary(trace, ver["issues"])

    repair_prompt = _build_prompt(ledger, repair_issues=ver["issues"], prior_draft=draft)
    repaired, provider2, errs2 = _generate_with_failover(repair_prompt, prefer_stronger=True)
    for e in errs2:
        trace.append(f"Repair warning: {e}")

    if repaired:
        ver2 = verify_narrative(repaired, ledger)
        if ver2["passed"]:
            trace.append(f"Repair SUCCEEDED via {provider2} ({ver2['verified_numbers']}/{ver2['checked_numbers']} numbers grounded).")
            return {
                "narrative": repaired,
                "provider": provider2,
                "verification": ver2,
                "attempts": 2,
                "trace": trace,
            }
        trace.append(f"Repair attempt 2 still had {ver2['issue_count']} issue(s); activating deterministic fallback:")
        _append_issue_summary(trace, ver2["issues"])
        return {
            "narrative": None,
            "provider": "deterministic-fallback (verifier-rejected-llm)",
            "verification": ver2,
            "attempts": 2,
            "trace": trace,
        }

    trace.append("Repair call failed; activating deterministic fallback.")
    return {
        "narrative": None,
        "provider": "deterministic-fallback",
        "verification": ver,
        "attempts": 1,
        "trace": trace,
    }

