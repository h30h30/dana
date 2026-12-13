from __future__ import annotations
import os

import html
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

from src.cg_client import CoinGeckoClient
from src.collector import DanaCollector
from src.renderer import render_markdown_report
from src.resolver import format_suggestions_text, resolve_token_input
from src.risk_engine import evaluate_risk
from src.scout import discover_solana_candidates
from src.task_manager import TaskManager, parse_natural_task
from src.web_renderer import render_html_report
from src.writer import write_and_verify


QUERY_TOKEN_RE = re.compile(r"^\$?[A-Za-z0-9]{2,44}$")

BOT_COMMANDS = [
    {"command": "start", "description": "Welcome screen & quick-action menu"},
    {"command": "help", "description": "Full guide & plain-English examples"},
    {"command": "audit", "description": "Audit any Solana token (e.g. /audit SOL, MEW, ...)"},
    {"command": "why", "description": "Why did a token move? (e.g. /why SOL, MEW, ...)"},
    {"command": "scout", "description": "Scan trending Solana pools via CoinGecko Megafilter"},
    {"command": "schedule", "description": "Recurring report (e.g. /schedule 09:00 SOL)"},
    {"command": "watch", "description": "Conditional alert (e.g. /watch BONK 10%)"},
    {"command": "tasks", "description": "View your active scheduled tasks & watch rules"},
    {"command": "run", "description": "Trigger a saved task right now (e.g. /run 1)"},
    {"command": "cancel", "description": "Remove an active task (e.g. /cancel 1)"},
]

BOT_SHORT_DESCRIPTION = (
    "🐙 Dana — Autonomous Solana due-diligence, pool scout & pre-trade guard agent. "
    "Powered by CoinGecko API, Solana RPC & Jupiter."
)

BOT_DESCRIPTION = (
    "🐙 Meet Dana — your grounded Solana Due-Diligence & Pre-Trade Guard Agent.\n\n"
    "• 8-Arm Token Audits: CoinGecko Pro Onchain, Solana Mainnet RPC (mint/freeze checks) & live Jupiter quotes.\n"
    "• Zero Hallucination Policy: Every number is verified against raw JSON facts before posting.\n"
    "• Autonomous Scout & Alerts: Schedule daily memos or set silent watch rules (e.g. 'watch BONK 10%').\n\n"
    "Tap START below to open the quick menu."
)

QUICK_KEYBOARD = {
    "keyboard": [
        [{"text": "🔎 Audit Token"}, {"text": "📡 Scout Pools"}],
        [{"text": "📋 My Tasks"}, {"text": "❓ Help & Guide"}],
    ],
    "resize_keyboard": True,
    "is_persistent": True,
    "input_field_placeholder": "Any Solana ticker (SOL, MEW, ...), mint, or 'watch ...'",
}


def _esc(val: Any) -> str:
    return html.escape(str(val or ""))


def build_why_moved_note(ledger: dict[str, Any], html_mode: bool = False) -> str:
    meta = ledger["meta"]
    rc = ledger["risk_card"]
    facts = {f["label"].lower(): f for f in ledger.get("facts", [])}

    def pick(sub: str) -> str:
        for k, f in facts.items():
            if sub in k:
                return f"{f['display']} [{f['id']}]"
        return "N/A"

    price = pick("spot price")
    chg = pick("24h price change")
    vol = pick("24h dex volume")
    buys = pick("buy transaction share")
    gap = pick("jupiter quote vs coingecko")
    ctx = ledger.get("context") or {}
    insights = ctx.get("insights") or []
    news = ctx.get("news") or []

    if html_mode:
        lines = [
            f"🐙 <b>Dana — Why Did {_esc(meta['symbol'])} Move?</b>",
            f"Mint: <code>{_esc(meta['token_address'])}</code>",
        ]
        if meta.get("is_native_sol_dual"):
            lines.append("ℹ️ <i>Dual view: Native SOL global market + WSOL on-chain DEX pools.</i>")
        lines.extend([
            f"• Price: <b>{_esc(price)}</b> | 24h Pool Move: <b>{_esc(chg)}</b>",
            f"• 24h DEX Volume: <b>{_esc(vol)}</b> | Orderflow: <b>{_esc(buys)}</b>",
            f"• Risk: <b>{rc['score']}/100 ({_esc(rc['level'])})</b> | Guard: <b>{_esc(rc.get('execution_guard'))}</b> | Jupiter Gap: <b>{_esc(gap)}</b>",
            "",
            "<b>Grounded Drivers (CoinGecko Insights &amp; News):</b>",
        ])
        if insights:
            for idx, item in enumerate(insights[:3], start=1):
                lines.append(f"• <code>[I{idx:02d}]</code> {_esc(item.get('title'))}")
        else:
            lines.append("• CoinGecko AI Insights: None returned for this token.")

        if news:
            for idx, item in enumerate(news[:2], start=1):
                lines.append(f"• <code>[N{idx:02d}]</code> ({_esc(item.get('source'))}) {_esc(item.get('title'))}")
        else:
            lines.append("• CoinGecko News: No recent articles matched this token.")

        if not insights and not news:
            lines.append("• Note: No verified news/insight catalyst found; movement appears driven by on-chain DEX flow only.")

        lines.append("")
        lines.append("<i>Data powered by CoinGecko API · On-chain checks via Solana RPC &amp; Jupiter</i>")
        return "\n".join(lines)

    lines = [
        f"🐙 **Dana — Why Did {meta['symbol']} Move?**",
        f"Mint: `{meta['token_address']}`",
        f"• Price: **{price}** | 24h Pool Move: **{chg}**",
        f"• 24h DEX Volume: **{vol}** | Orderflow: **{buys}**",
        f"• Risk: **{rc['score']}/100 ({rc['level']})** | Guard: **{rc.get('execution_guard')}** | Jupiter Gap: **{gap}**",
        "",
        "**Grounded Drivers (CoinGecko Insights & News):**",
    ]
    if insights:
        for idx, item in enumerate(insights[:3], start=1):
            lines.append(f"• [I{idx:02d}] {item.get('title')}")
    else:
        lines.append("• CoinGecko AI Insights: None returned for this token.")
    if news:
        for idx, item in enumerate(news[:2], start=1):
            lines.append(f"• [N{idx:02d}] ({item.get('source')}) {item.get('title')}")
    else:
        lines.append("• CoinGecko News: No recent articles matched this token.")
    lines.append("")
    lines.append("Data powered by CoinGecko API · On-chain checks via Solana RPC & Jupiter")
    return "\n".join(lines)


def build_telegram_summary(ledger: dict[str, Any], write_res: dict[str, Any]) -> str:
    meta = ledger["meta"]
    rc = ledger["risk_card"]
    ver = write_res["verification"]
    guard = rc.get("execution_guard", "CAUTION")
    swap_url = (ledger.get("solana_execution") or {}).get("swap_url") or ""

    facts_list = ledger.get("facts", [])

    def find_fact(substr: str) -> str:
        for f in facts_list:
            if substr in f["label"].lower():
                return f"{f['display']} [{f['id']}]"
        return "N/A"

    guard_icon = {"ALLOW": "🟢", "CAUTION": "🟡", "BLOCK": "🔴"}.get(guard, "⚪")
    ver_line = (
        f"✅ {ver['verified_numbers']}/{ver['checked_numbers']} numbers verified ({_esc(write_res['provider'])})"
        if write_res["narrative"]
        else f"🛡️ Deterministic grounded template ({_esc(write_res['provider'])})"
    )

    lines = [
        f"🐙 <b>Dana Research Memo: {_esc(meta['name'])} ({_esc(meta['symbol'])})</b>",
        f"{guard_icon} Risk: <b>{rc['score']}/100 ({_esc(rc['level'])})</b> | Guard: <b>{_esc(guard)}</b>",
        f"Arms Active: <code>{_esc(meta['arms_active'])}</code>",
    ]
    if meta.get("is_native_sol_dual"):
        lines.append("ℹ️ <i>Covers BOTH Native SOL (L1 market/supply) &amp; WSOL (Solana DEX pools/Jupiter).</i>")
    lines.extend([
        "",
        f"• Spot Price: <code>{_esc(find_fact('spot price'))}</code>",
        f"• 24h DEX Volume: <code>{_esc(find_fact('24h dex volume'))}</code>",
        f"• Top-5 Pool Liquidity: <code>{_esc(find_fact('combined liquidity'))}</code>",
        f"• Top-10 Untagged Holders: <code>{_esc(find_fact('untagged'))}</code>",
        f"• Mint / Freeze Auth: <code>{_esc(find_fact('mintauthority'))}</code> / <code>{_esc(find_fact('freezeauthority'))}</code>",
        f"• Jupiter $1k Quote Gap: <code>{_esc(find_fact('jupiter quote vs'))}</code>",
        "",
        f"Audit: {ver_line}",
    ])
    if guard == "BLOCK":
        reasons = ", ".join(rc.get("block_reasons") or ["High deterministic risk"])
        lines.append(f"⛔ Swap blocked: {_esc(reasons)}")
    elif swap_url:
        lines.append(f'🔗 <a href="{_esc(swap_url)}">Open Verified Swap on Jupiter</a>')

    lines.append("")
    lines.append("📊 <b>Open the attached HTML memo</b> for interactive 30-day volume/price charts and clickable <code>[Fxx]</code> citations.")
    lines.append("<i>Data powered by CoinGecko API</i>")
    return "\n".join(lines)


class DanaTelegramBot:
    def __init__(self, token: str, default_chat_id: str | None = None) -> None:
        self.token = token
        self.base_url = f"https://api.telegram.org/bot{token}"
        self.default_chat_id = default_chat_id
        self.http = httpx.Client(timeout=40.0)
        self.tasks = TaskManager()
        self.offset = 0
        self.alerted_mints: set[str] = set()
        self.last_user_req: dict[str, float] = {}
        self.user_cooldown_sec: int = int(os.getenv("BOT_USER_COOLDOWN_SEC", "20"))

    def setup_bot_profile(self) -> None:
        """Automatically configures Telegram /menu commands, bio, and pre-start description."""
        try:
            self.http.post(f"{self.base_url}/setMyCommands", json={"commands": BOT_COMMANDS})
            self.http.post(
                f"{self.base_url}/setChatMenuButton",
                json={"menu_button": {"type": "commands"}},
            )
            self.http.post(
                f"{self.base_url}/setMyShortDescription",
                json={"short_description": BOT_SHORT_DESCRIPTION},
            )
            self.http.post(
                f"{self.base_url}/setMyDescription",
                json={"description": BOT_DESCRIPTION},
            )
            print("[Dana Bot] Telegram menu commands, bio, and welcome description synced.")
        except Exception as exc:
            print(f"[Dana Bot] Profile sync warning: {exc}")

    def send_message(
        self,
        chat_id: str | int,
        text: str,
        parse_mode: str | None = "HTML",
        reply_markup: dict[str, Any] | None = None,
    ) -> None:
        payload: dict[str, Any] = {"chat_id": chat_id, "text": text[:4000], "disable_web_page_preview": True}
        if parse_mode:
            payload["parse_mode"] = parse_mode
        if reply_markup:
            payload["reply_markup"] = reply_markup
        resp = self.http.post(f"{self.base_url}/sendMessage", json=payload)
        if resp.status_code != 200 and parse_mode:
            payload.pop("parse_mode", None)
            self.http.post(f"{self.base_url}/sendMessage", json=payload)

    def answer_callback(self, callback_id: str, text: str = "") -> None:
        try:
            self.http.post(
                f"{self.base_url}/answerCallbackQuery",
                json={"callback_query_id": callback_id, "text": text[:180]},
            )
        except Exception:
            pass

    def send_document(self, chat_id: str | int, file_path: Path, caption: str = "") -> None:
        with file_path.open("rb") as fh:
            self.http.post(
                f"{self.base_url}/sendDocument",
                data={"chat_id": str(chat_id), "caption": caption[:900]},
                files={"document": (file_path.name, fh, "text/html")},
            )

    def _send_welcome(self, chat_id: str | int) -> None:
        text = (
            "🐙 <b>Welcome to Dana — Solana Due-Diligence &amp; Pre-Trade Guard Agent</b>\n\n"
            "I audit Solana tokens using <b>CoinGecko Pro Onchain API</b>, direct <b>Solana Mainnet RPC</b> "
            "(mint/freeze checks), and live <b>Jupiter Swap quotes</b>—and verify every number against raw JSON facts.\n\n"
            "<b>Quick Start:</b>\n"
            "• Just type any Solana ticker (<code>SOL</code>, <code>BONK</code>, ...) or paste any SPL mint address.\n"
            "• Tap a quick button below, or open the <b>Menu</b> button for all commands.\n"
            "• Give me autonomous tasks in plain English:\n"
            "  ↳ <code>Every day at 09:00 audit SOL</code>\n"
            "  ↳ <code>Watch BONK 10%</code>\n\n"
            "<i>Advisory guard only — Dana never holds keys or signs trades. Data powered by CoinGecko API.</i>"
        )
        self.send_message(chat_id, text, reply_markup=QUICK_KEYBOARD)

    def _send_help(self, chat_id: str | int) -> None:
        text = (
            "❓ <b>Dana Command Guide &amp; Examples</b>\n\n"
            "<b>1. Instant Token Research</b>\n"
            "• <code>SOL</code>, <code>MEW</code>, ... or <code>Audit &lt;token&gt;</code> — Full grounded audit + 30d SVG charts\n"
            "• <code>/audit &lt;ticker or mint&gt;</code> — Works on any Solana SPL token + Numeric Verifier + Guard\n"
            "• <code>/why &lt;token&gt;</code> (e.g. <code>/why SOL</code>, <code>/why MEW</code>, ...) — Why did it move?\n"
            "• <code>/scout</code> — Scan trending Solana pools via Megafilter &amp; audit the top pick\n\n"
            "<b>2. Autonomous Scheduled Tasks</b>\n"
            "• <code>/schedule 09:00 SOL</code> — Daily SOL memo at 09:00\n"
            "• <code>/schedule 20:00 scout</code> — Daily Solana ecosystem Megafilter brief\n"
            "• <code>/schedule 60m JUP</code> — Recurring interval audit\n\n"
            "<b>3. Silent Watch Rules (Event-Driven Alerts)</b>\n"
            "• <code>/watch BONK 10%</code> — Alerts only if 24h move &gt;= 10% or Guard turns BLOCK\n"
            "• Plain English works too: <code>every day at 09:00 audit SOL</code> or <code>watch WIF 15%</code>\n\n"
            "<b>4. Manage Your Tasks</b>\n"
            "• <code>/tasks</code> — View all active tasks &amp; IDs\n"
            "• <code>/run &lt;id&gt;</code> — Run any saved task immediately\n"
            "• <code>/cancel &lt;id&gt;</code> — Delete a task\n\n"
            "<i>Tip: Typos like <code>JUPIT</code> return smart Solana suggestions automatically.</i>"
        )
        inline = {
            "inline_keyboard": [
                [
                    {"text": "🔎 Sample Audit (SOL)", "callback_data": "cmd:audit:SOL"},
                    {"text": "📡 Try Scout Pools", "callback_data": "cmd:scout"},
                ],
                [
                    {"text": "❓ Sample Why (JUP)", "callback_data": "cmd:why:JUP"},
                    {"text": "📋 View My Tasks", "callback_data": "cmd:tasks"},
                ],
            ]
        }
        self.send_message(chat_id, text, reply_markup=inline)

    def _audit_and_send(
        self,
        chat_id: str | int,
        token_query: str,
        use_llm: bool = True,
        header_note: str | None = None,
    ) -> dict[str, Any] | None:
        if header_note is None and self.user_cooldown_sec > 0:
            now_t = time.monotonic()
            key = str(chat_id)
            elapsed = now_t - self.last_user_req.get(key, 0.0)
            if elapsed < self.user_cooldown_sec:
                wait_s = max(1, int(self.user_cooldown_sec - elapsed))
                self.send_message(
                    chat_id,
                    f"⏳ Cooldown active to protect shared API quota. Please wait <b>{wait_s}s</b> and try again.\n"
                    f"<i>Data powered by CoinGecko API</i>",
                )
                return None
            self.last_user_req[key] = now_t

        client = CoinGeckoClient()
        try:
            res = resolve_token_input(token_query, client)
            if not res["ok"]:
                self.send_message(chat_id, format_suggestions_text(res, html_mode=True))
                return None
            mint = res["mint"]
            label = res.get("symbol") or mint[:8]
            prefix = f"{header_note}\n" if header_note else ""
            self.send_message(
                chat_id,
                f"{prefix}🐙 Dana is auditing <b>{_esc(label)}</b> (<code>{_esc(mint)}</code>) across CoinGecko, Solana RPC &amp; Jupiter...\n"
                "<i>⏳ Usually takes ~30–90s (up to ~2 min on a fresh uncached token).</i>",
            )
            try:
                self.http.post(
                    f"{self.base_url}/sendChatAction",
                    json={"chat_id": chat_id, "action": "typing"},
                    timeout=5.0,
                )
            except Exception:
                pass
            ledger = DanaCollector(client).collect(mint)
            ledger["risk_card"] = evaluate_risk(ledger)
        except Exception as exc:
            err_low = str(exc).lower()
            if any(k in err_low for k in ("401", "403", "429", "unauthorized", "api key", "rate limit", "expired")):
                self.send_message(
                    chat_id,
                    "⚠️ <b>Live API demo key is rate-limited or expired.</b>\n\n"
                    "You can inspect verified Solana memos &amp; interactive charts anytime at:\n"
                    "🌐 https://h30h30.github.io/dana/\n\n"
                    "Or verify Dana offline with zero keys:\n"
                    "<code>python main.py report --dry-run --demo-hallucination --open</code>\n\n"
                    "<i>Data powered by CoinGecko API</i>",
                )
            else:
                self.send_message(
                    chat_id,
                    f"⚠️ Temporary error auditing <b>{_esc(token_query)}</b>: <code>{_esc(str(exc)[:180])}</code>\n"
                    f"Live archive: https://h30h30.github.io/dana/\n"
                    f"<i>Data powered by CoinGecko API</i>",
                )
            return None
        finally:
            client.close()

        write_res = write_and_verify(ledger, use_llm=use_llm)
        md = render_markdown_report(ledger, write_res)
        html_doc = render_html_report(ledger, write_res)

        sym = (ledger["meta"]["symbol"] or "token").lower()
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / f"report_{sym}.md").write_text(md, encoding="utf-8")
        html_path = out_dir / f"report_{sym}.html"
        html_path.write_text(html_doc, encoding="utf-8")

        summary = build_telegram_summary(ledger, write_res)
        self.send_message(chat_id, summary)
        self.send_document(chat_id, html_path, caption=f"Dana Interactive Report + Charts — {ledger['meta']['symbol']}")
        return ledger

    def _run_scout_cycle(
        self,
        chat_id: str | int,
        autonomous: bool = False,
        move_threshold_pct: float = 15.0,
        use_llm: bool = True,
    ) -> None:
        client = CoinGeckoClient()
        try:
            disc = discover_solana_candidates(client, sort="h24_trending", limit=5)
            if not disc["ok"] or not disc["candidates"]:
                if not autonomous:
                    self.send_message(chat_id, f"Scout returned no candidates: {_esc(disc.get('error'))}")
                return

            cands = disc["candidates"]
            header = "🤖 <b>Dana Autonomous Solana Scout Brief</b>" if autonomous else "🐙 <b>Dana Solana Megafilter Scout</b>"
            lines = [header, f"Scanned {disc['total_pools_scanned']} Solana pools:"]
            for idx, c in enumerate(cands, start=1):
                lines.append(
                    f"{idx}. <b>{_esc(c['symbol'])}</b> (<code>{_esc(c['dex'])}</code>) | Liq <code>${c['reserve_usd']:,.0f}</code> | "
                    f"Vol <code>${c['volume_24h_usd']:,.0f}</code> | 24h <code>{c['price_change_24h_pct']:+.1f}%</code>"
                )
            lines.append("\n<i>Data powered by CoinGecko API</i>")
            self.send_message(chat_id, "\n".join(lines))

            pick = cands[0]
            if autonomous:
                movers = [
                    c for c in cands
                    if abs(c["price_change_24h_pct"]) >= move_threshold_pct and c["mint"] not in self.alerted_mints
                ]
                if movers:
                    pick = movers[0]
                elif pick["mint"] in self.alerted_mints:
                    return
                self.alerted_mints.add(pick["mint"])

            ledger = DanaCollector(client).collect(pick["mint"])
            ledger["risk_card"] = evaluate_risk(ledger)
        finally:
            client.close()

        write_res = write_and_verify(ledger, use_llm=use_llm)
        html_doc = render_html_report(ledger, write_res)
        sym = (ledger["meta"]["symbol"] or "token").lower()
        html_path = Path("output") / f"report_{sym}.html"
        html_path.parent.mkdir(parents=True, exist_ok=True)
        html_path.write_text(html_doc, encoding="utf-8")

        if autonomous and abs(pick["price_change_24h_pct"]) >= move_threshold_pct:
            self.send_message(chat_id, build_why_moved_note(ledger, html_mode=True))
        self.send_message(chat_id, build_telegram_summary(ledger, write_res))
        self.send_document(chat_id, html_path, caption=f"Dana Autonomous Audit + Charts — {ledger['meta']['symbol']}")

    def _execute_task(self, task: dict[str, Any], use_llm: bool = True, manual_trigger: bool = False) -> None:
        chat_id = task["chat_id"]
        kind = task["kind"]
        target = task["target"]
        tid = task["id"]

        if kind in ("daily_scout", "interval_scout"):
            self._run_scout_cycle(chat_id, autonomous=not manual_trigger, use_llm=use_llm)
            self.tasks.mark_ran(tid, alerted=True)
            return

        if kind in ("daily_audit", "interval_audit"):
            hdr = f"⏰ <b>Scheduled Task #{tid}</b> ({_esc(task['schedule_spec'])})"
            ledger = self._audit_and_send(chat_id, target, use_llm=use_llm, header_note=hdr)
            guard = (ledger or {}).get("risk_card", {}).get("execution_guard", "")
            self.tasks.mark_ran(tid, alerted=True, guard=guard)
            return

        if kind == "watch_token":
            client = CoinGeckoClient()
            try:
                res = resolve_token_input(target, client)
                if not res["ok"]:
                    self.tasks.mark_ran(tid)
                    return
                ledger = DanaCollector(client).collect(res["mint"])
                ledger["risk_card"] = evaluate_risk(ledger)
            finally:
                client.close()

            rc = ledger["risk_card"]
            guard = rc.get("execution_guard", "CAUTION")
            chg = float((ledger.get("metrics_internal") or {}).get("price_change_24h_pct") or 0.0)
            thresh = float(task.get("threshold_pct") or 10.0)
            prev_guard = task.get("last_guard") or ""

            move_hit = abs(chg) >= thresh
            guard_degraded = guard == "BLOCK" and prev_guard != "BLOCK"
            cooldown_ok = (time.time() - float(task.get("last_alert_ts") or 0.0)) >= 3600

            if manual_trigger or ((move_hit or guard_degraded) and cooldown_ok):
                reasons = []
                if move_hit:
                    reasons.append(f"24h move {chg:+.2f}% >= {thresh:.1f}%")
                if guard_degraded:
                    reasons.append("Pre-Trade Guard escalated to BLOCK")
                if manual_trigger and not reasons:
                    reasons.append(f"manual check (24h move {chg:+.2f}%, guard {guard})")

                write_res = write_and_verify(ledger, use_llm=use_llm)
                html_doc = render_html_report(ledger, write_res)
                sym = (ledger["meta"]["symbol"] or "token").lower()
                html_path = Path("output") / f"report_{sym}.html"
                html_path.parent.mkdir(parents=True, exist_ok=True)
                html_path.write_text(html_doc, encoding="utf-8")

                self.send_message(
                    chat_id,
                    f"🚨 <b>Dana Watch Alert #{tid} — {_esc(ledger['meta']['symbol'])}</b>\n"
                    f"Trigger: <b>{_esc('; '.join(reasons))}</b>\n\n"
                    + build_why_moved_note(ledger, html_mode=True),
                )
                self.send_document(chat_id, html_path, caption=f"Dana Watch Report — {ledger['meta']['symbol']}")
                self.tasks.mark_ran(tid, alerted=True, guard=guard)
            else:
                self.tasks.mark_ran(tid, alerted=False, guard=guard)

    def _create_schedule_reply(self, chat_id: str | int, spec: str, target: str) -> None:
        res = self.tasks.add_schedule(chat_id, spec, target)
        if not res["ok"]:
            self.send_message(chat_id, f"❌ {_esc(res['error'])}")
            return
        tz = datetime.now().astimezone().tzname() or "local"
        tid = res["id"]
        inline = {
            "inline_keyboard": [[
                {"text": f"▶️ Run #{tid} Now", "callback_data": f"task:run:{tid}"},
                {"text": "📋 All Tasks", "callback_data": "cmd:tasks"},
                {"text": f"🗑️ Cancel #{tid}", "callback_data": f"task:cancel:{tid}"},
            ]]
        }
        self.send_message(
            chat_id,
            f"✅ <b>Scheduled Task #{tid} saved</b>\n"
            f"• Type: <code>{_esc(res['kind'])}</code>\n"
            f"• Target: <b>{_esc(res['target'])}</b>\n"
            f"• Schedule: <code>{_esc(res['schedule_spec'])}</code> ({_esc(tz)})\n\n"
            f"Tap <b>Run Now</b> below or use <code>/run {tid}</code> / <code>/cancel {tid}</code>.",
            reply_markup=inline,
        )

    def _create_watch_reply(self, chat_id: str | int, target: str, threshold: str) -> None:
        client = CoinGeckoClient()
        try:
            r = resolve_token_input(target, client)
            if not r["ok"]:
                self.send_message(chat_id, format_suggestions_text(r, html_mode=True))
                return
            canonical = r.get("symbol") or r["mint"]
        finally:
            client.close()

        res = self.tasks.add_watch(chat_id, canonical, threshold)
        if not res["ok"]:
            self.send_message(chat_id, f"❌ {_esc(res['error'])}")
            return
        tid = res["id"]
        inline = {
            "inline_keyboard": [[
                {"text": f"▶️ Test Watch #{tid}", "callback_data": f"task:run:{tid}"},
                {"text": "📋 All Tasks", "callback_data": "cmd:tasks"},
                {"text": f"🗑️ Cancel #{tid}", "callback_data": f"task:cancel:{tid}"},
            ]]
        }
        self.send_message(
            chat_id,
            f"👁️ <b>Watch Rule #{tid} active for {_esc(res['target'])}</b>\n"
            f"• Rule: <code>{_esc(res['schedule_spec'])}</code>\n"
            f"Dana stays silent until triggered, then automatically sends a grounded 'Why did it move?' alert + HTML memo.",
            reply_markup=inline,
        )

    def _send_tasks_list(self, chat_id: str | int) -> None:
        items = self.tasks.list_tasks(chat_id)
        if not items:
            self.send_message(
                chat_id,
                "📋 No active tasks yet.\n\nTry:\n• <code>/schedule 09:00 SOL</code>\n• <code>/schedule 20:00 scout</code>\n• <code>Watch BONK 10%</code>",
            )
            return
        lines = ["📋 <b>Your Active Dana Agent Tasks</b>"]
        buttons: list[list[dict[str, str]]] = []
        for it in items:
            tid = it["id"]
            lines.append(
                f"• <b>#{tid}</b> [<code>{_esc(it['kind'])}</code>] <b>{_esc(it['target'])}</b> — "
                f"<code>{_esc(it['schedule_spec'])}</code>"
            )
            buttons.append([
                {"text": f"▶️ Run #{tid} ({it['target']})", "callback_data": f"task:run:{tid}"},
                {"text": f"🗑️ Cancel #{tid}", "callback_data": f"task:cancel:{tid}"},
            ])
        self.send_message(chat_id, "\n".join(lines), reply_markup={"inline_keyboard": buttons[:6]})

    def handle_callback(self, chat_id: str | int, callback_id: str, data: str, use_llm: bool = True) -> None:
        self.answer_callback(callback_id, "Running...")
        if data == "cmd:tasks":
            self._send_tasks_list(chat_id)
            return
        if data == "cmd:scout":
            self._run_scout_cycle(chat_id, autonomous=False, use_llm=use_llm)
            return
        if data.startswith("cmd:audit:"):
            self._audit_and_send(chat_id, data.split(":", 2)[2], use_llm=use_llm)
            return
        if data.startswith("cmd:why:"):
            self.handle_text(chat_id, f"/why {data.split(':', 2)[2]}", use_llm=use_llm)
            return
        if data.startswith("task:run:"):
            tid = int(data.split(":", 2)[2])
            self.handle_text(chat_id, f"/run {tid}", use_llm=use_llm)
            return
        if data.startswith("task:cancel:"):
            tid = int(data.split(":", 2)[2])
            self.handle_text(chat_id, f"/cancel {tid}", use_llm=use_llm)
            return

    def handle_text(self, chat_id: str | int, text: str, use_llm: bool = True) -> None:
        t = text.strip()

        # Normalize quick-action buttons & natural commands
        t_clean = re.sub(r"^[^\w/$]+", "", t).strip()
        t_low = t_clean.lower()

        if t_low in ("audit token", "audit", "check", "scan", "analyze", "analyse"):
            self.send_message(
                chat_id,
                "🔎 <b>Audit Any Solana Token</b>\n\n"
                "Send any Solana ticker or SPL mint address (with or without <code>/audit</code>):\n"
                "• Ticker: <code>SOL</code>, <code>MEW</code>, ... (any Solana token)\n"
                "• Natural: <code>Audit MEW</code>, <code>/audit BONK</code>, ...\n"
                "• Mint: paste any SPL contract address (e.g. <code>MEW1gQWJ3nEXg2qgERiKu7FAFj79PHvQVREQUzScPP5</code>)",
                reply_markup=QUICK_KEYBOARD,
            )
            return

        m_slash = re.match(r"^/([A-Za-z]+)(?:@[A-Za-z0-9_]+)?(.*)$", t)
        if m_slash:
            t = f"/{m_slash.group(1).lower()}{m_slash.group(2)}"
        else:
            m_audit = re.fullmatch(r"(?:audit|check|scan|analyze|analyse)\s+(\$?[A-Za-z0-9._-]{2,48})", t_clean, re.I)
            m_why = re.fullmatch(r"why(?:\s+did)?\s+([^\s?]+)(?:\s+move)?\??", t_clean, re.I)
            if m_audit:
                t = f"/audit {m_audit.group(1).strip()}"
            elif m_why:
                t = f"/why {m_why.group(1).strip()}"
            elif t_low in ("scout", "scout pools"):
                t = "/scout"
            elif t_low in ("tasks", "my tasks"):
                t = "/tasks"
            elif t_low in ("help", "guide", "help & guide"):
                t = "/help"

        if t.startswith("/start"):
            self._send_welcome(chat_id)
            return

        if t.startswith("/help"):
            self._send_help(chat_id)
            return

        if t.startswith("/tasks"):
            self._send_tasks_list(chat_id)
            return

        if t.startswith("/cancel"):
            parts = t.split(maxsplit=1)
            if len(parts) < 2 or not parts[1].strip().isdigit():
                self.send_message(chat_id, "Usage: <code>/cancel &lt;task_id&gt;</code> (see IDs via <code>/tasks</code>)")
                return
            tid = int(parts[1].strip())
            ok = self.tasks.cancel_task(chat_id, tid)
            self.send_message(chat_id, f"🗑️ Task #{tid} cancelled." if ok else f"Task #{tid} not found.")
            return

        if t.startswith("/run"):
            parts = t.split(maxsplit=1)
            if len(parts) < 2 or not parts[1].strip().isdigit():
                self.send_message(chat_id, "Usage: <code>/run &lt;task_id&gt;</code> (see IDs via <code>/tasks</code>)")
                return
            tid = int(parts[1].strip())
            task = self.tasks.get_task(tid, chat_id)
            if not task:
                self.send_message(chat_id, f"Task #{tid} not found.")
                return
            self.send_message(chat_id, f"▶️ Running task #{tid} (<b>{_esc(task['target'])}</b>) now...")
            self._execute_task(task, use_llm=use_llm, manual_trigger=True)
            return

        if t.startswith("/schedule"):
            parts = t.split()
            if len(parts) < 3:
                self.send_message(
                    chat_id,
                    "Usage:\n• <code>/schedule 09:00 SOL</code>\n• <code>/schedule 20:00 scout</code>\n• <code>/schedule 60m JUP</code>",
                )
                return
            self._create_schedule_reply(chat_id, parts[1], parts[2])
            return

        if t.startswith("/watch"):
            parts = t.split()
            if len(parts) < 3:
                self.send_message(chat_id, "Usage: <code>/watch BONK 10%</code> or <code>/watch WIF 15%</code>")
                return
            self._create_watch_reply(chat_id, parts[1], parts[2])
            return

        if t.startswith("/scout"):
            self._run_scout_cycle(chat_id, autonomous=False, use_llm=use_llm)
            return

        if t.startswith("/why"):
            parts = t.split(maxsplit=1)
            if len(parts) < 2:
                self.send_message(chat_id, "Usage: <code>/why JUP</code> or <code>/why &lt;mint&gt;</code>")
                return
            client = CoinGeckoClient()
            try:
                res = resolve_token_input(parts[1], client)
                if not res["ok"]:
                    self.send_message(chat_id, format_suggestions_text(res, html_mode=True))
                    return
                self.send_message(chat_id, f"🐙 Checking why <b>{_esc(res.get('symbol') or parts[1])}</b> moved...")
                ledger = DanaCollector(client).collect(res["mint"])
                ledger["risk_card"] = evaluate_risk(ledger)
            finally:
                client.close()
            self.send_message(chat_id, build_why_moved_note(ledger, html_mode=True))
            return

        if t.startswith("/audit"):
            parts = t.split(maxsplit=1)
            if len(parts) < 2:
                self.send_message(chat_id, "Usage: <code>/audit &lt;ticker or mint&gt;</code> (e.g. <code>/audit SOL</code>, <code>/audit MEW</code>, ...)")
                return
            self._audit_and_send(chat_id, parts[1], use_llm=use_llm)
            return

        nl = parse_natural_task(t)
        if nl:
            if nl["action"] == "schedule":
                self._create_schedule_reply(chat_id, nl["spec"], nl["target"])
                return
            if nl["action"] == "watch":
                self._create_watch_reply(chat_id, nl["target"], nl["threshold"])
                return

        if QUERY_TOKEN_RE.fullmatch(t):
            self._audit_and_send(chat_id, t, use_llm=use_llm)
            return

        self.send_message(
            chat_id,
            "Send any Solana ticker (<code>SOL</code>, <code>MEW</code>, ...), any SPL mint address, <code>Audit &lt;token&gt;</code>, or tap <b>❓ Help &amp; Guide</b>.",
            reply_markup=QUICK_KEYBOARD,
        )

    def run_forever(
        self,
        auto_scout_minutes: int = 0,
        move_threshold_pct: float = 15.0,
        use_llm: bool = True,
    ) -> None:
        self.setup_bot_profile()
        print(f"[Dana Bot] Listening via Telegram long polling... (auto_scout_minutes={auto_scout_minutes}, persistent tasks enabled)")
        last_scout_ts = 0.0

        while True:
            try:
                resp = self.http.get(
                    f"{self.base_url}/getUpdates",
                    params={"offset": self.offset, "timeout": 10},
                    timeout=20.0,
                )
                if resp.status_code == 200:
                    for upd in resp.json().get("result", []):
                        self.offset = upd["update_id"] + 1

                        cb = upd.get("callback_query")
                        if cb:
                            cb_id = cb["id"]
                            cb_chat = ((cb.get("message") or {}).get("chat") or {}).get("id")
                            cb_data = cb.get("data") or ""
                            if cb_chat and cb_data:
                                print(f"[Dana Bot] callback chat={cb_chat}: {cb_data}")
                                try:
                                    self.handle_callback(cb_chat, cb_id, cb_data, use_llm=use_llm)
                                except Exception as exc:
                                    self.send_message(cb_chat, f"Dana error: {_esc(exc)}")
                            continue

                        msg = upd.get("message") or {}
                        chat_id = (msg.get("chat") or {}).get("id")
                        text = msg.get("text")
                        if chat_id and text:
                            if not self.default_chat_id:
                                self.default_chat_id = str(chat_id)
                            print(f"[Dana Bot] {datetime.now(timezone.utc).strftime('%H:%M:%S')} chat={chat_id}: {text}")
                            try:
                                self.handle_text(chat_id, text, use_llm=use_llm)
                            except Exception as exc:
                                self.send_message(chat_id, f"Dana error: {_esc(exc)}")

                for task in self.tasks.get_due_tasks():
                    print(f"[Dana Tasks] Executing due task #{task['id']} ({task['kind']} -> {task['target']})")
                    try:
                        self._execute_task(task, use_llm=use_llm, manual_trigger=False)
                    except Exception as exc:
                        print(f"[Dana Tasks] Error on task #{task['id']}: {exc}")
                        self.tasks.mark_ran(task["id"])

                if auto_scout_minutes > 0 and self.default_chat_id:
                    now = time.time()
                    if now - last_scout_ts >= auto_scout_minutes * 60:
                        last_scout_ts = now
                        print(f"[Dana Bot] Running autonomous scout cycle -> chat={self.default_chat_id}")
                        try:
                            self._run_scout_cycle(
                                self.default_chat_id,
                                autonomous=True,
                                move_threshold_pct=move_threshold_pct,
                                use_llm=use_llm,
                            )
                        except Exception as exc:
                            print(f"[Dana Bot] Autonomous scout error: {exc}")
            except KeyboardInterrupt:
                print("\n[Dana Bot] Stopped by user.")
                break
            except Exception as exc:
                print(f"[Dana Bot] Polling warning: {exc}")
                time.sleep(3.0)
