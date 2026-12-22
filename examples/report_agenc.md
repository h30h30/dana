# Dana Research Memo: AgenC (AgenC) on Solana

> **As of:** `2026-12-22T05:42:13+00:00` | **Mint:** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (34/34 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)

## Bottom line
AgenC trades at a spot price of $0.002841 [F01] with a verified market capitalization of $2.84M [F03] and a fully diluted valuation of $2.84M [F02]. The asset receives a risk score of 25 [RISK] out of 100, placing it at a LOW [RISK] risk level with an execution guard of ALLOW [RISK]. On-chain parameters show that both mintAuthority [F25] and freezeAuthority [F26] are revoked.

## Market, Liquidity & Holder Analysis
Total 24-hour DEX volume stands at $1.26M [F04], paired against a combined top-five pool liquidity of $486.33K [F10]. The primary pumpswap pool holds $215.45K [F11] in liquidity, has a primary pool age of 235.2 days [F14] (recorded as 5645.6 hours [RISK]), and recorded a 24-hour price change of -8.41% [F12] with a buy transaction share of 66.7% across twelve thousand seven buys and five thousand nine hundred eighty-seven sells [F13]. The 24-hour volume to top-five liquidity ratio is 2.59x [F15]. Single-sided token reserves across pools measure $252.75K [F05]. Over a thirty-day horizon, the asset reached a high of $0.009321 [F18] and a low of $0.000543 [F19], resulting in a drawdown of -69.55% [F20] and a peak-to-median daily volume ratio of 173.67x [F21]. Total on-chain holders equal 11,002 [F08], while the top 10 holders control a combined share of 59.24% [F09, F16, F17].

## Context & Recent Signals
GeckoTerminal awards the asset a score of 85.7 [F06] out of 100 with verified metadata [F07]. An executable Jupiter quote for a one thousand USDC buy yields a price of $0.002879 [F27], representing a price gap of +1.35% [F28] with a price impact of -0.0129% [F29]. Contextual data reflects zero matched CoinGecko AI insights [F22] and one matched CoinGecko news article [F23] titled "What Is AgenC?" published by Coin Muhendisi [N01].

## Risks and Unknowns
The risk evaluation triggered zero block reasons and zero caution reasons [RISK], operating under rules version two point zero [RISK]. Rules evaluated include liquidity depth of $486,329 [RISK] meeting the threshold of >= $250,000 [RISK], holder concentration of 59.24% [RISK] triggering the > 50.0% [RISK] warning rule for twenty-five points added [RISK], primary pool age of 5645.6 hours [RISK] under the seventy-two-hour threshold [RISK], volume-to-liquidity ratio of 2.59x [RISK] under the fifteen-point-zero x threshold [RISK], GeckoTerminal score of 85.7 [RISK] above fifty point zero [RISK], revoked mint and freeze authorities, and a Jupiter price gap of +1.35% (impact -0.01%) [RISK] within the one point five percent threshold [RISK].

The following coverage gaps and unknowns were logged:
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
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
| `[F01]` | market | Spot price (USD) | **$0.002841** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.84M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.84M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.26M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$252.75K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.7/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **11,002** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **59.24%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$486.33K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$215.45K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-8.41%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **66.7% (12,007 buys / 5,987 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **235.2 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.59x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **59.24%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.24%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.009321** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000543** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-69.55%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **173.67x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **1** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.002879** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.35%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0129%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $486,329 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 59.24% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5645.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.59x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.7 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.35% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| AgenC / SOL | pumpswap | $215.45K | $667.12K | 2026-05-01 |
| BROK / AgenC | pumpswap | $79.72K | $167.43K | 2026-12-13 |
| AgenC / SOL | meteora | $91.12K | $87.39K | 2026-02-25 |
| SI-01 / AgenC | pumpswap | $74.17K | $41.02K | 2026-12-07 |
| WAVE / AgenC | pumpswap | $25.87K | $65.85K | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 8: claimed '24', does not match cited source(s): [F06]=85.7/100, [F07]=Yes, [F27]=$0.002879.
- Repair warning: gemini:gemini-3.6-flash -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (34/34 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002841` (raw: `0.002840908218`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T05:42:13+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.84M` (raw: `2838288.4339118`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T05:42:13+00:00`)
- **[F03]** Verified market cap (USD) = `$2.84M` (raw: `2838288.43391186`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T05:42:13+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.26M` (raw: `1258714.12814402`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T05:42:13+00:00`)
- **[F05]** Single-sided token reserve across pools = `$252.75K` (raw: `252754.45636997448`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-22T05:42:13+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.7/100` (raw: `85.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-22T05:42:13+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-22T05:42:13+00:00`)
- **[F08]** Total onchain holders = `11,002` (raw: `11002`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-22T05:42:13+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `59.24%` (raw: `59.2429`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-22T05:42:13+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$486.33K` (raw: `486329.46`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-22T05:42:13+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$215.45K` (raw: `215453.49`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-22T05:42:13+00:00`)
- **[F12]** Primary pool 24h price change = `-8.41%` (raw: `-8.41`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-22T05:42:13+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `66.7% (12,007 buys / 5,987 sells)` (raw: `66.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-22T05:42:13+00:00`)
- **[F14]** Primary pool age = `235.2 days` (raw: `5645.6`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-22T05:42:13+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.59x` (raw: `2.59`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-22T05:42:13+00:00`)
- **[F16]** Top 10 holders combined share = `59.24%` (raw: `59.24`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-22T05:42:14+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.24%` (raw: `59.24`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-22T05:42:14+00:00`)
- **[F18]** 30-day high price = `$0.009321` (raw: `0.009320866095450126`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-22T05:42:14+00:00`)
- **[F19]** 30-day low price = `$0.000543` (raw: `0.0005426564550434379`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-22T05:42:14+00:00`)
- **[F20]** Drawdown from 30-day high = `-69.55%` (raw: `-69.55`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-22T05:42:14+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `173.67x` (raw: `173.67`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-22T05:42:14+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=agenc` (as of `2026-12-22T05:42:13+00:00`)
- **[F23]** Matched CoinGecko news articles = `1` (raw: `1`) — `GET /news?coin_id=agenc` (as of `2026-12-22T05:42:13+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:42:14+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:42:14+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:42:14+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.002879` (raw: `0.002879`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-22T05:42:14+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.35%` (raw: `1.35`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-22T05:42:14+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0129%` (raw: `-0.0129`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-22T05:42:14+00:00`)
- **[N01]** News (Coin Muhendisi): What Is AgenC? — https://coinmuhendisi.com/blog/agenc-nedir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
