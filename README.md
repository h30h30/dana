<p align="center">
  <img src="assets/dana_mascot.jpeg" alt="Dana Octopus Mascot" width="92" />
</p>

# Dana — Grounded Solana Due-Diligence & Pre-Trade Guard Agent

> **TL;DR:** Dana (*Persian for "wise"*) is an autonomous Solana due-diligence, pool-scouting, and advisory pre-trade guard agent built from scratch during the CoinGecko API Hackathon (Dec 2026). Every number in a Dana memo is verified by code against its raw JSON fact ledger (`[Fxx]`/`[Ixx]`/`[Nxx]`/`[RISK]`) before publication—catching LLM hallucinations automatically—while checking Solana RPC mint/freeze authorities and live Jupiter swap quotes.  
> **Try in 30 seconds (zero API keys):** `python main.py report --dry-run --no-llm --open`

- **Live Interactive Feed & Versioned Archive (HTML + SVG charts):** https://h30h30.github.io/dana/ *(auto-refreshed every 12h via GitHub Actions)*
- **Live 24/7 Telegram Agent:** [@Dana_aiagent_bot](https://t.me/Dana_aiagent_bot) *(hosted on Render → try `/start`, `/audit SOL`, or `/scout` with zero install)*
- **Demo video (1m 58s):** [Watch on Google Drive](https://drive.google.com/file/d/1toXKAYm2ggjM2k39dVjfXSC4eDRdKFra/view)

---

## What Dana Does

1. **Multi-Arm Grounded Research Memos (`report` / `/audit`):** Collects market snapshot, metadata/GT score, pool liquidity, top-holder concentration, 30-day OHLCV, CoinGecko AI Insights & News, Solana Mainnet RPC authority checks, and live Jupiter quotes. Renders both Markdown and a standalone HTML memo with clickable `[Fxx]` footnotes and 3 inline SVG charts (30-day volume bars, 30-day close price curve, and top-pool liquidity distribution).
2. **Ticker Resolution, Native SOL/WSOL Dual Mode & Fuzzy Suggestions (`src/resolver.py`):** Accepts Solana tickers (`SOL`, `JUP`, `BONK`, `CLAUDIA`) or raw mint addresses.
   - Auditing `SOL` / `WSOL` automatically runs **dual coverage**: Native SOL L1 market cap, circulating supply, global CEX+DEX volume, and 30-day market chart via `/coins/solana` alongside WSOL on-chain DEX pools, SPL RPC checks, and Jupiter routing.
   - Typos (e.g. `JUPIT`) return ranked Solana suggestions with liquidity figures instead of failing silently.
3. **Strict Numeric Verifier & Deterministic Fallback (`src/verifier.py`, `src/writer.py`):** Extracts every number from the LLM draft, verifies it against the raw JSON fact ledger (`facts.json`), and checks structural completeness (all four headings + minimum grounded figures). If a draft hallucinates a number, mismatches a citation, or truncates mid-sentence, Dana runs one targeted repair pass—and falls back to a 100% code-rendered grounded template if the second pass still fails.
4. **Autonomous Solana Pool Scout & "Why Did It Move?" (`src/scout.py`, `src/telegram_bot.py`):** Scans active Solana pools via CoinGecko's Analyst-tier `/onchain/pools/megafilter`, filters out base tokens and anomalous liquidity pools, audits the top pick, explains sharp moves with CoinGecko AI Insights & News, and delivers HTML summaries + interactive report files to Telegram on demand or on a schedule (`--auto-scout-min`).

---

## How CoinGecko API Is Used

All CoinGecko requests run through `src/cg_client.py` with a local SQLite response cache (`cache.sqlite`) and a client-side throttle (`CG_MAX_RPM=25`) to stay well within Analyst-tier limits.

| Arm / Module | CoinGecko Pro API Endpoint | Purpose |
| :--- | :--- | :--- |
| Token Resolver | `GET /onchain/search/pools?network=solana` | Resolves Solana tickers to highest-liquidity pools and generates fuzzy suggestions |
| Native SOL Layer | `GET /coins/solana` & `GET /coins/solana/market_chart` | Native L1 price, market cap, circulating supply, ATH drawdown, and 30-day global volume/price series |
| Market Snapshot | `GET /onchain/networks/solana/tokens/{address}?include=top_pools` | Spot price, FDV, verified market cap (kept null if unverified), 24h DEX volume, reserves |
| Metadata & Score | `GET /onchain/networks/solana/tokens/{address}/info` | GeckoTerminal (GT) score, holder count, linked `coingecko_coin_id` |
| Liquidity & Pools | `GET /onchain/networks/solana/tokens/{address}/pools` | Top-5 pool liquidity, DEX split, pool age, 24h buy/sell ratio; filters spoofed (>$100M TVL / <1% turnover) and drained (<$1k TVL) pools |
| Holder Distribution | `GET /onchain/networks/solana/tokens/{address}/top_holders` | Top-10 holder share and untagged wallet concentration (discloses when beta wallet tags are empty) |
| Price & Volume History | `GET /onchain/networks/solana/tokens/{address}/ohlcv/day` | 30-day high/low, peak drawdown, volume lumpiness ratio, and inline SVG chart data |
| Context & Catalysts | `GET /insights?coin_id=...` & `GET /news?coin_id=...` | Grounded `[Ixx]` AI insights and `[Nxx]` news articles for memos and `/why` alerts |
| Autonomous Scout | `GET /onchain/pools/megafilter?networks=solana&checks=good_gt_score` | Autonomous screening of trending/active Solana pools meeting liquidity and volume rules |

*Data powered by [CoinGecko API](https://www.coingecko.com/en/api).*

---

## How Solana Is Used

Beyond Solana on-chain market feeds, Dana queries Solana Mainnet directly (`src/solana_arm.py`):

- **Direct Solana Mainnet RPC (`getAccountInfo` with `jsonParsed`):** Inspects the SPL / SPL Token-2022 mint account on-chain to verify whether `mintAuthority` or `freezeAuthority` is still active, detect Token-2022 extensions (e.g. `metadataPointer`, `tokenMetadata`), and read exact mint decimals.
- **Live Jupiter Pre-Trade Quote Guard (`api.jup.ag/swap/v2/order`):** Requests a live executable quote for a `$1,000` USDC buy into the target Solana mint, separates reported **trade price impact** from **unexplained quote discrepancy** vs. CoinGecko spot, and caps the guard at `CAUTION` if Jupiter is unreachable (never silently issuing `ALLOW`).
- **Advisory Execution Guard (`ALLOW` / `CAUTION` / `BLOCK`):** Defined transparently in `config/risk_rules.yaml` with zero LLM scoring. This guard is **advisory only** (Dana never holds private keys or executes swaps on your behalf): active mint/freeze authorities, sub-$50k top-5 liquidity, or >3% unexplained Jupiter quote gaps set `BLOCK` and suppress swap links; passing tokens surface a verified Jupiter swap link.

---

## Quick Start

**Requirements:** Python **3.10+**

### 1. Install
```bash
git clone https://github.com/h30h30/dana.git
cd dana
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Zero-Key Dry Run (Judges)
Replays the saved Solana ledger fixture (`fixtures/sample_jup_facts.json`) and opens the standalone HTML memo with SVG charts—no API keys needed:
```bash
python main.py report --dry-run --no-llm --open
```

Demonstrate the Numeric Verifier catching a deliberately injected fake claim (`$999.00M` replacing the real spot price):
```bash
python main.py report --dry-run --demo-hallucination --open
```

See `examples/` for both deterministic and **LLM-written, Verifier-passed** sample memos (with provider/model and numeric audit trace recorded in Section 4).

### 3. Live Mode
Copy `.env.example` to `.env` and fill in your keys (never commit `.env`):
```bash
cp .env.example .env
```

- Required for live market data: `COINGECKO_API_KEY` (Analyst/Pro plan).
- Optional LLM writers (automatic failover: Gemini → Groq → OpenRouter → deterministic fallback): `GEMINI_API_KEY`, `GROQ_API_KEY`, `OPENROUTER_API_KEY`.
- Optional Solana overrides: `SOLANA_RPC_URL`, `JUPITER_API_KEY`.
- Optional Telegram agent: `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`.

### 4. Live Commands
```bash
# Audit by ticker (including dual Native SOL + WSOL coverage) or mint address
python main.py report SOL --open
python main.py report JUP --open
python main.py report 2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM --open

# Test typo recovery / fuzzy suggestions
python main.py report JUPIT

# Explain why a Solana token moved
python main.py why SOL

# Autonomously scan Solana pools via Megafilter and audit the top pick
python main.py scout --analyze-top 1 --open

# Run 24/7 Telegram Agent (interactive commands + scheduled autonomous scout every 60 min)
python main.py bot --auto-scout-min 60
```

---

## Agent-to-Agent MCP Server (`mcp_server.py`)

Dana also runs as a zero-dependency **Model Context Protocol (MCP)** stdio server so other AI agents (Claude Code, Claude Desktop, Cursor, or trading bots) can call Dana before executing Solana swaps:

- `dana_pre_trade_guard(token, amount_usdc)` → Returns `ALLOW` / `CAUTION` / `BLOCK`, RPC mint/freeze status, Jupiter quote price impact vs. unexplained gap.
- `dana_audit_token(token, use_llm)` → Runs all arms + Numeric Verifier and saves Markdown/HTML artifacts.
- `dana_why_moved(token)` → Grounded "Why did it move?" brief using CoinGecko Insights & News.
- `dana_scout_solana(sort, min_liquidity_usd)` → Autonomous Solana Megafilter candidate discovery.

**Zero-key MCP protocol self-test:**
```bash
python mcp_server.py --self-test
```

**Register in Claude Code:**
```bash
claude mcp add dana -- python /path/to/dana/mcp_server.py
```

---

## Persistent Agent Tasks & Conditional Watch Rules (Telegram)

Inside the Telegram agent (`python main.py bot`), users can assign persistent SQLite-backed tasks (`tasks.sqlite`) via commands or plain English:

- `/schedule 09:00 SOL` or `every day at 09:00 audit SOL` → Daily scheduled memo.
- `/schedule 20:00 scout` → Daily autonomous Solana ecosystem Megafilter scan & audit.
- `/schedule 60m JUP` → Recurring interval audit.
- `/watch BONK 10%` or `watch WIF 15%` → Silent conditional monitor; triggers only when 24h move >= threshold or Pre-Trade Guard escalates to `BLOCK`.
- `/tasks`, `/run <id>` (trigger immediately for testing/demos), `/cancel <id>`.

## Architecture & Project Structure

```text
dana/
├── main.py                                  # CLI entrypoint (collect, report, why, scout, bot)
├── mcp_server.py                            # Zero-dependency JSON-RPC 2.0 MCP server (agent-to-agent tools)
├── cloud_bot.py                             # 24/7 cloud launcher (Telegram long polling + HTTP /health server)
├── Dockerfile                               # Container image for cloud deployment
├── render.yaml                              # One-click Render.com blueprint
├── config/risk_rules.yaml                   # Transparent deterministic risk & guard thresholds
├── scripts/publish_site.py                  # Autonomous live showcase & versioned archive publisher
├── .github/workflows/autonomous_publish.yml # Scheduled 12h GitHub Actions refresh + Megafilter scout
├── fixtures/                                # Saved Solana ledger fixture for zero-key --dry-run
├── examples/                                # Sample verified Markdown memos (including LLM-verified runs)
├── docs/                                    # Interactive HTML feed, SVG charts & versioned archive (GitHub Pages)
├── assets/                                  # Dana octopus mascot (.jpeg / .svg) & product screenshots
└── src/
    ├── cg_client.py                         # CoinGecko Pro client (SQLite cache + 25 RPM throttle)
    ├── resolver.py                          # Ticker/mint resolver, Native SOL/WSOL mapping, fuzzy suggestions
    ├── collector.py                         # Multi-arm data collector, pool anomaly filter, fact ledger builder
    ├── solana_arm.py                        # Direct Solana Mainnet RPC + live Jupiter Swap V2 quote guard
    ├── risk_engine.py                       # Deterministic rule-based scoring & ALLOW/CAUTION/BLOCK guard
    ├── scout.py                             # Autonomous Solana Megafilter pool discovery
    ├── task_manager.py                      # SQLite persistent scheduled tasks, dedup & conditional watch rules
    ├── writer.py                            # Multi-provider LLM writer with failover & repair loop
    ├── verifier.py                          # Strict Numeric Verifier + structural completeness guard
    ├── renderer.py                          # DefiLlama-style Markdown renderer + deterministic fallback
    ├── web_renderer.py                      # Standalone HTML report with interactive SVG charts, Pin & Download
    └── telegram_bot.py                      # Interactive & scheduled autonomous Telegram agent with cooldown guard
```

---

## Screenshots

### Telegram Agent — Natural-Language Scheduling, Conditional Watch Rules & Verified Audits

| Daily Schedule | Silent Watch Rule | Active Tasks | Verified Run (`21/21` numbers verified) |
| :---: | :---: | :---: | :---: |
| ![Daily Schedule](assets/daily.jpg) | ![Watch Rule](assets/watch.jpg) | ![Active Tasks](assets/tasks.jpg) | ![Verified Run](assets/run.jpg) |


### Numeric Verifier & Interactive Web Showcase

| Numeric Verifier Catching Hallucinated `$999.00M` | Interactive 30-Day SVG Charts & Hover Tooltips |
| :---: | :---: |
| ![Numeric Verifier Catching Hallucinated `$999.00M`](assets/verifier_catch.png) | ![Interactive 30-Day SVG Charts & Hover Tooltips](assets/web_charts.png) |

*(Open the [Live Interactive Feed & Archive](https://h30h30.github.io/dana/) to inspect the full HTML memos, interactive SVG charts, version diffs, and clickable `[Fxx]` audit footnotes.)*

---

## Live Deployment & Limits

- **Live Telegram Bot (`@Dana_aiagent_bot`):** Hosted via `cloud_bot.py` + `Dockerfile` on Render's free web tier, exposing a zero-API-cost `/health` endpoint pinged every 10 minutes by an external cron monitor to prevent cold sleeps.
- **Ephemeral Free-Tier Storage:** Render's free instance uses an ephemeral filesystem—`tasks.sqlite` and `cache.sqlite` reset whenever the container restarts or redeploys, so scheduled tasks/watch rules created on the public demo bot may need to be re-added after a restart. Running Dana locally (`python main.py bot`) or on a host with a persistent volume preserves tasks across restarts.
- **Shared Quota Protection:** All API keys and tokens live exclusively in Render environment variables and GitHub Actions Secrets (never in git). The public Telegram bot enforces a per-user cooldown (`BOT_USER_COOLDOWN_SEC`, default `20s`) alongside the 25 RPM CoinGecko client throttle.
- **Hackathon API Key Expiry:** CoinGecko hackathon keys expire after Dec 31, 2026. If the live key expires or hits limits during judging, Dana returns a clear notice pointing directly to the live [GitHub Pages Archive](https://h30h30.github.io/dana/) and offline `--dry-run` mode—both work permanently with zero API keys.

---

## Known Limitations & Honesty Notes

- CoinGecko's `/top_holders` beta endpoint does not always return CEX/LP/vault wallet labels on Solana; when 0 wallets are labeled, Dana explicitly notes that untagged top-10 concentration may include unlabeled protocol or exchange custody wallets.
- Wrapped SOL (`WSOL`) is the quote asset across thousands of Solana pools, so its top-holders and aggregate volume-to-top-5-liquidity rules are explicitly marked exempt in the risk card while full figures remain visible in the snapshot table.
- Webhooks are not used; autonomous monitoring runs via scheduled polling with SQLite caching.
- Built from scratch from Dec 1, 2026 onwards for the CoinGecko API Hackathon (AI Agents Track).

*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). Not financial advice; DYOR.*
