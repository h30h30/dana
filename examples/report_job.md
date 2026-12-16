# Dana Research Memo: DogWifJob (JOB) on Solana

> **As of:** `2026-12-16T20:50:04+00:00` | **Mint:** `9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (25/25 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump)

## Bottom line
DogWifJob (JOB) trades at a spot price of $0.003530 [F01] with a verified market cap of $3.44M [F03] and a fully diluted valuation of $3.44M [F02]. The asset receives a risk score of 25 out of one hundred [RISK] and a low risk level classification [RISK], accompanied by a caution execution guard [RISK]. Two risk evaluation rules were triggered [RISK]: combined top-five pool liquidity is $221.40K [F10] (falling under the two hundred fifty thousand dollar threshold) [RISK], and an executable one thousand dollar [RISK] Jupiter quote deviates by +1.82% [F28] from the spot price, surpassing the 1.5% [RISK] threshold. Zero block reasons and one caution reason were recorded [RISK].

## Market, Liquidity & Holder Analysis
Twenty-four hour DEX volume stands at $1.58M [F04], resulting in a volume-to-liquidity ratio of 7.12x [F15] against the combined top-five pool liquidity of $221.40K [F10]. Single-sided token reserves across pools equal $110.63K [F05]. The primary pumpswap liquidity pool accounts for $220.24K [F11] in liquidity, features an age of 50.1 days [F14], and recorded a twenty-four hour price change of +72.31% [F12]. Transaction activity in the primary pool shows an affirmative buy share of 47.9% [F13], comprising eleven thousand nine hundred seventy-six buys and thirteen thousand ten sells [F13]. Over a thirty-day window, the token achieved a high price of $0.007864 [F18] and a low price of $0.001204 [F19], creating a drawdown from the thirty-day high of -55.11% [F20] alongside a peak-to-median daily volume lumpiness ratio of 1.89x [F21]. On-chain holder metrics reflect two thousand nine hundred ninety-nine total holders [F08], with the top ten holders controlling a combined share of 11.17% [F16], which matches the untagged concentration metric of 11.17% [F17].

## Context & Recent Signals
GeckoTerminal awards the token a score of 85.5 out of one hundred [F06] with verified metadata [F07]. On-chain standards indicate an SPL Token-2022 implementation [F24] where mint authority is revoked [F25] and freeze authority is revoked [F26]. Executable routing via Jupiter for a one thousand dollar USDC purchase yields a price of $0.003595 [F27], a price gap of +1.82% [F28], and a reported price impact of -0.0197% [F29]. External context monitoring retrieved zero matched CoinGecko AI insights [F22] and zero matched CoinGecko news articles [F23].

## Risks and Unknowns
The risk rules version

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'dogwifjob'.
- No CoinGecko News articles found for coin_id 'dogwifjob'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.003530** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$3.44M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$3.44M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.58M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$110.63K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.5/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **2,999** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **11.17%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$221.40K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$220.24K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+72.31%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **47.9% (11,976 buys / 13,010 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **50.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **7.12x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **11.17%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **11.17%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.007864** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.001204** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-55.11%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1.89x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.003595** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.82%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0197%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $221,399 | < $250,000 | +15 |
| holder_concentration | **PASS** | 11.17% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 1201.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 7.12x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.5 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +1.82% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JOB / SOL | pumpswap | $220.24K | $1.57M | 2026-10-27 |
| JOB / SOL | orca | $155.08 | $2.94K | 2026-10-28 |
| JOB / SOL | meteora | $48.88 | $694.24 | 2026-10-29 |
| MCDOGE / JOB | pump-fun | $943.56 | $2.08 | 2026-12-06 |
| CHR / JOB | orca | $13.91 | $1.26 | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 11: claimed '2.0', does not match cited source(s): [RISK]=25/100.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (25/25 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.003530` (raw: `0.003530349578`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-16T20:50:04+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$3.44M` (raw: `3438868.12533554`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-16T20:50:04+00:00`)
- **[F03]** Verified market cap (USD) = `$3.44M` (raw: `3438919.07319385`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-16T20:50:04+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.58M` (raw: `1576931.38650192`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-16T20:50:04+00:00`)
- **[F05]** Single-sided token reserve across pools = `$110.63K` (raw: `110634.36001506599`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-16T20:50:04+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.5/100` (raw: `85.5`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/info` (as of `2026-12-16T20:50:04+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/info` (as of `2026-12-16T20:50:04+00:00`)
- **[F08]** Total onchain holders = `2,999` (raw: `2999`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/info` (as of `2026-12-16T20:50:04+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `11.17%` (raw: `11.1671`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/info` (as of `2026-12-16T20:50:04+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$221.40K` (raw: `221399.14`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-16T20:50:04+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$220.24K` (raw: `220237.71`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` (as of `2026-12-16T20:50:04+00:00`)
- **[F12]** Primary pool 24h price change = `+72.31%` (raw: `72.31`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` (as of `2026-12-16T20:50:04+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `47.9% (11,976 buys / 13,010 sells)` (raw: `47.9`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-16T20:50:04+00:00`)
- **[F14]** Primary pool age = `50.1 days` (raw: `1201.6`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-16T20:50:04+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `7.12x` (raw: `7.12`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-16T20:50:04+00:00`)
- **[F16]** Top 10 holders combined share = `11.17%` (raw: `11.17`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-16T20:50:05+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `11.17%` (raw: `11.17`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-16T20:50:05+00:00`)
- **[F18]** 30-day high price = `$0.007864` (raw: `0.007864269989140615`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-16T20:50:05+00:00`)
- **[F19]** 30-day low price = `$0.001204` (raw: `0.0012041614115651587`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-16T20:50:05+00:00`)
- **[F20]** Drawdown from 30-day high = `-55.11%` (raw: `-55.11`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-16T20:50:05+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `1.89x` (raw: `1.89`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-16T20:50:05+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=dogwifjob` (as of `2026-12-16T20:50:04+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=dogwifjob` (as of `2026-12-16T20:50:04+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:50:05+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:50:05+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:50:05+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.003595` (raw: `0.003595`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-16T20:50:05+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.82%` (raw: `1.82`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-16T20:50:05+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0197%` (raw: `-0.0197`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-16T20:50:05+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
