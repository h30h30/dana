from __future__ import annotations

import argparse
import json
import os
import webbrowser
from pathlib import Path

from dotenv import load_dotenv

from src.cg_client import CoinGeckoClient
from src.collector import DanaCollector
from src.renderer import render_markdown_report
from src.resolver import format_suggestions_text, resolve_token_input
from src.risk_engine import evaluate_risk
from src.scout import discover_solana_candidates
from src.telegram_bot import DanaTelegramBot, build_why_moved_note
from src.web_renderer import render_html_report
from src.writer import write_and_verify


def _collect_ledger(token_query: str, save_fixture: bool = False) -> tuple[dict, dict]:
    client = CoinGeckoClient()
    try:
        res = resolve_token_input(token_query, client)
        if not res["ok"]:
            raise SystemExit(format_suggestions_text(res, html_mode=False))

        mint = res["mint"]
        if res["resolved_via"] != "mint_address":
            print(f"[Dana Resolver] '{token_query}' -> {res.get('symbol')} ({mint}) via {res['resolved_via']}")

        collector = DanaCollector(client)
        ledger = collector.collect(mint)
        ledger["risk_card"] = evaluate_risk(ledger)
        stats = dict(client.stats)
    finally:
        client.close()

    sym = (ledger["meta"]["symbol"] or "token").lower()
    out_path = Path("output") / f"facts_{sym}.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")

    if save_fixture:
        fix_path = Path("fixtures") / f"sample_{sym}_facts.json"
        fix_path.parent.mkdir(parents=True, exist_ok=True)
        fix_path.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Fixture saved: {fix_path}")

    return ledger, stats


def _run_report_pipeline(
    ledger: dict,
    use_llm: bool = True,
    demo_hallucination: bool = False,
) -> tuple[dict, Path, Path]:
    write_res = write_and_verify(
        ledger,
        use_llm=use_llm,
        demo_hallucination=demo_hallucination,
    )
    md = render_markdown_report(ledger, write_res)
    html_doc = render_html_report(ledger, write_res)

    sym = (ledger["meta"]["symbol"] or "token").lower()
    suffix = "_demo" if demo_hallucination else ""
    out_dir = Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)

    md_path = out_dir / f"report_{sym}{suffix}.md"
    html_path = out_dir / f"report_{sym}{suffix}.html"
    md_path.write_text(md, encoding="utf-8")
    html_path.write_text(html_doc, encoding="utf-8")
    return write_res, md_path, html_path


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Dana — Grounded Solana Due-Diligence Agent")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_col = sub.add_parser("collect", help="Collect grounded facts for a Solana ticker (e.g. SOL, JUP) or mint")
    p_col.add_argument("token", help="Solana ticker symbol (SOL, JUP, BONK) or mint address")
    p_col.add_argument("--save-fixture", action="store_true", help="Save snapshot to fixtures/ for offline --dry-run")

    p_rep = sub.add_parser("report", help="Generate verified DefiLlama-style Markdown + HTML memo with charts")
    p_rep.add_argument("token", nargs="?", help="Solana ticker symbol or mint address (omit when using --dry-run)")
    p_rep.add_argument("--dry-run", action="store_true", help="Run offline using fixtures/sample_jup_facts.json")
    p_rep.add_argument("--fixture", default="fixtures/sample_jup_facts.json", help="Custom fixture path for --dry-run")
    p_rep.add_argument("--no-llm", action="store_true", help="Force deterministic code-only template")
    p_rep.add_argument("--demo-hallucination", action="store_true", help="Inject fake figure in draft 1 for demo")
    p_rep.add_argument("--open", action="store_true", help="Open generated HTML memo in browser")

    p_why = sub.add_parser("why", help="Explain why a Solana token moved using grounded CoinGecko data")
    p_why.add_argument("token", nargs="?", help="Solana ticker symbol or mint address (omit with --dry-run)")
    p_why.add_argument("--dry-run", action="store_true", help="Run offline using fixtures/sample_jup_facts.json")

    p_scout = sub.add_parser("scout", help="Autonomously scan Solana pools via Megafilter and audit top pick")
    p_scout.add_argument("--sort", default="h24_trending", choices=["h24_trending", "h1_trending", "pool_created_at_desc", "h24_volume_usd_desc"])
    p_scout.add_argument("--min-liq", type=int, default=50000, help="Minimum pool liquidity USD")
    p_scout.add_argument("--min-vol", type=int, default=100000, help="Minimum 24h pool volume USD")
    p_scout.add_argument("--analyze-top", type=int, default=1, help="Number of top candidates to fully audit (default 1)")
    p_scout.add_argument("--no-llm", action="store_true", help="Force deterministic template for scout reports")
    p_scout.add_argument("--open", action="store_true", help="Open generated HTML memo in browser")

    p_bot = sub.add_parser("bot", help="Run Dana Telegram Agent (interactive + optional autonomous scout)")
    p_bot.add_argument("--auto-scout-min", type=int, default=0, help="Run autonomous scout every N minutes (0 = manual only)")
    p_bot.add_argument("--move-threshold", type=float, default=15.0, help="24h move %% threshold for autonomous 'Why did it move?' alerts")
    p_bot.add_argument("--no-llm", action="store_true", help="Force deterministic template")

    args = parser.parse_args()

    if args.cmd == "collect":
        ledger, stats = _collect_ledger(args.token, save_fixture=args.save_fixture)
        m = ledger["meta"]
        rc = ledger["risk_card"]
        print(f"\n[Dana] {m['name']} ({m['symbol']}) | Arms: {m['arms_active']} | Risk: {rc['score']}/100 ({rc['level']}) | Guard: {rc['execution_guard']}")
        print(f"Facts extracted: {len(ledger['facts'])} | OHLCV points: {len(ledger.get('ohlcv_series', []))} | Unknowns: {len(ledger['unknowns'])}")
        print(f"API Stats -> live_calls: {stats['live_calls']} | cache_hits: {stats['cache_hits']} | errors: {stats['errors']}\n")
        return

    if args.cmd == "why":
        if args.dry_run:
            ledger = json.loads(Path("fixtures/sample_jup_facts.json").read_text(encoding="utf-8"))
        else:
            if not args.token:
                raise SystemExit("Provide a Solana ticker/mint or pass --dry-run.")
            ledger, _ = _collect_ledger(args.token)
        print("\n" + build_why_moved_note(ledger) + "\n")
        return

    if args.cmd == "report":
        if args.dry_run:
            fix = Path(args.fixture)
            if not fix.exists():
                raise SystemExit(f"Fixture not found: {fix}.")
            ledger = json.loads(fix.read_text(encoding="utf-8"))
            stats = {"live_calls": 0, "cache_hits": 0, "errors": 0}
        else:
            if not args.token:
                raise SystemExit("Provide a Solana ticker/mint or pass --dry-run.")
            ledger, stats = _collect_ledger(args.token)

        write_res, md_path, html_path = _run_report_pipeline(
            ledger,
            use_llm=not args.no_llm,
            demo_hallucination=args.demo_hallucination,
        )
        m = ledger["meta"]
        rc = ledger["risk_card"]
        print(f"\n[Dana Report] {m['name']} ({m['symbol']}) | Risk: {rc['score']}/100 ({rc['level']}) | Guard: {rc.get('execution_guard')} | Writer: {write_res['provider']}")
        print("Audit Trace:")
        for line in write_res["trace"]:
            print(f"  {line}")
        print(f"CoinGecko API -> live_calls: {stats['live_calls']} | cache_hits: {stats['cache_hits']}")
        print(f"Saved Markdown -> {md_path}")
        print(f"Saved HTML     -> {html_path}\n")
        if args.open:
            webbrowser.open(html_path.resolve().as_uri())
        return

    if args.cmd == "scout":
        client = CoinGeckoClient()
        try:
            disc = discover_solana_candidates(
                client,
                sort=args.sort,
                min_liquidity_usd=args.min_liq,
                min_volume_24h_usd=args.min_vol,
                limit=max(5, args.analyze_top),
            )
            if not disc["ok"]:
                raise SystemExit(f"Scout failed: {disc['error']}")

            cands = disc["candidates"]
            print(f"\n[Dana Scout] Scanned {disc['total_pools_scanned']} Solana pools ({args.sort}) -> {len(cands)} filtered candidates:")
            for idx, c in enumerate(cands, start=1):
                print(
                    f"  {idx}. {c['symbol']} ({c['mint'][:6]}...{c['mint'][-4:]}) | DEX: {c['dex']} | "
                    f"Liq: ${c['reserve_usd']:,.0f} | 24h Vol: ${c['volume_24h_usd']:,.0f} | 24h: {c['price_change_24h_pct']:+.2f}%"
                )

            Path("output").mkdir(parents=True, exist_ok=True)
            Path("output/scout_latest.json").write_text(json.dumps(disc, indent=2), encoding="utf-8")

            collector = DanaCollector(client)
            for pick in cands[: args.analyze_top]:
                print(f"\n[Dana Scout] Autonomously auditing top pick: {pick['symbol']} ({pick['mint']})...")
                ledger = collector.collect(pick["mint"])
                ledger["risk_card"] = evaluate_risk(ledger)
                write_res, md_path, html_path = _run_report_pipeline(ledger, use_llm=not args.no_llm)
                rc = ledger["risk_card"]
                print(
                    f"  -> Done: {ledger['meta']['name']} ({ledger['meta']['symbol']}) | Arms: {ledger['meta']['arms_active']} | "
                    f"Risk: {rc['score']}/100 ({rc['level']}) | Guard: {rc['execution_guard']} | Writer: {write_res['provider']}"
                )
                print(f"  -> Markdown: {md_path}")
                print(f"  -> HTML:     {html_path}")
                if args.open:
                    webbrowser.open(html_path.resolve().as_uri())

            print(f"\nCoinGecko API Stats -> live_calls: {client.stats['live_calls']} | cache_hits: {client.stats['cache_hits']} | errors: {client.stats['errors']}\n")
        finally:
            client.close()
        return

    if args.cmd == "bot":
        token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
        if not token or token.startswith("your_"):
            raise SystemExit("Set TELEGRAM_BOT_TOKEN in .env before starting the Telegram bot.")
        chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip() or None
        if chat_id and chat_id.startswith("your_"):
            chat_id = None
        bot = DanaTelegramBot(token=token, default_chat_id=chat_id)
        bot.run_forever(
            auto_scout_minutes=args.auto_scout_min,
            move_threshold_pct=args.move_threshold,
            use_llm=not args.no_llm,
        )


if __name__ == "__main__":
    main()
