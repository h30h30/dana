# Dana Research Memo: Peanut the Squirrel (Pnut) on Solana

> **As of:** `2026-12-21T04:04:59+00:00` | **Mint:** `2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` | **Arms Active:** `6/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (37/37 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump)

## Bottom line
Peanut the Squirrel (Pnut) trades at a spot price of $0.007746 [F01] with a verified market cap of $7.75M [F03] and a fully diluted valuation of $7.75M [F02]. The asset earns a risk score of 25/100 [RISK] and an execution guard status of ALLOW [RISK], backed by revoked mint and freeze authorities [RISK]. However, significant holder concentration requires close monitoring [RISK].

## Market, Liquidity & Holder Analysis
The token exhibits a twenty-four-hour DEX volume of $1.23M [F04] against a top-five combined pool liquidity of $1.03M [F10] ($1,025,693 [RISK]), establishing a volume-to-liquidity ratio of 1.20x [F15]. The primary Raydium pool holds $1.02M [F11] in liquidity and has an age of 780.5 days [F14] (18733.0 hours [RISK]). Over the past twenty-four hours, the primary pool gained +44.86% [F12] with a buy transaction share of 49.2% (four thousand four hundred seventy-four buys versus four thousand six hundred seventeen sells) [F13]. Single-sided token reserves across pools stand at $1.40M [F05]. 

Price action over the past thirty days spans a high of $0.030972 [F18] and a low of $0.001295 [F19], representing a drawdown of -74.99% [F20] from its peak. Daily volume lumpiness shows a peak-to-median ratio of 23.63x [F21]. On-chain metrics show a total of seventy-nine thousand eight hundred seven holders [F08]. The top ten holders control 74.66% [F09] of the supply, which triggered a holder concentration risk rule [RISK].

## Context & Recent Signals
The asset has a GeckoTerminal score of 89.6/100 [F06] (89.6 [RISK]), though verified metadata is listed as No [F07]. The token uses the standard SPL Token [F22] program. On-chain authority checks confirm that both mintAuthority [F23] and freezeAuthority [F24] are revoked [RISK]. Jupiter routing for a one thousand USDC buy yields an executable price of $0.007771 [F25], resulting in a minor price gap of +0.32% [F26] over spot and a price impact of -0.0028% [F27]. 

## Risks and Unknowns
The risk evaluation yielded a score of 25/100 [RISK] resulting in a LOW [RISK] risk level and an ALLOW [RISK] execution guard. Zero rules were blocked, and zero caution reasons were flagged [RISK]. One rule triggered: the top ten untagged holders own 74.66% [RISK] of the supply (> 50.0% threshold) [RISK], adding twenty-five points [RISK]. All other evaluated rules passed, including liquidity depth ($1,025,693 [RISK] vs threshold >= $250,000 [RISK]), primary pool age (18733.0 hours [RISK] vs threshold < 72.0 hours [RISK]), volume-to-liquidity ratio (1.20x [RISK] vs threshold > 15.0x [RISK]), GeckoTerminal score (89.6 [RISK] vs threshold < 50.0 [RISK]), revoked mint and freeze authorities [RISK], and Jupiter price gap (+0.32% [RISK] vs threshold <= 1.5% [RISK]).

Logged coverage gaps and unknowns:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- Token has no linked coingecko_coin_id; Coin Insights and News arms were skipped.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- Token has no linked coingecko_coin_id; Coin Insights and News arms were skipped.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.007746** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$7.75M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$7.75M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.23M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$1.40M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **No** | Direct API |
| `[F08]` | metadata | Total onchain holders | **79,807** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **74.66%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$1.03M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$1.02M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+44.86%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **49.2% (4,474 buys / 4,617 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **780.5 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.20x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **74.66%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **74.66%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.030972** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.001295** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-74.99%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **23.63x** | Calculated |
| `[F22]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F23]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F24]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F25]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.007771** | Calculated |
| `[F26]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.32%** | Calculated |
| `[F27]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0028%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $1,025,693 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 74.66% | > 50.0% | +25 |
| young_top_pool | **PASS** | 18733.0h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.20x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.32% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| Pnut / SOL | raydium | $1.02M | $1.23M | 2024-10-31 |
| Pnut / DFN | orca | $492.23 | $457.12 | 2026-04-05 |
| Pnut / SOL | meteora | $259.51 | $78.79 | 2026-12-19 |
| Pnut / SOL | orca | $273.45 | $69.37 | 2024-11-03 |
| Pnut / SOL | raydium-clmm | $417.88 | $38.61 | 2024-10-31 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (37/37 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.007746` (raw: `0.007746466689`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-21T04:04:59+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$7.75M` (raw: `7745207.56827962`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-21T04:04:59+00:00`)
- **[F03]** Verified market cap (USD) = `$7.75M` (raw: `7745209.21269436`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-21T04:04:59+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.23M` (raw: `1229482.01772123`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-21T04:04:59+00:00`)
- **[F05]** Single-sided token reserve across pools = `$1.40M` (raw: `1401204.6969765413`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump` (as of `2026-12-21T04:04:59+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/info` (as of `2026-12-21T04:04:59+00:00`)
- **[F07]** GT verified metadata = `No` (raw: `False`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/info` (as of `2026-12-21T04:04:59+00:00`)
- **[F08]** Total onchain holders = `79,807` (raw: `79807`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/info` (as of `2026-12-21T04:04:59+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `74.66%` (raw: `74.655`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/info` (as of `2026-12-21T04:04:59+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$1.03M` (raw: `1025693.1`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-21T04:05:01+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$1.02M` (raw: `1024250.02`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` (as of `2026-12-21T04:05:01+00:00`)
- **[F12]** Primary pool 24h price change = `+44.86%` (raw: `44.86`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` (as of `2026-12-21T04:05:01+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `49.2% (4,474 buys / 4,617 sells)` (raw: `49.2`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-21T04:05:01+00:00`)
- **[F14]** Primary pool age = `780.5 days` (raw: `18733.0`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-21T04:05:01+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.20x` (raw: `1.2`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-21T04:04:59+00:00`)
- **[F16]** Top 10 holders combined share = `74.66%` (raw: `74.66`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-21T04:05:02+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `74.66%` (raw: `74.66`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-21T04:05:02+00:00`)
- **[F18]** 30-day high price = `$0.030972` (raw: `0.03097165472769677`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-21T04:05:02+00:00`)
- **[F19]** 30-day low price = `$0.001295` (raw: `0.0012947925694888158`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-21T04:05:02+00:00`)
- **[F20]** Drawdown from 30-day high = `-74.99%` (raw: `-74.99`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-21T04:05:02+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `23.63x` (raw: `23.63`) — `GET /onchain/networks/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-21T04:05:02+00:00`)
- **[F22]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:05:02+00:00`)
- **[F23]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:05:02+00:00`)
- **[F24]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:05:02+00:00`)
- **[F25]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.007771` (raw: `0.007771`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-21T04:05:02+00:00`)
- **[F26]** Jupiter quote vs CoinGecko spot price gap = `+0.32%` (raw: `0.32`) — `Calculated from F25 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-21T04:05:02+00:00`)
- **[F27]** Jupiter reported price impact ($1,000 buy) = `-0.0028%` (raw: `-0.0028`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-21T04:05:02+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
