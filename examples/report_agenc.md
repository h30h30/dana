# Dana Research Memo: AgenC (AgenC) on Solana

> **As of:** `2026-12-17T17:40:43+00:00` | **Mint:** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (22/22 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)

## Bottom line
AgenC (AgenC) trades at a spot price of $0.002956 [F01] with a fully diluted valuation and verified market cap of $2.95M [F02, F03]. The asset carries a risk score of 25/100 [RISK] with an execution guard status of ALLOW [RISK], reflecting a low overall risk rating. While on-chain mint and freeze authorities are revoked [F25, F26] and top-5 pool liquidity is healthy at $503.46K [F10], concentration remains elevated with the top ten holders controlling 58.72% [F09] of the supply, triggering a concentration warning [RISK].

## Market, Liquidity & Holder Analysis
The token's twenty-four-hour DEX volume is logged at $7.23M [F04], yielding a volume-to-top-five-liquidity ratio of 14.36x [F15]. Across pools, the single-sided token reserve stands at $281.88K [F05]. The primary pool on pumpswap accounts for $218.34K [F11] in liquidity and has survived for 230.7 days (5,537.6 hours) [F14, RISK]. Over the past twenty-four hours, the primary pool experienced a price contraction of -40.55% [F12] alongside a buy transaction share of 68.9% across forty-eight thousand six hundred seventeen buys and twenty-one thousand nine hundred twenty-nine sells [F13]. 

Holder distribution spans eleven thousand one hundred eighty-eight total on-chain holders [F08]. The top ten holders combined share is 58.72% [F16], which matches the top ten untagged wallets share as zero labeled CEX, LP, or vault wallets were identified [F17]. Over a thirty-day window, AgenC recorded a high of $0.009321 [F18] and a low of $0.000543 [F19], resulting in a drawdown from its thirty-day high of -68.28% [F20]. Volume lumpiness is pronounced with a peak-to-median daily volume ratio of 241.09x [F21]. The GeckoTerminal score is registered at 81.3/100 [F06] with verified metadata [F07].

## Context & Recent Signals
On-chain execution via Jupiter for a one thousand dollar USDC buy yields an executable price of $0.002995 [F27] with a price gap of +1.30% [F28] compared to the CoinGecko spot price and a reported price impact of -0.0086% [F29]. Contextual tracking reveals zero matched CoinGecko AI insights [F22] and one matched news article [F23] titled "What Is AgenC?" published by Coin Muhendisi [N01] on July twenty-fourth, two thousand twenty-six [N01].

## Risks and Unknowns
The evaluation flagged one trigger under holder concentration rules, noting that the top ten untagged holders own more than fifty percent of the supply [RISK]. All other rules passed, including liquidity depth [RISK], pool age [RISK], volume-to-liquidity ratios [RISK], GeckoTerminal scores [RISK], revoked mint and freeze authorities [RISK], and Jupiter price alignment [RISK]. 

The following coverage gaps and unknowns were logged:
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'agenc'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'agenc'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.002956** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.95M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.95M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$7.23M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$281.88K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **81.3/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **11,188** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **58.72%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$503.46K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$218.34K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-40.55%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **68.9% (48,617 buys / 21,929 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **230.7 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **14.36x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **58.72%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **58.72%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.009321** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000543** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-68.28%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **241.09x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **1** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (okx) | **$0.002995** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.30%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0086%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $503,463 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 58.72% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5537.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 14.36x | > 15.0x | +0 |
| low_gt_score | **PASS** | 81.3 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.30% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| AgenC / SOL | pumpswap | $218.34K | $3.63M | 2026-05-01 |
| BROK / AgenC | pumpswap | $95.26K | $1.60M | 2026-12-13 |
| AgenC / SOL | meteora | $93.92K | $400.08K | 2026-02-25 |
| SI-01 / AgenC | pumpswap | $69.63K | $133.24K | 2026-12-07 |
| WAVE / AgenC | pumpswap | $26.32K | $262.37K | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (22/22 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002956` (raw: `0.002956205046`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-17T17:40:43+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.95M` (raw: `2953512.27306535`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-17T17:40:43+00:00`)
- **[F03]** Verified market cap (USD) = `$2.95M` (raw: `2953515.62284228`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-17T17:40:43+00:00`)
- **[F04]** 24h DEX volume (USD) = `$7.23M` (raw: `7230799.55742384`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-17T17:40:43+00:00`)
- **[F05]** Single-sided token reserve across pools = `$281.88K` (raw: `281877.0030637679`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-17T17:40:43+00:00`)
- **[F06]** GeckoTerminal (GT) score = `81.3/100` (raw: `81.3`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-17T17:40:43+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-17T17:40:43+00:00`)
- **[F08]** Total onchain holders = `11,188` (raw: `11188`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-17T17:40:43+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `58.72%` (raw: `58.7207`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-17T17:40:43+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$503.46K` (raw: `503463.49`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-17T17:40:43+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$218.34K` (raw: `218342.02`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-17T17:40:43+00:00`)
- **[F12]** Primary pool 24h price change = `-40.55%` (raw: `-40.55`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-17T17:40:43+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `68.9% (48,617 buys / 21,929 sells)` (raw: `68.9`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-17T17:40:43+00:00`)
- **[F14]** Primary pool age = `230.7 days` (raw: `5537.6`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-17T17:40:43+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `14.36x` (raw: `14.36`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-17T17:40:43+00:00`)
- **[F16]** Top 10 holders combined share = `58.72%` (raw: `58.72`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-17T17:40:44+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `58.72%` (raw: `58.72`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-17T17:40:44+00:00`)
- **[F18]** 30-day high price = `$0.009321` (raw: `0.009320866095450126`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-17T17:40:44+00:00`)
- **[F19]** 30-day low price = `$0.000543` (raw: `0.0005426564550434379`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-17T17:40:44+00:00`)
- **[F20]** Drawdown from 30-day high = `-68.28%` (raw: `-68.28`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-17T17:40:44+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `241.09x` (raw: `241.09`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-17T17:40:44+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=agenc` (as of `2026-12-17T17:40:43+00:00`)
- **[F23]** Matched CoinGecko news articles = `1` (raw: `1`) — `GET /news?coin_id=agenc` (as of `2026-12-17T17:40:43+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T17:40:44+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T17:40:44+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T17:40:44+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (okx) = `$0.002995` (raw: `0.002995`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-17T17:40:44+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.30%` (raw: `1.3`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-17T17:40:44+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0086%` (raw: `-0.0086`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-17T17:40:44+00:00`)
- **[N01]** News (Coin Muhendisi): What Is AgenC? — https://coinmuhendisi.com/blog/agenc-nedir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
