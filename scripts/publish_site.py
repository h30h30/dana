from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

from src.cg_client import CoinGeckoClient
from src.collector import DanaCollector
from src.renderer import render_markdown_report
from src.resolver import resolve_token_input
from src.risk_engine import evaluate_risk
from src.scout import discover_solana_candidates
from src.web_renderer import get_mascot_html, render_html_report
from src.writer import write_and_verify


DOCS_DIR = ROOT / "docs"
ARCHIVE_DIR = DOCS_DIR / "archive"
EXAMPLES_DIR = ROOT / "examples"
MANIFEST_PATH = DOCS_DIR / "manifest.json"


def _slug(symbol: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "_", (symbol or "token").lower()).strip("_")
    return s or "token"


def _fact_display(ledger: dict[str, Any], substr: str) -> str:
    for f in ledger.get("facts", []):
        if substr in f["label"].lower():
            return str(f["display"])
    return "N/A"


def _publish_single_ledger(
    ledger: dict[str, Any],
    category: str,
    use_llm: bool = True,
) -> tuple[dict[str, Any], dict[str, Any]]:
    ledger["risk_card"] = evaluate_risk(ledger)
    write_res = write_and_verify(ledger, use_llm=use_llm)

    md = render_markdown_report(ledger, write_res)

    meta = ledger["meta"]
    rc = ledger["risk_card"]
    sym_slug = _slug(meta["symbol"])
    stamp = re.sub(r"[^0-9]", "", meta["as_of_utc"])[:12] or datetime.now(timezone.utc).strftime("%Y%m%d%H%M")

    latest_fname = f"report_{sym_slug}.html"
    archive_rel = f"archive/{sym_slug}_{stamp}.html"

    html_latest = render_html_report(
        ledger,
        write_res,
        back_href="./index.html",
        archive_rel_path=archive_rel,
        is_archive_copy=False,
    )
    html_archived = render_html_report(
        ledger,
        write_res,
        back_href="../index.html#archive",
        archive_rel_path=archive_rel,
        is_archive_copy=True,
    )

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    EXAMPLES_DIR.mkdir(parents=True, exist_ok=True)

    (DOCS_DIR / latest_fname).write_text(html_latest, encoding="utf-8")
    (DOCS_DIR / archive_rel).write_text(html_archived, encoding="utf-8")
    (EXAMPLES_DIR / f"report_{sym_slug}.md").write_text(md, encoding="utf-8")

    ver = write_res["verification"]
    audit_badge = (
        f"VERIFIED {ver['verified_numbers']}/{ver['checked_numbers']}"
        if write_res["narrative"]
        else "CODE-VERIFIED"
    )
    m_int = ledger.get("metrics_internal") or {}

    base_entry = {
        "id": f"{sym_slug}_{stamp}",
        "slug": sym_slug,
        "name": meta["name"],
        "symbol": meta["symbol"],
        "mint": meta["token_address"],
        "category": category,
        "as_of_utc": meta["as_of_utc"],
        "arms_active": meta["arms_active"],
        "risk_score": rc["score"],
        "risk_level": rc["level"],
        "guard": rc.get("execution_guard", "CAUTION"),
        "spot_price": _fact_display(ledger, "spot price"),
        "price_num": m_int.get("price_usd"),
        "vol_24h": _fact_display(ledger, "24h dex volume"),
        "liq_top5": _fact_display(ledger, "combined liquidity"),
        "jup_gap": _fact_display(ledger, "jupiter quote vs"),
        "audit_badge": audit_badge,
        "writer": write_res["provider"],
    }
    latest_entry = {**base_entry, "file": latest_fname, "archive_file": archive_rel}
    archive_entry = {**base_entry, "file": archive_rel}
    return latest_entry, archive_entry


def build_index_html(manifest: dict[str, Any]) -> str:
    mascot = get_mascot_html(78)
    manifest_json = json.dumps(manifest, ensure_ascii=False).replace("</", "<\\/")
    updated_utc = manifest["updated_utc"]
    latest_count = len(manifest["reports"])
    archive_count = len(manifest["archive"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Dana — Autonomous Solana Due-Diligence &amp; Pre-Trade Guard Feed</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{ margin:0; font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif; background:#0B1120; color:#E5E7EB; line-height:1.6; }}
    .wrap {{ max-width:1040px; margin:0 auto; padding:34px 20px 64px; }}
    .hero {{
      display:flex; gap:18px; align-items:center; flex-wrap:wrap;
      background:linear-gradient(135deg, rgba(20,241,149,0.09), rgba(153,69,255,0.12));
      border:1px solid #1F2937; border-radius:16px; padding:22px 26px; margin-bottom:20px;
    }}
    .hero-text {{ flex:1; min-width:260px; }}
    h1 {{ margin:0 0 8px; font-size:1.7rem; letter-spacing:-0.02em; }}
    .hero p {{ color:#9CA3AF; margin:0 0 12px; font-size:0.93rem; }}
    .live-bar {{ display:flex; flex-wrap:wrap; gap:8px; align-items:center; }}
    .live-pill {{
      display:inline-flex; align-items:center; gap:7px; font-size:0.77rem; font-weight:600;
      padding:4px 11px; border-radius:999px; background:rgba(20,241,149,0.12);
      color:#6EE7B7; border:1px solid rgba(20,241,149,0.35);
    }}
    .dot {{ width:8px; height:8px; border-radius:50%; background:#14F195; box-shadow:0 0 8px #14F195; }}
    .sub-pill {{ font-size:0.77rem; color:#CBD5E1; padding:4px 11px; border-radius:999px; background:#111827; border:1px solid #1F2937; }}

    /* Navigation Tabs */
    .tabs {{ display:flex; gap:8px; flex-wrap:wrap; margin-bottom:16px; border-bottom:1px solid #1F2937; padding-bottom:12px; }}
    .tab-btn {{
      background:#111827; color:#9CA3AF; border:1px solid #1F2937; border-radius:10px;
      padding:8px 15px; font-size:0.86rem; font-weight:700; cursor:pointer; transition:all 0.15s ease;
    }}
    .tab-btn:hover {{ color:#F8FAFC; border-color:#334155; }}
    .tab-btn.active {{ background:rgba(20,241,149,0.14); color:#14F195; border-color:#14F195; }}
    .tab-count {{
      display:inline-block; margin-left:6px; padding:1px 7px; border-radius:999px;
      background:#0B1120; color:#CBD5E1; font-size:0.74rem;
    }}

    /* Search & Filters */
    .toolbar {{ display:flex; gap:10px; flex-wrap:wrap; align-items:center; margin-bottom:16px; }}
    .search-box {{
      flex:1; min-width:230px; background:#111827; border:1px solid #334155; border-radius:10px;
      padding:9px 14px; color:#F8FAFC; font-size:0.9rem; outline:none;
    }}
    .search-box:focus {{ border-color:#14F195; }}
    .filters {{ display:flex; gap:6px; flex-wrap:wrap; }}
    .f-pill {{
      background:#111827; color:#9CA3AF; border:1px solid #1F2937; border-radius:999px;
      padding:5px 11px; font-size:0.76rem; font-weight:600; cursor:pointer;
    }}
    .f-pill.active {{ background:#1E293B; color:#14F195; border-color:#14F195; }}

    /* Cards Grid */
    .grid {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(295px, 1fr)); gap:16px; }}
    .card {{
      background:#111827; border:1px solid #1F2937; border-radius:14px; padding:18px 20px;
      text-decoration:none; color:#E5E7EB; display:flex; flex-direction:column; gap:11px;
      transition:border-color 0.15s ease, transform 0.15s ease;
    }}
    .card:hover {{ border-color:#14F195; transform:translateY(-2px); }}
    .card-top {{ display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; }}
    .badge {{ font-size:0.67rem; font-weight:700; padding:3px 8px; border-radius:999px; background:rgba(56,189,248,0.12); color:#7DD3FC; }}
    .guard-pill {{ font-size:0.7rem; font-weight:800; padding:3px 8px; border-radius:999px; border:1px solid transparent; }}
    .g-ALLOW {{ color:#10B981; background:rgba(16,185,129,0.14); border-color:rgba(16,185,129,0.35); }}
    .g-CAUTION {{ color:#F59E0B; background:rgba(245,158,11,0.14); border-color:rgba(245,158,11,0.35); }}
    .g-BLOCK {{ color:#EF4444; background:rgba(239,68,68,0.16); border-color:rgba(239,68,68,0.38); }}
    .card h2 {{ margin:0; font-size:1.08rem; display:flex; justify-content:space-between; align-items:center; gap:8px; }}
    .arrow {{ color:#14F195; font-weight:700; }}
    .stats {{ display:grid; grid-template-columns:repeat(3, 1fr); gap:8px; background:#0D1526; border:1px solid #1F2937; border-radius:10px; padding:10px; }}
    .stats .k {{ display:block; font-size:0.67rem; color:#9CA3AF; text-transform:uppercase; }}
    .stats strong {{ font-size:0.83rem; color:#F8FAFC; }}
    .card-foot {{ display:flex; justify-content:space-between; align-items:center; font-size:0.75rem; color:#9CA3AF; margin-top:auto; }}
    .show-more-wrap {{ text-align:center; margin-top:18px; }}
    .btn-outline {{
      background:#111827; color:#14F195; border:1px solid rgba(20,241,149,0.45); border-radius:10px;
      padding:8px 18px; font-size:0.84rem; font-weight:700; cursor:pointer;
    }}
    .btn-outline:hover {{ background:rgba(20,241,149,0.12); }}

    /* Archive & Compare Panel */
    .panel {{ background:#111827; border:1px solid #1F2937; border-radius:14px; padding:18px 20px; margin-bottom:18px; }}
    .panel h3 {{ margin:0 0 12px; font-size:1rem; color:#38BDF8; }}
    .cmp-controls {{ display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-bottom:14px; }}
    @media (max-width:680px) {{ .cmp-controls {{ grid-template-columns:1fr; }} }}
    .cmp-select {{
      width:100%; background:#0B1120; color:#F8FAFC; border:1px solid #334155; border-radius:8px;
      padding:8px 10px; font-size:0.84rem;
    }}
    .cmp-grid {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(170px, 1fr)); gap:10px; }}
    .cmp-box {{ background:#0D1526; border:1px solid #1F2937; border-radius:10px; padding:10px 12px; }}
    .cmp-box .lbl {{ font-size:0.7rem; color:#9CA3AF; text-transform:uppercase; }}
    .cmp-box .vals {{ font-size:0.86rem; font-weight:700; color:#F8FAFC; margin-top:3px; }}
    .cmp-delta {{ font-size:0.76rem; margin-top:3px; color:#38BDF8; }}
    table {{ width:100%; border-collapse:collapse; font-size:0.86rem; }}
    th, td {{ text-align:left; padding:9px 10px; border-bottom:1px solid #1F2937; }}
    th {{ color:#9CA3AF; font-size:0.74rem; text-transform:uppercase; letter-spacing:0.05em; }}
    .mini-link {{ color:#14F195; font-weight:700; text-decoration:none; }}
    .mini-link:hover {{ text-decoration:underline; }}
    .mini-del {{
      background:transparent; color:#FCA5A5; border:1px solid rgba(239,68,68,0.35);
      border-radius:6px; padding:3px 8px; font-size:0.74rem; cursor:pointer;
    }}
    .empty {{ text-align:center; color:#9CA3AF; padding:28px 14px; background:#111827; border:1px dashed #334155; border-radius:12px; }}
    .hidden {{ display:none !important; }}
    footer {{ margin-top:36px; text-align:center; font-size:0.82rem; color:#9CA3AF; }}
    footer a {{ color:#14F195; }}
    .tg-banner {{
      margin: 18px 0 22px;
      padding: 16px 20px;
      border-radius: 14px;
      background: linear-gradient(135deg, rgba(20, 241, 149, 0.08), rgba(34, 158, 217, 0.11));
      border: 1px solid rgba(56, 189, 248, 0.30);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 18px;
      flex-wrap: wrap;
    }}
    .tg-info {{ flex: 1 1 380px; min-width: 0; }}
    .tg-kicker {{
      display: inline-flex;
      align-items: center;
      gap: 7px;
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: #38BDF8;
      margin-bottom: 5px;
    }}
    .tg-info h2 {{
      margin: 0 0 6px;
      font-size: 1.04rem;
      color: #F9FAFB;
      line-height: 1.3;
    }}
    .tg-info p {{
      margin: 0 0 10px;
      font-size: 0.85rem;
      color: #CBD5E1;
      line-height: 1.45;
    }}
    .tg-cmds {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .tg-cmd {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.75rem;
      color: #E2E8F0;
      background: rgba(15, 23, 42, 0.78);
      border: 1px solid rgba(148, 163, 184, 0.24);
      border-radius: 6px;
      padding: 3px 8px;
    }}
    .tg-cta {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 11px 18px;
      border-radius: 10px;
      background: #229ED9;
      color: #FFFFFF !important;
      font-weight: 700;
      font-size: 0.88rem;
      text-decoration: none;
      white-space: nowrap;
      box-shadow: 0 6px 18px rgba(34, 158, 217, 0.28);
      transition: transform 0.15s ease, background 0.15s ease;
    }}
    .tg-cta:hover {{ background: #1B8CC3; transform: translateY(-1px); }}
  </style>
</head>
<body>
  <div class="wrap">
    <div class="hero">
      {mascot}
      <div class="hero-text">
        <h1>Dana — Grounded Solana Due-Diligence Agent</h1>
        <p>Autonomous Solana research, Megafilter pool discovery, and advisory pre-trade guard. Every memo is verified by code against CoinGecko Pro Onchain API, Solana Mainnet RPC, and live Jupiter quotes—with versioned archiving and interactive SVG charts.</p>
        <div class="live-bar">
          <span class="live-pill"><span class="dot"></span>Autonomous Feed Active</span>
          <span class="sub-pill">Last Run: {html.escape(updated_utc)}</span>
          <span class="sub-pill">Tokens Indexed: {latest_count}</span>
          <span class="sub-pill">Archived Snapshots: {archive_count}</span>
        </div>
      </div>
    </div>

    <div class="tg-banner">
      <div class="tg-info">
        <div class="tg-kicker"><span class="dot"></span>Live 24/7 Telegram Agent</div>
        <h2>Run On-Demand Audits &amp; Watch Rules with @Dana_aiagent_bot</h2>
        <p>Audit any Solana ticker or mint live, scout trending pools, or set plain-English schedules and silent price/risk alerts&mdash;no setup required.</p>
        <div class="tg-cmds">
          <span class="tg-cmd">/audit SOL</span>
          <span class="tg-cmd">/scout</span>
          <span class="tg-cmd">Every day at 09:00 audit SOL</span>
          <span class="tg-cmd">Watch BONK 10%</span>
        </div>
      </div>
      <a class="tg-cta" href="https://t.me/Dana_aiagent_bot" target="_blank" rel="noopener">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.9 4.6c.2-.9-.6-1.6-1.5-1.3L2.8 10.1c-1 .4-.9 1.8.1 2.1l4.5 1.4 1.7 5.3c.3.9 1.4 1.1 2 .4l2.5-2.6 4.7 3.4c.8.6 1.9.1 2.1-.9L21.9 4.6zM9.2 13.4l8.8-5.6-6.9 6.7-.3 2.8-1.1-3.4-3.3-1 2.8.5z"/></svg>
        Open @Dana_aiagent_bot &nearr;
      </a>
    </div>

    <div class="tabs">
      <button class="tab-btn active" data-tab="live">Live Feed <span class="tab-count" id="cnt-live">{latest_count}</span></button>
      <button class="tab-btn" data-tab="archive">Archive &amp; Compare <span class="tab-count" id="cnt-archive">{archive_count}</span></button>
      <button class="tab-btn" data-tab="saved">📌 My Saved <span class="tab-count" id="cnt-saved">0</span></button>
    </div>

    <!-- TAB 1: LIVE FEED -->
    <section id="sec-live">
      <div class="toolbar">
        <input id="live-search" class="search-box" type="search" placeholder="Search token symbol, name, or Solana mint address..." />
        <div class="filters" id="live-filters">
          <button class="f-pill active" data-filter="all">All</button>
          <button class="f-pill" data-filter="core">Core</button>
          <button class="f-pill" data-filter="scout">Scout Picks</button>
          <button class="f-pill" data-filter="ALLOW">ALLOW</button>
          <button class="f-pill" data-filter="CAUTION">CAUTION</button>
          <button class="f-pill" data-filter="BLOCK">BLOCK</button>
        </div>
      </div>
      <div id="live-grid" class="grid"></div>
      <div id="live-more-wrap" class="show-more-wrap hidden">
        <button id="live-more-btn" class="btn-outline" type="button">Show All Reports</button>
      </div>
    </section>

    <!-- TAB 2: ARCHIVE & COMPARE -->
    <section id="sec-archive" class="hidden">
      <div class="panel">
        <h3>Side-by-Side Version Comparison</h3>
        <div class="cmp-controls">
          <select id="cmp-a" class="cmp-select"></select>
          <select id="cmp-b" class="cmp-select"></select>
        </div>
        <div id="cmp-result" class="cmp-grid"></div>
      </div>

      <div class="panel">
        <div class="toolbar" style="margin-bottom:12px;">
          <input id="arch-search" class="search-box" type="search" placeholder="Filter archived snapshots by symbol, date, or mint..." />
        </div>
        <div style="overflow-x:auto;">
          <table>
            <thead>
              <tr><th>Captured (UTC)</th><th>Token</th><th>Spot Price</th><th>24h DEX Vol</th><th>Risk</th><th>Guard</th><th>Snapshot</th></tr>
            </thead>
            <tbody id="arch-tbody"></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 3: MY SAVED (PINNED IN BROWSER) -->
    <section id="sec-saved" class="hidden">
      <div id="saved-container"></div>
    </section>

    <footer>
      Data powered by <a href="https://www.coingecko.com/en/api" target="_blank" rel="noopener">CoinGecko API</a> ·
      Autonomous 12h updates via GitHub Actions ·
      <a href="https://t.me/Dana_aiagent_bot" target="_blank" rel="noopener">Live Telegram Agent</a> &middot; Source &amp; MCP Server on <a href="https://github.com/h30h30/dana" target="_blank" rel="noopener">GitHub</a>
    </footer>
  </div>

  <script>
  (function() {{
    const MANIFEST = {manifest_json};
    const STORAGE_KEY = 'dana_pinned_snapshots_v1';
    const PAGE_LIMIT = 6;

    let activeFilter = 'all';
    let showAllLive = false;

    const CAT_LABELS = {{
      dual_native: 'DUAL COVERAGE · NATIVE SOL + WSOL',
      core_benchmark: 'CORE BENCHMARK · SOLANA',
      autonomous_scout: 'AUTONOMOUS MEGAFILTER PICK',
    }};

    function esc(s) {{
      return String(s ?? '').replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
    }}

    function loadPins() {{
      try {{ return JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]'); }}
      catch (_) {{ return []; }}
    }}
    function savePins(arr) {{
      try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(arr)); }} catch (_) {{}}
    }}

    // --- Tabs ---
    const tabBtns = document.querySelectorAll('.tab-btn');
    const sections = {{
      live: document.getElementById('sec-live'),
      archive: document.getElementById('sec-archive'),
      saved: document.getElementById('sec-saved'),
    }};
    function switchTab(name) {{
      tabBtns.forEach(b => b.classList.toggle('active', b.dataset.tab === name));
      Object.entries(sections).forEach(([k, el]) => el.classList.toggle('hidden', k !== name));
      if (name === 'saved') renderSaved();
    }}
    tabBtns.forEach(b => b.addEventListener('click', () => {{
      switchTab(b.dataset.tab);
      history.replaceState(null, '', '#' + b.dataset.tab);
    }}));
    if (location.hash === '#archive') switchTab('archive');
    if (location.hash === '#saved') switchTab('saved');

    // --- Render Live Feed ---
    const liveGrid = document.getElementById('live-grid');
    const liveSearch = document.getElementById('live-search');
    const moreWrap = document.getElementById('live-more-wrap');
    const moreBtn = document.getElementById('live-more-btn');

    function renderLive() {{
      const q = (liveSearch.value || '').trim().toLowerCase();
      const filtered = (MANIFEST.reports || []).filter(e => {{
        const matchText = !q || (e.symbol || '').toLowerCase().includes(q)
          || (e.name || '').toLowerCase().includes(q)
          || (e.mint || '').toLowerCase().includes(q);
        if (!matchText) return false;
        if (activeFilter === 'all') return true;
        if (activeFilter === 'core') return e.category !== 'autonomous_scout';
        if (activeFilter === 'scout') return e.category === 'autonomous_scout';
        return e.guard === activeFilter;
      }});

      const limit = (q || activeFilter !== 'all' || showAllLive) ? filtered.length : PAGE_LIMIT;
      const visible = filtered.slice(0, limit);

      if (!visible.length) {{
        liveGrid.innerHTML = '<div class="empty" style="grid-column:1/-1;">No matching Solana reports found. Try clearing the search or filter.</div>';
        moreWrap.classList.add('hidden');
        return;
      }}

      liveGrid.innerHTML = visible.map(e => {{
        const cat = CAT_LABELS[e.category] || 'VERIFIED MEMO';
        const dt = (e.as_of_utc || '').slice(0, 16).replace('T', ' ');
        return `
          <a class="card" href="./${{esc(e.file)}}">
            <div class="card-top">
              <span class="badge">${{esc(cat)}}</span>
              <span class="guard-pill g-${{esc(e.guard)}}">${{e.risk_score}}/100 · ${{esc(e.guard)}}</span>
            </div>
            <h2><span>${{esc(e.name)}} (${{esc(e.symbol)}})</span><span class="arrow">→</span></h2>
            <div class="stats">
              <div><span class="k">Spot Price</span><strong>${{esc(e.spot_price)}}</strong></div>
              <div><span class="k">24h DEX Vol</span><strong>${{esc(e.vol_24h)}}</strong></div>
              <div><span class="k">Audit</span><strong>${{esc(e.audit_badge)}}</strong></div>
            </div>
            <div class="card-foot">
              <span>Arms ${{esc(e.arms_active)}}</span>
              <span>Updated ${{esc(dt)}} UTC</span>
            </div>
          </a>`;
      }}).join('');

      if (filtered.length > limit) {{
        moreWrap.classList.remove('hidden');
        moreBtn.textContent = `Show All ${{filtered.length}} Reports`;
      }} else {{
        moreWrap.classList.add('hidden');
      }}
    }}

    liveSearch.addEventListener('input', renderLive);
    document.querySelectorAll('#live-filters .f-pill').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('#live-filters .f-pill').forEach(x => x.classList.remove('active'));
        btn.classList.add('active');
        activeFilter = btn.dataset.filter;
        renderLive();
      }});
    }});
    moreBtn.addEventListener('click', () => {{ showAllLive = true; renderLive(); }});

    // --- Archive & Side-by-Side Comparison ---
    const cmpA = document.getElementById('cmp-a');
    const cmpB = document.getElementById('cmp-b');
    const cmpRes = document.getElementById('cmp-result');
    const archSearch = document.getElementById('arch-search');
    const archTbody = document.getElementById('arch-tbody');
    const archList = MANIFEST.archive || [];

    function populateCompare() {{
      if (!archList.length) {{
        cmpRes.innerHTML = '<div class="empty" style="grid-column:1/-1;">No archived snapshots yet.</div>';
        return;
      }}
      const opts = archList.map((a, idx) => {{
        const dt = (a.as_of_utc || '').slice(0, 16).replace('T', ' ');
        return `<option value="${{idx}}">${{esc(a.symbol)}} · ${{esc(dt)}} UTC (${{esc(a.spot_price)}} | ${{a.risk_score}}/100 ${{esc(a.guard)}})</option>`;
      }}).join('');
      cmpA.innerHTML = opts;
      cmpB.innerHTML = opts;
      cmpA.selectedIndex = 0;
      cmpB.selectedIndex = Math.min(1, archList.length - 1);
      renderCompare();
    }}

    function renderCompare() {{
      const a = archList[Number(cmpA.value)];
      const b = archList[Number(cmpB.value)];
      if (!a || !b) return;
      const riskDiff = (a.risk_score ?? 0) - (b.risk_score ?? 0);
      const riskDeltaTxt = riskDiff === 0 ? 'No change' : `${{riskDiff > 0 ? '+' : ''}}${{riskDiff}} pts (A vs B)`;
      let priceDeltaTxt = 'Different tokens or N/A';
      if (a.slug === b.slug && a.price_num && b.price_num && b.price_num > 0) {{
        const pct = ((a.price_num - b.price_num) / b.price_num) * 100;
        priceDeltaTxt = `${{pct >= 0 ? '+' : ''}}${{pct.toFixed(2)}}% (A vs B)`;
      }}
      cmpRes.innerHTML = `
        <div class="cmp-box"><div class="lbl">Spot Price (A vs B)</div><div class="vals">${{esc(a.spot_price)}} vs ${{esc(b.spot_price)}}</div><div class="cmp-delta">${{esc(priceDeltaTxt)}}</div></div>
        <div class="cmp-box"><div class="lbl">Risk Score (A vs B)</div><div class="vals">${{a.risk_score}}/100 vs ${{b.risk_score}}/100</div><div class="cmp-delta">${{esc(riskDeltaTxt)}}</div></div>
        <div class="cmp-box"><div class="lbl">Pre-Trade Guard</div><div class="vals">${{esc(a.guard)}} vs ${{esc(b.guard)}}</div><div class="cmp-delta">${{a.guard === b.guard ? 'Unchanged' : 'Guard Changed!'}}</div></div>
        <div class="cmp-box"><div class="lbl">24h DEX Volume</div><div class="vals">${{esc(a.vol_24h)}} vs ${{esc(b.vol_24h)}}</div><div class="cmp-delta"><a class="mini-link" href="./${{esc(a.file)}}">Open A ↗</a> · <a class="mini-link" href="./${{esc(b.file)}}">Open B ↗</a></div></div>
      `;
    }}

    function renderArchiveTable() {{
      const q = (archSearch.value || '').trim().toLowerCase();
      const rows = archList.filter(a => !q
        || (a.symbol || '').toLowerCase().includes(q)
        || (a.name || '').toLowerCase().includes(q)
        || (a.as_of_utc || '').toLowerCase().includes(q)
        || (a.mint || '').toLowerCase().includes(q));
      if (!rows.length) {{
        archTbody.innerHTML = '<tr><td colspan="7" style="text-align:center;color:#9CA3AF;">No archived snapshots match your query.</td></tr>';
        return;
      }}
      archTbody.innerHTML = rows.map(a => {{
        const dt = (a.as_of_utc || '').slice(0, 16).replace('T', ' ');
        return `
          <tr>
            <td><code>${{esc(dt)}}</code></td>
            <td><strong>${{esc(a.symbol)}}</strong> (${{esc(a.name)}})</td>
            <td>${{esc(a.spot_price)}}</td>
            <td>${{esc(a.vol_24h)}}</td>
            <td>${{a.risk_score}}/100</td>
            <td><span class="guard-pill g-${{esc(a.guard)}}">${{esc(a.guard)}}</span></td>
            <td><a class="mini-link" href="./${{esc(a.file)}}">Open Snapshot →</a></td>
          </tr>`;
      }}).join('');
    }}

    cmpA.addEventListener('change', renderCompare);
    cmpB.addEventListener('change', renderCompare);
    archSearch.addEventListener('input', renderArchiveTable);

    // --- My Saved (Pinned in browser) ---
    const savedBox = document.getElementById('saved-container');
    const savedCnt = document.getElementById('cnt-saved');

    function renderSaved() {{
      const pins = loadPins();
      savedCnt.textContent = String(pins.length);
      if (!pins.length) {{
        savedBox.innerHTML = '<div class="empty">No pinned snapshots yet.<br/>Open any report and click <strong>📌 Pin Version to My Archive</strong> to save a fixed version for future comparison.</div>';
        return;
      }}
      savedBox.innerHTML = '<div class="grid">' + pins.map(p => {{
        const dt = (p.as_of_utc || '').slice(0, 16).replace('T', ' ');
        return `
          <div class="card">
            <div class="card-top">
              <span class="badge">PINNED SNAPSHOT · ${{esc(dt)}} UTC</span>
              <span class="guard-pill g-${{esc(p.guard)}}">${{p.risk_score}}/100 · ${{esc(p.guard)}}</span>
            </div>
            <h2><span>${{esc(p.name)}} (${{esc(p.symbol)}})</span></h2>
            <div class="stats">
              <div><span class="k">Spot Price</span><strong>${{esc(p.spot_price)}}</strong></div>
              <div><span class="k">24h DEX Vol</span><strong>${{esc(p.vol_24h)}}</strong></div>
              <div><span class="k">Guard</span><strong>${{esc(p.guard)}}</strong></div>
            </div>
            <div class="card-foot">
              <a class="mini-link" href="./${{esc(p.href)}}">Open Saved Version →</a>
              <button class="mini-del" data-del="${{esc(p.id)}}" type="button">Remove</button>
            </div>
          </div>`;
      }}).join('') + '</div>';

      savedBox.querySelectorAll('[data-del]').forEach(btn => {{
        btn.addEventListener('click', () => {{
          const updated = loadPins().filter(x => x.id !== btn.dataset.del);
          savePins(updated);
          renderSaved();
        }});
      }});
    }}

    renderLive();
    populateCompare();
    renderArchiveTable();
    renderSaved();
  }})();
  </script>
</body>
</html>
"""


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Build & refresh Dana's live GitHub Pages showcase & versioned archive")
    parser.add_argument("--live", action="store_true", help="Fetch fresh CoinGecko/Solana/Jupiter data + autonomous Megafilter picks")
    parser.add_argument("--scout-count", type=int, default=2, help="Number of autonomous Megafilter tokens to audit in --live mode")
    parser.add_argument("--no-llm", action="store_true", help="Force deterministic grounded template")
    args = parser.parse_args()

    use_llm = not args.no_llm
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    latest_by_slug: dict[str, dict[str, Any]] = {}
    archive_by_id: dict[str, dict[str, Any]] = {}

    if MANIFEST_PATH.exists():
        try:
            old = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
            for item in old.get("reports", []):
                if (DOCS_DIR / item["file"]).exists():
                    latest_by_slug[item["slug"]] = item
            for item in old.get("archive", []):
                if (DOCS_DIR / item["file"]).exists():
                    archive_by_id[item["id"]] = item
        except Exception:
            pass

    if args.live:
        client = CoinGeckoClient()
        try:
            collector = DanaCollector(client)
            for sym, cat in (("SOL", "dual_native"), ("JUP", "core_benchmark")):
                r = resolve_token_input(sym, client)
                if r["ok"]:
                    print(f"[Publish] Auditing core token: {sym}...")
                    ledger = collector.collect(r["mint"])
                    lat, arc = _publish_single_ledger(ledger, category=cat, use_llm=use_llm)
                    latest_by_slug[lat["slug"]] = lat
                    archive_by_id[arc["id"]] = arc

            disc = discover_solana_candidates(client, sort="h24_trending", limit=6)
            if disc["ok"]:
                audited = 0
                for cand in disc["candidates"]:
                    if audited >= args.scout_count:
                        break
                    if _slug(cand["symbol"]) in {"sol", "jup"}:
                        continue
                    print(f"[Publish] Autonomously auditing Megafilter pick: {cand['symbol']} ({cand['mint']})...")
                    ledger = collector.collect(cand["mint"])
                    lat, arc = _publish_single_ledger(ledger, category="autonomous_scout", use_llm=use_llm)
                    latest_by_slug[lat["slug"]] = lat
                    archive_by_id[arc["id"]] = arc
                    audited += 1
        finally:
            client.close()
    else:
        local_sources = [
            (ROOT / "output" / "facts_sol.json", "dual_native"),
            (ROOT / "fixtures" / "sample_jup_facts.json", "core_benchmark"),
            (ROOT / "output" / "facts_claudia.json", "autonomous_scout"),
        ]
        for path, cat in local_sources:
            if path.exists():
                print(f"[Rebuild] Re-rendering interactive memo & archive snapshot from {path.name}...")
                ledger = json.loads(path.read_text(encoding="utf-8"))
                lat, arc = _publish_single_ledger(ledger, category=cat, use_llm=use_llm)
                latest_by_slug[lat["slug"]] = lat
                archive_by_id[arc["id"]] = arc

    priority = {"dual_native": 0, "core_benchmark": 1, "autonomous_scout": 2}
    core = sorted(
        [x for x in latest_by_slug.values() if x["category"] != "autonomous_scout"],
        key=lambda x: priority.get(x["category"], 9),
    )
    scouts = sorted(
        [x for x in latest_by_slug.values() if x["category"] == "autonomous_scout"],
        key=lambda x: x.get("as_of_utc", ""),
        reverse=True,
    )
    final_latest = core + scouts
    final_archive = sorted(
        archive_by_id.values(),
        key=lambda x: x.get("as_of_utc", ""),
        reverse=True,
    )[:60]

    manifest = {
        "updated_utc": now_utc,
        "reports": final_latest,
        "archive": final_archive,
    }
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    (DOCS_DIR / "index.html").write_text(build_index_html(manifest), encoding="utf-8")
    print(f"[Publish] Done -> {len(final_latest)} live token(s), {len(final_archive)} archived snapshot(s).")


if __name__ == "__main__":
    main()
