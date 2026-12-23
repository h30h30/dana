# Dana Research Memo: test griffain.com (GRIFFAIN) on Solana

> **As of:** `2026-12-23T04:54:53+00:00` | **Mint:** `KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP)

## Bottom line
**test griffain.com (GRIFFAIN)** on Solana currently trades at $0.009123 [F01] with $1.29M [F04] in 24h DEX volume across $1.18M [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **25/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 51.43% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.009123** [F01]; Fully diluted valuation (FDV): **$9.12M** [F02]; Verified market cap (USD): **$9.12M** [F03]; 24h DEX volume (USD): **$1.29M** [F04]; Single-sided token reserve across pools: **$914.46K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$1.18M** [F10]; Primary pool liquidity (raydium): **$1.17M** [F11]; Primary pool 24h price change: **-7.32%** [F12]; Primary pool 24h buy transaction share: **46.5% (7,023 buys / 8,096 sells)** [F13]; Primary pool age: **780.2 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **1.10x** [F15].
- **Holders:** Top 10 holders combined share: **51.43%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **51.43%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.011755** [F18]; 30-day low price: **$0.006705** [F19]; Drawdown from 30-day high: **-22.39%** [F20]; Peak-to-median daily volume ratio (lumpiness): **11.66x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$0.009156** [F27]; Jupiter quote vs CoinGecko spot price gap: **+0.36%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0030%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insights:** None returned for this token.
- **News [N01] (Lookonchain):** The Biden Meme coin has cooled the crypto market, with investors fearing it may repeat the same fate as the TRUMP Meme coin.
- **News [N02] (Lookonchain):** 「$8M Long on 11 Meme Coins」 Whale's Overall Profit Narrows to $1.75M, Previously Peaking at Over $3.3M
- **News [N03] (Lookonchain):** "Whale Takes $8 Million Long Position on 11 Memecoins" - Total Unrealized Gains Rise to $3.35 Million

## Risks and Unknowns
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'griffain'.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.009123** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$9.12M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$9.12M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.29M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$914.46K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **88.4/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **50,315** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **51.43%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$1.18M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$1.17M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-7.32%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **46.5% (7,023 buys / 8,096 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **780.2 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.10x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **51.43%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **51.43%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.011755** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.006705** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-22.39%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **11.66x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.009156** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.36%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0030%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $1,179,747 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 51.43% | > 50.0% | +25 |
| young_top_pool | **PASS** | 18724.5h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.10x | > 15.0x | +0 |
| low_gt_score | **PASS** | 88.4 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.36% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| GRIFFAIN / SOL | raydium | $1.17M | $1.29M | 2024-11-03 |
| GRIFFAIN / SOL | orca | $3.27K | $1.66K | 2024-12-09 |
| GRIFFAIN / SOL | orca | $5.09K | $52.41 | 2025-01-03 |
| GRIFFAIN / SOL | meteora | $1.47K | $79.84 | 2024-12-08 |
| GRIFFAIN / arc | orca | $181.21 | $154.04 | 2024-12-20 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> VALUE_MISMATCH: Line 8: claimed '$3.35M', does not match cited source(s): [N03]=context_item.
-   -> VALUE_MISMATCH: Line 8: claimed '$32.62M', does not match cited source(s): [N04]=context_item.
- Repair attempt 2 still had 4 issue(s); activating deterministic fallback:
-   -> INCOMPLETE_OUTPUT: Draft is too short (266 chars; minimum 300 required).
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## bottom line, ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> VALUE_MISMATCH: Line 1: claimed '80.2', does not match cited source(s): [F14]=780.2 days.
-   -> UNGROUNDED_NUMBER: Line 20: number '$0.009' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.009123` (raw: `0.009122885545`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP` (as of `2026-12-23T04:54:53+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$9.12M` (raw: `9121454.41866338`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP` (as of `2026-12-23T04:54:53+00:00`)
- **[F03]** Verified market cap (USD) = `$9.12M` (raw: `9121454.41866338`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP` (as of `2026-12-23T04:54:53+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.29M` (raw: `1294926.48586866`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP` (as of `2026-12-23T04:54:53+00:00`)
- **[F05]** Single-sided token reserve across pools = `$914.46K` (raw: `914464.8992705571`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP` (as of `2026-12-23T04:54:53+00:00`)
- **[F06]** GeckoTerminal (GT) score = `88.4/100` (raw: `88.4`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/info` (as of `2026-12-23T04:54:54+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/info` (as of `2026-12-23T04:54:54+00:00`)
- **[F08]** Total onchain holders = `50,315` (raw: `50315`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/info` (as of `2026-12-23T04:54:54+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `51.43%` (raw: `51.4311`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/info` (as of `2026-12-23T04:54:54+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$1.18M` (raw: `1179746.89`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-23T04:54:54+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$1.17M` (raw: `1169739.95`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/pools` (as of `2026-12-23T04:54:54+00:00`)
- **[F12]** Primary pool 24h price change = `-7.32%` (raw: `-7.32`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/pools` (as of `2026-12-23T04:54:54+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `46.5% (7,023 buys / 8,096 sells)` (raw: `46.5`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-23T04:54:54+00:00`)
- **[F14]** Primary pool age = `780.2 days` (raw: `18724.5`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-23T04:54:54+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.10x` (raw: `1.1`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-23T04:54:53+00:00`)
- **[F16]** Top 10 holders combined share = `51.43%` (raw: `51.43`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-23T04:54:54+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `51.43%` (raw: `51.43`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-23T04:54:54+00:00`)
- **[F18]** 30-day high price = `$0.011755` (raw: `0.011754692744353522`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-23T04:54:54+00:00`)
- **[F19]** 30-day low price = `$0.006705` (raw: `0.006705313773009707`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-23T04:54:54+00:00`)
- **[F20]** Drawdown from 30-day high = `-22.39%` (raw: `-22.39`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-23T04:54:54+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `11.66x` (raw: `11.66`) — `GET /onchain/networks/solana/tokens/KENJSUYLASHUMfHyy5o4Hp2FdNqZg1AsUPhfH2kYvEP/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-23T04:54:54+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=griffain` (as of `2026-12-23T04:54:53+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=griffain` (as of `2026-12-23T04:54:53+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:54:55+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:54:55+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:54:55+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.009156` (raw: `0.009156`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-23T04:54:55+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.36%` (raw: `0.36`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-23T04:54:55+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0030%` (raw: `-0.003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-23T04:54:55+00:00`)
- **[N01]** News (Lookonchain): The Biden Meme coin has cooled the crypto market, with investors fearing it may repeat the same fate as the TRUMP Meme coin. — https://lookonchain.com/feeds/71884
- **[N02]** News (Lookonchain): 「$8M Long on 11 Meme Coins」 Whale's Overall Profit Narrows to $1.75M, Previously Peaking at Over $3.3M — https://lookonchain.com/feeds/42911
- **[N03]** News (Lookonchain): "Whale Takes $8 Million Long Position on 11 Memecoins" - Total Unrealized Gains Rise to $3.35 Million — https://lookonchain.com/feeds/42720
- **[N04]** News (Lookonchain): A whale has opened a long position with a total value of $32.62 million, with an unrealized profit of over $3.4 million. — https://lookonchain.com/feeds/42477
- **[N05]** News (Lookonchain): 「$8M Long on 11 Meme Coins」 Whale's Total Unrealized Gains Rise to $1.9M — https://lookonchain.com/feeds/42386

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
