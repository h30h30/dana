from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

from src.cg_client import CoinGeckoClient
from src.collector import DanaCollector
from src.renderer import render_markdown_report
from src.resolver import resolve_token_input
from src.risk_engine import evaluate_risk
from src.scout import discover_solana_candidates
from src.telegram_bot import build_why_moved_note
from src.web_renderer import render_html_report
from src.writer import write_and_verify


SERVER_INFO = {"name": "dana-solana-agent", "version": "1.0.0"}
PROTOCOL_VERSION = "2024-11-05"

TOOLS: list[dict[str, Any]] = [
    {
        "name": "dana_pre_trade_guard",
        "description": (
            "Advisory Solana pre-trade guard for AI trading agents. Checks live CoinGecko spot price, "
            "direct Solana Mainnet RPC mintAuthority/freezeAuthority, pool liquidity depth, and a live "
            "Jupiter swap quote for the requested USDC size. Returns ALLOW, CAUTION, or BLOCK with full evidence."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "token": {
                    "type": "string",
                    "description": "Solana token ticker (e.g. 'SOL', 'JUP', 'BONK') or SPL mint address",
                },
                "amount_usdc": {
                    "type": "number",
                    "description": "Simulated USDC buy size for the Jupiter quote check (default 1000)",
                    "default": 1000,
                },
                "dry_run": {
                    "type": "boolean",
                    "description": "If true, evaluates the saved offline JUP fixture with zero API calls",
                    "default": False,
                },
            },
            "required": ["token"],
        },
    },
    {
        "name": "dana_audit_token",
        "description": (
            "Runs Dana's full multi-arm due-diligence audit (CoinGecko Pro Onchain + Solana RPC + Jupiter) "
            "plus Numeric Verifier. Returns structured risk score, grounded facts, unknowns, and saved report paths."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "token": {
                    "type": "string",
                    "description": "Solana token ticker (e.g. 'SOL', 'JUP') or SPL mint address",
                },
                "use_llm": {
                    "type": "boolean",
                    "description": "Use LLM writer + Numeric Verifier (false uses deterministic code template)",
                    "default": True,
                },
                "dry_run": {
                    "type": "boolean",
                    "description": "If true, runs offline against fixtures/sample_jup_facts.json",
                    "default": False,
                },
            },
            "required": ["token"],
        },
    },
    {
        "name": "dana_why_moved",
        "description": (
            "Explains why a Solana token moved by combining 24h pool price action, buy/sell orderflow, "
            "Jupiter quote spread, and grounded CoinGecko AI Insights & News."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "token": {
                    "type": "string",
                    "description": "Solana token ticker or SPL mint address",
                },
                "dry_run": {"type": "boolean", "default": False},
            },
            "required": ["token"],
        },
    },
    {
        "name": "dana_scout_solana",
        "description": (
            "Scans active Solana DEX pools via CoinGecko's Analyst-tier /onchain/pools/megafilter, "
            "filtering base tokens and thin liquidity to return actionable Solana candidates."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "sort": {
                    "type": "string",
                    "enum": ["h24_trending", "h1_trending", "pool_created_at_desc", "h24_volume_usd_desc"],
                    "default": "h24_trending",
                },
                "min_liquidity_usd": {"type": "integer", "default": 50000},
                "min_volume_24h_usd": {"type": "integer", "default": 100000},
                "limit": {"type": "integer", "default": 5},
            },
        },
    },
]


def _load_or_collect(token: str, quote_usdc: float = 1000.0, dry_run: bool = False) -> dict[str, Any]:
    if dry_run:
        fix = Path("fixtures/sample_jup_facts.json")
        if not fix.exists():
            raise FileNotFoundError(f"Offline fixture missing: {fix}")
        ledger = json.loads(fix.read_text(encoding="utf-8"))
        ledger["risk_card"] = evaluate_risk(ledger)
        return ledger

    client = CoinGeckoClient()
    try:
        res = resolve_token_input(token, client)
        if not res["ok"]:
            return {"error": res["error"], "suggestions": res.get("suggestions", [])}
        ledger = DanaCollector(client).collect(res["mint"], quote_usdc=quote_usdc)
        ledger["risk_card"] = evaluate_risk(ledger)
        return ledger
    finally:
        client.close()


def execute_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "dana_pre_trade_guard":
        token = str(args.get("token", "")).strip()
        amount = float(args.get("amount_usdc", 1000.0))
        dry_run = bool(args.get("dry_run", False))
        ledger = _load_or_collect(token, quote_usdc=amount, dry_run=dry_run)
        if "error" in ledger:
            return ledger

        m = ledger.get("metrics_internal") or {}
        rc = ledger["risk_card"]
        return {
            "advisory_only": True,
            "token": f"{ledger['meta']['name']} ({ledger['meta']['symbol']})",
            "mint": ledger["meta"]["token_address"],
            "as_of_utc": ledger["meta"]["as_of_utc"],
            "execution_guard": rc["execution_guard"],
            "risk_score": rc["score"],
            "risk_level": rc["level"],
            "block_reasons": rc.get("block_reasons", []),
            "caution_reasons": rc.get("caution_reasons", []),
            "quote_size_usdc": amount,
            "coingecko_spot_usd": m.get("price_usd"),
            "jupiter_exec_price_usd": m.get("jupiter_exec_price_usd"),
            "jupiter_price_gap_pct": m.get("jupiter_price_gap_pct"),
            "jupiter_price_impact_pct": m.get("jupiter_price_impact_pct"),
            "onchain_mint_authority_active": m.get("mint_authority_active"),
            "onchain_freeze_authority_active": m.get("freeze_authority_active"),
            "top5_liquidity_usd": m.get("top5_liquidity_usd"),
            "swap_url": None if rc["execution_guard"] == "BLOCK" else (ledger.get("solana_execution") or {}).get("swap_url"),
            "rules_evaluated": rc.get("rules_evaluated", []),
            "attribution": "Data powered by CoinGecko API; on-chain checks via Solana RPC & Jupiter",
        }

    if name == "dana_audit_token":
        token = str(args.get("token", "")).strip()
        use_llm = bool(args.get("use_llm", True))
        dry_run = bool(args.get("dry_run", False))
        ledger = _load_or_collect(token, dry_run=dry_run)
        if "error" in ledger:
            return ledger

        write_res = write_and_verify(ledger, use_llm=use_llm)
        md = render_markdown_report(ledger, write_res)
        html_doc = render_html_report(ledger, write_res)
        sym = (ledger["meta"]["symbol"] or "token").lower()
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        md_path = out_dir / f"report_{sym}_mcp.md"
        html_path = out_dir / f"report_{sym}_mcp.html"
        md_path.write_text(md, encoding="utf-8")
        html_path.write_text(html_doc, encoding="utf-8")

        return {
            "meta": ledger["meta"],
            "risk_card": ledger["risk_card"],
            "writer": write_res["provider"],
            "verification": write_res["verification"],
            "unknowns": ledger.get("unknowns", []),
            "saved_markdown": str(md_path),
            "saved_html": str(html_path),
            "facts_count": len(ledger.get("facts", [])),
            "narrative": write_res["narrative"] or "Deterministic grounded template rendered to saved_markdown.",
            "attribution": "Data powered by CoinGecko API",
        }

    if name == "dana_why_moved":
        token = str(args.get("token", "")).strip()
        dry_run = bool(args.get("dry_run", False))
        ledger = _load_or_collect(token, dry_run=dry_run)
        if "error" in ledger:
            return ledger
        return {
            "token": ledger["meta"]["symbol"],
            "mint": ledger["meta"]["token_address"],
            "brief": build_why_moved_note(ledger, html_mode=False),
            "context": ledger.get("context", {}),
            "attribution": "Data powered by CoinGecko API",
        }

    if name == "dana_scout_solana":
        client = CoinGeckoClient()
        try:
            return discover_solana_candidates(
                client,
                sort=str(args.get("sort", "h24_trending")),
                min_liquidity_usd=int(args.get("min_liquidity_usd", 50000)),
                min_volume_24h_usd=int(args.get("min_volume_24h_usd", 100000)),
                limit=int(args.get("limit", 5)),
            )
        finally:
            client.close()

    raise ValueError(f"Unknown MCP tool: {name}")


def handle_rpc_request(req: dict[str, Any]) -> dict[str, Any] | None:
    method = req.get("method")
    req_id = req.get("id")
    params = req.get("params") or {}

    # Notifications (no id) require no response
    if req_id is None:
        return None

    try:
        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": PROTOCOL_VERSION,
                    "capabilities": {"tools": {}},
                    "serverInfo": SERVER_INFO,
                },
            }
        if method == "ping":
            return {"jsonrpc": "2.0", "id": req_id, "result": {}}
        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
        if method == "tools/call":
            tool_name = params.get("name", "")
            tool_args = params.get("arguments") or {}
            res = execute_tool(tool_name, tool_args)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(res, indent=2, ensure_ascii=False)}],
                    "isError": False,
                },
            }
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"},
        }
    except Exception as exc:
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                "isError": True,
            },
        }


def run_self_test() -> None:
    print("[Dana MCP Self-Test] Running JSON-RPC 2.0 handshake, tools/list, and offline dana_pre_trade_guard...\n")
    r_init = handle_rpc_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    print("1) initialize ->", r_init["result"]["serverInfo"], "protocol:", r_init["result"]["protocolVersion"])

    r_list = handle_rpc_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    tool_names = [t["name"] for t in r_list["result"]["tools"]]
    print("2) tools/list ->", tool_names)

    r_call = handle_rpc_request({
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "dana_pre_trade_guard",
            "arguments": {"token": "JUP", "amount_usdc": 1000, "dry_run": True},
        },
    })
    payload = json.loads(r_call["result"]["content"][0]["text"])
    print(
        f"3) dana_pre_trade_guard (dry_run) -> {payload['token']} | Guard: {payload['execution_guard']} | "
        f"Risk: {payload['risk_score']}/100 ({payload['risk_level']}) | "
        f"Jupiter Gap: {payload['jupiter_price_gap_pct']}% | MintAuth Active: {payload['onchain_mint_authority_active']}"
    )
    print("\n[Dana MCP Self-Test] PASSED — Ready for Claude Code, Claude Desktop, and Cursor.")


def serve_stdio() -> None:
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            err = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {exc}"}}
            sys.stdout.write(json.dumps(err) + "\n")
            sys.stdout.flush()
            continue

        resp = handle_rpc_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Dana MCP Server (stdio JSON-RPC 2.0)")
    parser.add_argument("--self-test", action="store_true", help="Run a zero-key local MCP protocol verification test")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
    else:
        serve_stdio()


if __name__ == "__main__":
    main()
