# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-09T14:54:58+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $61.8668 [F07] with $2.16B [F08] in 24h DEX volume across $27.10M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.66% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$61.8668** [F07]; WSOL onchain 24h DEX volume (USD): **$2.16B** [F08]; WSOL onchain Single-sided token reserve across pools: **$16.06B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$27.10M** [F14]; Primary pool liquidity (orca): **$14.96M** [F15]; Primary pool 24h price change: **+6.39%** [F16]; Primary pool 24h buy transaction share: **43.3% (33,753 buys / 44,137 sells)** [F17]; Primary pool age: **222.6 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **79.80x** [F19].
- **Holders:** Top 10 holders combined share: **59.66%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.66%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$86.6039** [F22]; 30-day Native SOL low close: **$56.5745** [F23]; Drawdown from 30-day high: **-31.08%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.42x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$63.1680** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.25%** [F32]; Jupiter reported price impact ($1,000 buy): **0.0002%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Solana Foundation Joins FASE Foundation as Founding Partner — The Solana Foundation has officially become a founding partner of the FASE Foundation. This collaboration highlights Solana's engagement in broader industry initiatives.
- **CoinGecko AI Insight [I02]:** Solana-Based Proto Raises $5M for Leveraged Prediction Markets — Solana-based Proto secured $5 million in funding, led by Multicoin Capital, to develop leveraged prediction markets tied to corporate revenues and real-world metrics.
- **CoinGecko AI Insight [I03]:** US SOL Spot ETFs Record $12.2 Million Net Outflow — US Solana spot ETFs experienced a total net outflow of $12.2153 million on December 8. Fidelity Solana Fund ETF recorded a $9.2694 million outflow.
- **News [N01] (Crypto Briefing):** Solana Foundation forms post-quantum group, targets 2027 security upgrades
- **News [N02] (PANews (EN)):** Solana Establishes Post-Quantum Working Group, Aims to Complete Mainnet Upgrade by 2027
- **News [N03] (Tree News):** SOL: Solana Foundation Joins the FASE Foundation as a Founding Partner

## Risks and Unknowns
- Filtered 14 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$63.0100** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$37.42B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$40.26B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$3.30B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **593.87M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-78.52%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$61.8668** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$2.16B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$16.06B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **4,371,259** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **60.01%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$27.10M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.96M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+6.39%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **43.3% (33,753 buys / 44,137 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **222.6 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **79.80x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.66%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.66%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$86.6039** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$56.5745** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-31.08%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.42x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$63.1680** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.25%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0002%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $27,100,049 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.66% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5342.9h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 79.80x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.25% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.96M | $75.04M | 2026-05-01 |
| SOL / USDC | meteora | $2.45M | $32.21M | 2026-05-01 |
| STRN / SOL | pumpswap | $4.33M | $15.44M | 2026-12-08 |
| GTA 7 VII / SOL | pumpswap | $173.27K | $13.87M | 2026-12-09 |
| SOL / USDC | raydium-clmm | $5.18M | $13.77M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.
-   -> VALUE_MISMATCH: Line 5: claimed '$61.8', does not match cited source(s): [F04]=$3.30B, [F05]=593.87M SOL.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair warning: gemini:gemini-3.5-flash-lite -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Repair warning: gemini:gemini-3.8-flash -> The read operation timed out
- Repair warning: groq:llama-3.3-70b-versatile -> HTTP 403: {"error":{"message":"Access denied. Please check your network settings."}}
- Repair warning: groq:openai/gpt-oss-120b -> HTTP 403: {"error":{"message":"Access denied. Please check your network settings."}}
- Repair call failed; activating deterministic fallback.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$63.0100` (raw: `63.01`) — `GET /coins/solana` (as of `2026-12-09T14:54:58+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$37.42B` (raw: `37419530674.0`) — `GET /coins/solana` (as of `2026-12-09T14:54:58+00:00`)
- **[F03]** Native SOL FDV (USD) = `$40.26B` (raw: `40260430122.0`) — `GET /coins/solana` (as of `2026-12-09T14:54:58+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$3.30B` (raw: `3304738195.0`) — `GET /coins/solana` (as of `2026-12-09T14:54:58+00:00`)
- **[F05]** Native SOL circulating supply = `593.87M SOL` (raw: `593866073.71`) — `GET /coins/solana` (as of `2026-12-09T14:54:58+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-78.52%` (raw: `-78.52`) — `GET /coins/solana` (as of `2026-12-09T14:54:58+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$61.8668` (raw: `61.8667540989`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-09T14:54:59+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$2.16B` (raw: `2162683199.29579`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-09T14:54:59+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$16.06B` (raw: `16061089645.991056`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-09T14:54:59+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-09T14:26:30+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-09T14:26:30+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `4,371,259` (raw: `4371259`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-09T14:26:30+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `60.01%` (raw: `60.009`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-09T14:26:30+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$27.10M` (raw: `27100049.32`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-09T14:54:59+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.96M` (raw: `14958697.39`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-09T14:54:59+00:00`)
- **[F16]** Primary pool 24h price change = `+6.39%` (raw: `6.39`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-09T14:54:59+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `43.3% (33,753 buys / 44,137 sells)` (raw: `43.3`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-09T14:54:59+00:00`)
- **[F18]** Primary pool age = `222.6 days` (raw: `5342.9`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-09T14:54:59+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `79.80x` (raw: `79.8`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-09T14:54:58+00:00`)
- **[F20]** Top 10 holders combined share = `59.66%` (raw: `59.66`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-09T14:55:00+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.66%` (raw: `59.66`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-09T14:55:00+00:00`)
- **[F22]** 30-day Native SOL high close = `$86.6039` (raw: `86.60389333544822`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-09T14:55:00+00:00`)
- **[F23]** 30-day Native SOL low close = `$56.5745` (raw: `56.5745236876818`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-09T14:55:00+00:00`)
- **[F24]** Drawdown from 30-day high = `-31.08%` (raw: `-31.08`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-09T14:55:00+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.42x` (raw: `3.42`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-09T14:55:00+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-09T14:54:58+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-09T14:54:58+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T14:55:01+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T14:55:01+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T14:55:01+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$63.1680` (raw: `63.168046`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-09T14:55:02+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.25%` (raw: `0.25`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-09T14:55:02+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `0.0002%` (raw: `0.0002`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-09T14:55:02+00:00`)
- **[I01]** CoinGecko AI Insight: Solana Foundation Joins FASE Foundation as Founding Partner (posted `2026-12-09T11:56:15.126965Z`)
- **[I02]** CoinGecko AI Insight: Solana-Based Proto Raises $5M for Leveraged Prediction Markets (posted `2026-12-09T09:56:00.776039Z`)
- **[I03]** CoinGecko AI Insight: US SOL Spot ETFs Record $12.2 Million Net Outflow (posted `2026-12-09T05:56:15.671198Z`)
- **[I04]** CoinGecko AI Insight: Solana Validator Host Reports Security Incident (posted `2026-12-09T01:56:39.234977Z`)
- **[I05]** CoinGecko AI Insight: FTX/Alameda Transfers $15.65M SOL to Binance (posted `2026-12-09T01:56:39.189114Z`)
- **[N01]** News (Crypto Briefing): Solana Foundation forms post-quantum group, targets 2027 security upgrades — https://cryptobriefing.com/solana-foundation-forms-post-quantum-group-targets-2027-security-upgrades/
- **[N02]** News (PANews (EN)): Solana Establishes Post-Quantum Working Group, Aims to Complete Mainnet Upgrade by 2027 — https://www.panewslab.com/en/articles/01a25b26-9c25-704e-be91-adce50882182
- **[N03]** News (Tree News): SOL: Solana Foundation Joins the FASE Foundation as a Founding Partner — https://solana.com/news/solana-foundation-joins-the-fase-foundation-as-a-founding-partner
- **[N04]** News (COINTURK NEWS): Solana falls to $60 as ETFs see $12.22 million daily outflow — https://en.coin-turk.com/solana-falls-to-60-as-etfs-see-12-22-million-daily-outflow/?utm_source=rss&utm_medium=rss&utm_campaign=solana-falls-to-60-as-etfs-see-12-22-million-daily-outflow
- **[N05]** News (Crypto.news): Solana-based Proto raises $5M to bring leveraged trading to prediction markets — https://crypto.news/proto-solana-prediction-markets-5-million-seed-funding/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
