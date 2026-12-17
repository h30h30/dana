# Dana Research Memo: DogWifJob (JOB) on Solana

> **As of:** `2026-12-17T04:45:45+00:00` | **Mint:** `9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` | **Arms Active:** `7/7` | **Risk:** `15/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (33/33 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump)

## Bottom line
DogWifJob (JOB) [meta] trades at a spot price of $0.002537 [F01] with a verified market cap of $2.47M [F03] and a fully diluted valuation (FDV) of $2.47M [F02]. The asset receives an overall risk score of 15/100 [RISK] (LOW level [RISK]) with an execution guard status of ALLOW [RISK]. The only triggered rule is a low liquidity warning [RISK] because combined top-five pool liquidity sits at $190.12K [F10] (below the $250,000 threshold [RISK]). On-chain security properties are favorable as both mint and freeze authorities are revoked [RISK]. No coverage gaps were logged [unknowns] beyond the specified unknown parameters.

## Market, Liquidity & Holder Analysis
The asset features twenty-four-hour DEX volume of $1.40M [F04], resulting in a volume-to-liquidity ratio of 7.36x [F15] against top-five pool liquidity of $190.12K [F10]. Single-sided token reserves across pools amount to $94.63K [F05]. The primary pool on pumpswap accounts for $188.97K [F11] in liquidity and is fifty point four days old [F14], demonstrating a primary pool age well above the seventy-two-hour safety threshold [RISK]. Over the past twenty-four hours, the primary pool experienced a price change of -5.78% [F12] with a buy transaction share of 48.5% [F13], comprising eleven thousand two hundred forty-seven buys out of eleven thousand nine hundred fifty-seven sells [F13]. 

The token has a total of three thousand forty-one on-chain holders [F08]. The top ten holders combined share is 10.77% [F16], which satisfies normal concentration bounds [RISK]. The top ten untagged wallets share (excluding zero labeled CEX, LP, or vault wallets) is also 10.77% [F17]. 

## Context & Recent Signals
Over a thirty-day window, JOB [meta] reached a high price of $0.007864 [F18] and a low price of $0.001204 [F19], yielding a drawdown from the thirty-day high of -68.00% [F20]. Volume lumpiness, measured by the peak-to-median daily volume ratio, stands at 1.89x [F21]. On-chain standards reveal the token uses the SPL Token-2022 program [F24]. A Jupiter executable quote for a one thousand USDC buy yields an executable price of $0.002571 [F27], a price gap of +1.33% [F28] compared to the spot price, and a reported price impact of -0.0215% [F29]. Matched CoinGecko AI insights stand at zero [F22], and matched CoinGecko news articles total zero [F23].

## Risks and Unknowns
The risk profile is anchored by a score of 15/100 [RISK] and an ALLOW [RISK] execution guard. One rule was triggered [RISK]: the low liquidity warning [RISK] due to top-five pool liquidity of $190.12K [F10] falling under the $250,000 mark [RISK]. All other evaluated rules passed, including holder concentration (10.77% actual versus a threshold of 30.0% or less [RISK]), primary pool age (twelve hundred nine point five hours actual versus a threshold of seventy-two hours or more [RISK]), twenty-four-hour volume-to-liquidity ratio (7.36x actual versus a threshold above 15.0x [RISK]), GeckoTerminal score (85.5 [RISK] actual versus a threshold below 50.0 [RISK]), active mint authority (revoked [RISK]), active freeze authority (revoked [RISK]), and Jupiter price gap (+1.33% actual versus a threshold of 1.5% or less [RISK]). 

Logged unknowns and structural caveats include:
- Token includes bonding-curve launchpad metadata (graduated=False) [unknowns].
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets [unknowns].
- No CoinGecko AI Insights found for coin_id 'dogwifjob' [unknowns].
- No CoinGecko News articles found for coin_id 'dogwifjob' [unknowns].
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata [unknowns].

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'dogwifjob'.
- No CoinGecko News articles found for coin_id 'dogwifjob'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.002537** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.47M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.47M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.40M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$94.63K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.5/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **3,041** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **10.77%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$190.12K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$188.97K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-5.78%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **48.5% (11,247 buys / 11,957 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **50.4 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **7.36x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **10.77%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **10.77%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.007864** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.001204** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-68.00%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1.89x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.002571** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.33%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0215%** | Direct API |

## 2. Rule-Based Risk Card — 15/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $190,118 | < $250,000 | +15 |
| holder_concentration | **PASS** | 10.77% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 1209.5h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 7.36x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.5 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.33% (impact -0.02%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JOB / SOL | pumpswap | $188.97K | $1.40M | 2026-10-27 |
| JOB / SOL | orca | $159.53 | $2.94K | 2026-10-28 |
| JOB / SOL | meteora | $50.42 | $162.94 | 2026-10-29 |
| MCDOGE / JOB | pump-fun | $851.19 | $1.33 | 2026-12-06 |
| CHR / JOB | orca | $88.00 | $2.99 | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (33/33 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002537` (raw: `0.002536938292`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-17T04:45:45+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.47M` (raw: `2471198.96694938`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-17T04:45:45+00:00`)
- **[F03]** Verified market cap (USD) = `$2.47M` (raw: `2471235.57850011`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-17T04:45:45+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.40M` (raw: `1399674.62229043`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-17T04:45:45+00:00`)
- **[F05]** Single-sided token reserve across pools = `$94.63K` (raw: `94633.44336498149`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump` (as of `2026-12-17T04:45:45+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.5/100` (raw: `85.5`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/info` (as of `2026-12-17T04:45:45+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/info` (as of `2026-12-17T04:45:45+00:00`)
- **[F08]** Total onchain holders = `3,041` (raw: `3041`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/info` (as of `2026-12-17T04:45:45+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `10.77%` (raw: `10.7689`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/info` (as of `2026-12-17T04:45:45+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$190.12K` (raw: `190117.6`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-17T04:45:45+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$188.97K` (raw: `188968.47`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` (as of `2026-12-17T04:45:45+00:00`)
- **[F12]** Primary pool 24h price change = `-5.78%` (raw: `-5.78`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` (as of `2026-12-17T04:45:45+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `48.5% (11,247 buys / 11,957 sells)` (raw: `48.5`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-17T04:45:45+00:00`)
- **[F14]** Primary pool age = `50.4 days` (raw: `1209.5`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-17T04:45:45+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `7.36x` (raw: `7.36`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-17T04:45:45+00:00`)
- **[F16]** Top 10 holders combined share = `10.77%` (raw: `10.77`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-17T04:45:45+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `10.77%` (raw: `10.77`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-17T04:45:45+00:00`)
- **[F18]** 30-day high price = `$0.007864` (raw: `0.007864269989140615`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-17T04:45:45+00:00`)
- **[F19]** 30-day low price = `$0.001204` (raw: `0.0012041614115651587`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-17T04:45:45+00:00`)
- **[F20]** Drawdown from 30-day high = `-68.00%` (raw: `-68.0`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-17T04:45:45+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `1.89x` (raw: `1.89`) — `GET /onchain/networks/solana/tokens/9Pq7aLAbhDG2tTnS22cm6kuysZVcZpLFE368HWuypump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-17T04:45:45+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=dogwifjob` (as of `2026-12-17T04:45:45+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=dogwifjob` (as of `2026-12-17T04:45:45+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:45:46+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:45:46+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:45:46+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.002571` (raw: `0.002571`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-17T04:45:46+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.33%` (raw: `1.33`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-17T04:45:46+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0215%` (raw: `-0.0215`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-17T04:45:46+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
