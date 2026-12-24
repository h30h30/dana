# Dana Research Memo: The Official 67 Coin (67) on Solana

> **As of:** `2026-12-24T04:59:34+00:00` | **Mint:** `9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump)

## Bottom line
**The Official 67 Coin (67)** on Solana currently trades at $0.001259 [F01] with $946.04K [F04] in 24h DEX volume across $273.84K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 24.29% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.001259** [F01]; Fully diluted valuation (FDV): **$1.26M** [F02]; Verified market cap (USD): **$1.26M** [F03]; 24h DEX volume (USD): **$946.04K** [F04]; Single-sided token reserve across pools: **$196.82K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$273.84K** [F10]; Primary pool liquidity (pumpswap): **$215.05K** [F11]; Primary pool 24h price change: **+50.76%** [F12]; Primary pool 24h buy transaction share: **54.3% (5,895 buys / 4,967 sells)** [F13]; Primary pool age: **460.8 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **3.45x** [F15].
- **Holders:** Top 10 holders combined share: **24.29%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **24.29%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.002260** [F18]; 30-day low price: **$0.000545** [F19]; Drawdown from 30-day high: **-44.28%** [F20]; Peak-to-median daily volume ratio (lumpiness): **29.85x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (metis): **$0.001277** [F27]; Jupiter quote vs CoinGecko spot price gap: **+1.36%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0148%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Official 67 Coin Surges Over 14% — The Official 67 Coin (67) on Solana surged over 14% in the last 24 hours. Its market cap reached $34 million with a $11.6 million trading volume.
- **News [N01] (Lookonchain):** Solana Ecosystem Meme Coin Ranks 67th by Market Cap, Surpassing $20 Million, with a 24-hour Increase of over 22.7%
- **News [N02] (Lookonchain):** MEME Coin 24-hour Price Surges Over 14% to Reach a Market Cap of $34 Million

## Risks and Unknowns
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001259** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.26M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$1.26M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$946.04K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$196.82K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **75.4/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **19,246** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **24.29%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$273.84K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$215.05K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+50.76%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **54.3% (5,895 buys / 4,967 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **460.8 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **3.45x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **24.29%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **24.29%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.002260** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000545** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-44.28%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **29.85x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **1** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **2** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.001277** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.36%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0148%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $273,843 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 24.29% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 11059.5h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 3.45x | > 15.0x | +0 |
| low_gt_score | **PASS** | 75.4 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.36% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| 67 / SOL | pumpswap | $215.05K | $812.88K | 2025-09-19 |
| 67 / SOL | meteora | $37.05K | $17.85K | 2025-11-15 |
| 20267 / 67 | pump-fun | $5.36K | $80.81K | 2026-12-23 |
| 67 / SOL | meteora | $11.61K | $30.62K | 2025-11-10 |
| 20267 / 67 | pump-fun | $4.77K | $1.37K | 2026-12-18 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> VALUE_MISMATCH: Line 2: claimed '67', does not match cited source(s): [F01]=$0.001259, [F01]=$0.001259, [F03]=$1.26M.
-   -> VALUE_MISMATCH: Line 2: claimed '67', does not match cited source(s): [F01]=$0.001259.
-   -> VALUE_MISMATCH: Line 5: claimed '1.36%', does not match cited source(s): [F10]=$273.84K, [F11]=$215.05K, [F05]=$196.82K.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 2: claimed '67', does not match cited source(s): [F01]=$0.001259, [F03]=$1.26M, [F02]=$1.26M.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001259` (raw: `0.00125947586`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump` (as of `2026-12-24T04:59:34+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.26M` (raw: `1258912.49740878`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump` (as of `2026-12-24T04:59:34+00:00`)
- **[F03]** Verified market cap (USD) = `$1.26M` (raw: `1258912.49740883`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump` (as of `2026-12-24T04:59:34+00:00`)
- **[F04]** 24h DEX volume (USD) = `$946.04K` (raw: `946037.514412669`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump` (as of `2026-12-24T04:59:34+00:00`)
- **[F05]** Single-sided token reserve across pools = `$196.82K` (raw: `196816.21412467037`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump` (as of `2026-12-24T04:59:34+00:00`)
- **[F06]** GeckoTerminal (GT) score = `75.4/100` (raw: `75.4`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/info` (as of `2026-12-24T04:59:34+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/info` (as of `2026-12-24T04:59:34+00:00`)
- **[F08]** Total onchain holders = `19,246` (raw: `19246`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/info` (as of `2026-12-24T04:59:34+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `24.29%` (raw: `24.2909`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/info` (as of `2026-12-24T04:59:34+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$273.84K` (raw: `273842.87`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-24T04:59:35+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$215.05K` (raw: `215046.29`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/pools` (as of `2026-12-24T04:59:35+00:00`)
- **[F12]** Primary pool 24h price change = `+50.76%` (raw: `50.76`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/pools` (as of `2026-12-24T04:59:35+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `54.3% (5,895 buys / 4,967 sells)` (raw: `54.3`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-24T04:59:35+00:00`)
- **[F14]** Primary pool age = `460.8 days` (raw: `11059.5`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-24T04:59:35+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `3.45x` (raw: `3.45`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-24T04:59:34+00:00`)
- **[F16]** Top 10 holders combined share = `24.29%` (raw: `24.29`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-24T04:59:35+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `24.29%` (raw: `24.29`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-24T04:59:35+00:00`)
- **[F18]** 30-day high price = `$0.002260` (raw: `0.0022601912631665926`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-24T04:59:35+00:00`)
- **[F19]** 30-day low price = `$0.000545` (raw: `0.0005454963350687444`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-24T04:59:35+00:00`)
- **[F20]** Drawdown from 30-day high = `-44.28%` (raw: `-44.28`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-24T04:59:35+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `29.85x` (raw: `29.85`) — `GET /onchain/networks/solana/tokens/9AvytnUKsLxPxFHFqS6VLxaxt5p6BhYNr53SD2Chpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-24T04:59:35+00:00`)
- **[F22]** Matched CoinGecko AI insights = `1` (raw: `1`) — `GET /insights?coin_id=the-official-67-coin` (as of `2026-12-24T04:59:34+00:00`)
- **[F23]** Matched CoinGecko news articles = `2` (raw: `2`) — `GET /news?coin_id=the-official-67-coin` (as of `2026-12-24T04:59:34+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T04:59:35+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T04:59:35+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T04:59:35+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.001277` (raw: `0.001277`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-24T04:59:35+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.36%` (raw: `1.36`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-24T04:59:35+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0148%` (raw: `-0.0148`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-24T04:59:35+00:00`)
- **[I01]** CoinGecko AI Insight: Official 67 Coin Surges Over 14% (posted `2025-11-19T10:56:50.278644Z`)
- **[N01]** News (Lookonchain): Solana Ecosystem Meme Coin Ranks 67th by Market Cap, Surpassing $20 Million, with a 24-hour Increase of over 22.7% — https://lookonchain.com/feeds/42478
- **[N02]** News (Lookonchain): MEME Coin 24-hour Price Surges Over 14% to Reach a Market Cap of $34 Million — https://lookonchain.com/feeds/37624

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
