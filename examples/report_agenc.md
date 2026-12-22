# Dana Research Memo: AgenC (AgenC) on Solana

> **As of:** `2026-12-22T18:48:14+00:00` | **Mint:** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` | **Arms Active:** `7/7` | **Risk:** `35/100 (MODERATE)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (11/11 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)

## Bottom line
AgenC trades at a spot price of $0.002449 [F01] with a verified market cap of $2.45M [F03] and an FDV of $2.45M [F02]. The asset carries a risk score of thirty-five out of one hundred [RISK] and a moderate [RISK] risk level with a caution [RISK] execution guard. Risk triggers include high holder concentration and a Jupiter quote gap of plus one point eight zero percent [RISK]. On-chain authorities for minting and freezing are successfully revoked [RISK].

## Market, Liquidity & Holder Analysis
Combined liquidity across the top five pools sits at $438.28K [F10], while the primary pumpswap pool accounts for $201.06K [F11] with an age of two hundred thirty-five point eight days [F14]. The primary pool saw a price change of minus eight point seven four percent [F12] over twenty-four hours alongside a buy transaction share of sixty-six point seven percent, consisting of ten thousand eight hundred seventy-nine buys and five thousand four hundred thirty-eight sells [F13]. Twenty-four hour DEX volume reached $1.13M [F04], yielding a volume-to-liquidity ratio of two point five eight times [F15]. Across ten thousand nine hundred twenty-nine total on-chain holders [F08], the top ten wallets control fifty-nine point four seven percent [F16] of the supply, all of which are untagged [F17]. Over a thirty-day window, the token reached a high of $0.009321 [F18] and a low of $0.000543 [F19], presenting a drawdown of minus seventy-three point seven two percent [F20] and a volume lumpiness ratio of one hundred seventy-three point six seven times [F21]. 

## Context & Recent Signals
GeckoTerminal assigns the token a score of eighty-five point seven out of one hundred [F06] with verified metadata [F07]. Matched CoinGecko AI insights total zero [F22], while one [F23] news article was matched titled What Is AgenC? published by Coin Muhendisi [N01]. On-chain routing via Jupiter yields an executable price of $0.002493 for a one thousand dollar USDC buy [F27], showing a price gap of plus one point eight zero percent [F28] compared to spot and a reported price impact of minus zero point zero one eight five percent [F29].

## Risks and Unknowns
Evaluated risk rules triggered warnings for top ten untagged holders owning fifty-nine point four seven percent of supply (> 50.0%) [RISK] and a Jupiter quote gap of plus one point eight zero percent exceeding the one point five percent threshold [RISK]. Unresolved unknowns logged in the ledger include: Token includes bonding-curve launchpad metadata (graduated=False); Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets; No CoinGecko AI Insights found for coin_id 'agenc'; Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'agenc'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.002449** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.45M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.45M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.13M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$226.03K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.7/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **10,929** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **59.47%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$438.28K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$201.06K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-8.74%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **66.7% (10,879 buys / 5,438 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **235.8 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.58x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **59.47%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.47%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.009321** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000543** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-73.72%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **173.67x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **1** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.002493** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.80%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0185%** | Direct API |

## 2. Rule-Based Risk Card — 35/100 (MODERATE) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $438,283 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 59.47% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5658.7h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.58x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.7 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +1.80% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| AgenC / SOL | pumpswap | $201.06K | $586.36K | 2026-05-01 |
| BROK / AgenC | pumpswap | $62.58K | $159.88K | 2026-12-13 |
| AgenC / SOL | meteora | $86.70K | $79.81K | 2026-02-25 |
| SI-01 / AgenC | pumpswap | $59.93K | $39.92K | 2026-12-07 |
| WAVE / AgenC | pumpswap | $28.01K | $56.08K | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (11/11 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002449` (raw: `0.002449095102`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T18:48:14+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.45M` (raw: `2446831.66916931`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T18:48:14+00:00`)
- **[F03]** Verified market cap (USD) = `$2.45M` (raw: `2446831.84094086`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T18:48:14+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.13M` (raw: `1129359.41448095`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T18:48:14+00:00`)
- **[F05]** Single-sided token reserve across pools = `$226.03K` (raw: `226027.5284737571`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T18:48:14+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.7/100` (raw: `85.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-22T18:48:14+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-22T18:48:14+00:00`)
- **[F08]** Total onchain holders = `10,929` (raw: `10929`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-22T18:48:14+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `59.47%` (raw: `59.4689`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-22T18:48:14+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$438.28K` (raw: `438282.73`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-22T18:48:14+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$201.06K` (raw: `201063.63`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-22T18:48:14+00:00`)
- **[F12]** Primary pool 24h price change = `-8.74%` (raw: `-8.74`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-22T18:48:14+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `66.7% (10,879 buys / 5,438 sells)` (raw: `66.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-22T18:48:14+00:00`)
- **[F14]** Primary pool age = `235.8 days` (raw: `5658.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-22T18:48:14+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.58x` (raw: `2.58`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-22T18:48:14+00:00`)
- **[F16]** Top 10 holders combined share = `59.47%` (raw: `59.47`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-22T18:48:14+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.47%` (raw: `59.47`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-22T18:48:14+00:00`)
- **[F18]** 30-day high price = `$0.009321` (raw: `0.009320866095450126`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-22T18:48:14+00:00`)
- **[F19]** 30-day low price = `$0.000543` (raw: `0.0005426564550434379`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-22T18:48:14+00:00`)
- **[F20]** Drawdown from 30-day high = `-73.72%` (raw: `-73.72`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-22T18:48:14+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `173.67x` (raw: `173.67`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-22T18:48:14+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=agenc` (as of `2026-12-22T18:48:14+00:00`)
- **[F23]** Matched CoinGecko news articles = `1` (raw: `1`) — `GET /news?coin_id=agenc` (as of `2026-12-22T18:48:14+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T18:48:15+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T18:48:15+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T18:48:15+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.002493` (raw: `0.002493`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-22T18:48:15+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.80%` (raw: `1.8`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-22T18:48:15+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0185%` (raw: `-0.0185`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-22T18:48:15+00:00`)
- **[N01]** News (Coin Muhendisi): What Is AgenC? — https://coinmuhendisi.com/blog/agenc-nedir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
