# Dana Research Memo: Peanut the Squirrel (Pnut) on Solana

> **As of:** `2026-12-19T16:35:47+00:00` | **Mint:** `2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` | **Arms Active:** `6/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (22/22 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump)

## Bottom line
Peanut the Squirrel (Pnut) operates on the Solana network [meta] as an SPL Token [F22] with a risk score of 25/100 [RISK] and a LOW [RISK] risk level. The asset maintains an execution guard status of ALLOW [RISK] and a GeckoTerminal score of 85.5/100 [F06]. Spot price sits at $0.003610 [F01], backed by a verified market cap and fully diluted valuation of $3.61M [F02, F03].

## Market, Liquidity & Holder Analysis
Top-five pools combine for $703.60K [F10] in liquidity, led by a primary Raydium pool holding $701.97K [F11] which has been active for 779.1 days [F14]. Twenty-four-hour DEX volume reached $1.56M [F04], yielding a volume-to-liquidity ratio of 2.21x [F15]. Price action over the last twenty-four hours dropped by 43.34% [F12] amid 4,267 buys and 4,604 sells, representing a buy transaction share of 48.1% [F13]. Single-sided token reserves across pools stand at $1.23M [F05]. Over a thirty-day window, Pnut touched a high of $0.030972 [F18] and a low of $0.001295 [F19], marking an 88.34% [F20] drawdown from its peak alongside a lumpiness ratio of 25.99x [F21]. On-chain data shows seven-six thousand nine hundred fifty-two [F08] total holders, with the top 10 holders controlling 73.23% [F09, F16, F17] of the supply.

## Context & Recent Signals
Jupiter execution pricing for a one-thousand-dollar [F25, F27] USDC buy quotes an executable price of $0.003638 [F25] with a price impact of -0.0086% [F27]. This reflects a minor price gap of +0.76% [F26] compared to spot. No insights or news items were recorded due to an unlinked CoinGecko coin identifier.

## Risks and Unknowns
The risk evaluation noted zero block reasons and zero caution reasons [RISK]. Key rule checks include a liquidity depth check passing above the two-hundred-fifty-thousand-dollar threshold [RISK], a pool age exceeding seventy-two hours [RISK], and a volume-to-liquidity ratio safely below the fifteen-times ceiling [RISK]. Both mintAuthority and freezeAuthority are successfully revoked [RISK]. However, holder concentration triggered a warning rule because the top 10 untagged holders own more than fifty percent [RISK] of the supply. Unknowns logged for this assessment include: the top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top 10 wallets, meaning the untagged share matches the total top-10 share and might contain unlabeled protocol or exchange custody wallets; and the token has no linked CoinGecko coin identifier, causing the Coin Insights and News arms to be skipped

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- Token has no linked coingecko_coin_id; Coin Insights and News arms were skipped.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.003610** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$3.61M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$3.61M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.56M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$1.23M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.5/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **No** | Direct API |
| `[F08]` | metadata | Total onchain holders | **79,652** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **73.23%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$703.60K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$701.97K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-43.34%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **48.1% (4,267 buys / 4,604 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **779.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.21x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **73.23%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **73.23%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.030972** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.001295** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-88.34%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **25.99x** | Calculated |
| `[F22]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F23]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F24]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F25]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.003638** | Calculated |
| `[F26]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.76%** | Calculated |
| `[F27]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0086%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $703,598 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 73.23% | > 50.0% | +25 |
| young_top_pool | **PASS** | 18697.5h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.21x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.5 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.76% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| Pnut / SOL | raydium | $701.97K | $1.55M | 2024-10-31 |
| Pnut / FRED | raydium-clmm | $774.24 | $1.47K | 2024-11-03 |
| Pnut / DFN | orca | $379.77 | $691.43 | 2026-04-05 |
| Pnut / SOL | orca | $181.71 | $137.61 | 2024-11-03 |
| Pnut / SOL | raydium-clmm | $292.88 | $71.86 | 2024-10-31 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> INCOMPLETE_OUTPUT: Draft is too short (194 chars; minimum 300 required).
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> INSUFFICIENT_GROUNDING: Draft verified only 2 numeric fact(s); at least 5 required.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (22/22 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.003610` (raw: `0.003610497345`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-19T16:35:47+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$3.61M` (raw: `3609911.25586124`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-19T16:35:47+00:00`)
- **[F03]** Verified market cap (USD) = `$3.61M` (raw: `3609911.25586124`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-19T16:35:47+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.56M` (raw: `1558159.29740789`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-19T16:35:47+00:00`)
- **[F05]** Single-sided token reserve across pools = `$1.23M` (raw: `1234980.5486346255`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-19T16:35:47+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.5/100` (raw: `85.5`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/info` (as of `2026-12-19T16:35:47+00:00`)
- **[F07]** GT verified metadata = `No` (raw: `False`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/info` (as of `2026-12-19T16:35:47+00:00`)
- **[F08]** Total onchain holders = `79,652` (raw: `79652`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/info` (as of `2026-12-19T16:35:47+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `73.23%` (raw: `73.228`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/info` (as of `2026-12-19T16:35:47+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$703.60K` (raw: `703597.76`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-19T16:35:47+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$701.97K` (raw: `701969.15`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` (as of `2026-12-19T16:35:47+00:00`)
- **[F12]** Primary pool 24h price change = `-43.34%` (raw: `-43.34`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` (as of `2026-12-19T16:35:47+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `48.1% (4,267 buys / 4,604 sells)` (raw: `48.1`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-19T16:35:47+00:00`)
- **[F14]** Primary pool age = `779.1 days` (raw: `18697.5`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-19T16:35:47+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.21x` (raw: `2.21`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-19T16:35:47+00:00`)
- **[F16]** Top 10 holders combined share = `73.23%` (raw: `73.23`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-19T16:35:48+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `73.23%` (raw: `73.23`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-19T16:35:48+00:00`)
- **[F18]** 30-day high price = `$0.030972` (raw: `0.03097165472769677`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-19T16:35:48+00:00`)
- **[F19]** 30-day low price = `$0.001295` (raw: `0.0012947925694888158`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-19T16:35:48+00:00`)
- **[F20]** Drawdown from 30-day high = `-88.34%` (raw: `-88.34`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-19T16:35:48+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `25.99x` (raw: `25.99`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-19T16:35:48+00:00`)
- **[F22]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:35:48+00:00`)
- **[F23]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:35:48+00:00`)
- **[F24]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:35:48+00:00`)
- **[F25]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.003638` (raw: `0.003638`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-19T16:35:48+00:00`)
- **[F26]** Jupiter quote vs CoinGecko spot price gap = `+0.76%` (raw: `0.76`) — `Calculated from F25 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-19T16:35:48+00:00`)
- **[F27]** Jupiter reported price impact ($1,000 buy) = `-0.0086%` (raw: `-0.0086`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-19T16:35:48+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
