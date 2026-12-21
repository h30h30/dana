# Dana Research Memo: AgenC (AgenC) on Solana

> **As of:** `2026-12-21T20:51:35+00:00` | **Mint:** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (32/32 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)

## Bottom line
AgenC trades at a spot price of $0.002390 [F01] with a verified market cap of $2.39M [F03] and a fully diluted valuation of $2.39M [F02]. The asset receives a risk score of 25/100 [RISK] and an execution guard status of ALLOW [RISK], reflecting low protocol risk, revoked mint and freeze authorities [F25, F26], and healthy pool depth. However, holder concentration remains elevated [RISK].

## Market, Liquidity & Holder Analysis
The asset features a twenty-four-hour DEX volume of $1.15M [F04] spread across multiple pools, generating a volume-to-top-five-liquidity ratio of 2.94x [F15]. Combined liquidity in the top five pools stands at $390.13K [F10], with the primary pumpswap pool holding $196.75K [F11] and operating for 234.9 days [F14]. Single-sided token reserves across pools sit at $218.48K [F05]. Over the past twenty-four hours, the primary pool experienced a -27.92% [F12] price movement alongside 13,936 buys and 4,820 sells, resulting in a buy transaction share of 74.3% [F13]. 

On the holder front, AgenC counts 11,063 [F08] on-chain holders. The top ten wallets control a combined share of 59.51% [F16], all of which are untagged [F17]. Peak-to-median daily volume exhibits a lumpiness ratio of 203.32x [F21], and the token sits at a -74.36% [F20] drawdown from its thirty-day high of $0.009321 [F18], bounded by a thirty-day low of $0.000543 [F19].

## Context & Recent Signals
AgenC operates under the SPL Token-2022 standard [F24] with both mint authority [F25] and freeze authority [F26] successfully revoked. GeckoTerminal awards the project a score of 85.7/100 [F06] with verified metadata [F07]. Jupiter execution routing for a $1,000 USDC buy produces an executable price of $0.002403 [F27] with a minimal price impact of -0.0124% [F29], translating to a narrow +0.55% [F28] price gap against the spot price. Contextually, the token has zero matched CoinGecko AI insights [F22] and one matched news article [F23], specifically a publication titled "What Is AgenC?" by Coin Muhendisi [N01] from July 2026.

## Risks and Unknowns
Risk evaluation points are driven entirely by holder concentration, where the top ten untagged holders own 59.51% [RISK], breaching the 50.0% [RISK] warning threshold and adding 25 points [RISK] to the ledger. All other evaluated rules passed, including liquidity depth ($390,129 [RISK] versus a $250,000 threshold), pool age (5,636.8 hours [RISK]), volume-to-liquidity ratio, GeckoTerminal score, revoked authorities, and Jupiter price alignment.

The following coverage gaps and unknowns were logged:
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.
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
| `[F01]` | market | Spot price (USD) | **$0.002390** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.39M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.39M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.15M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$218.48K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.7/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **11,063** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **59.51%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$390.13K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$196.75K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-27.92%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **74.3% (13,936 buys / 4,820 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **234.9 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.94x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **59.51%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.51%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.009321** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000543** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-74.36%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **203.32x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **1** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (okx) | **$0.002403** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.55%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0124%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $390,129 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 59.51% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5636.8h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.94x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.7 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.55% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| AgenC / SOL | pumpswap | $196.75K | $655.84K | 2026-05-01 |
| BROK / AgenC | pumpswap | $59.89K | $139.79K | 2026-12-13 |
| AgenC / SOL | meteora | $64.31K | $74.22K | 2026-02-25 |
| SI-01 / AgenC | pumpswap | $48.97K | $36.44K | 2026-12-07 |
| WAVE / AgenC | pumpswap | $20.21K | $61.13K | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (32/32 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002390` (raw: `0.002389985477`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-21T20:51:35+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.39M` (raw: `2387782.38283409`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-21T20:51:35+00:00`)
- **[F03]** Verified market cap (USD) = `$2.39M` (raw: `2387782.38467341`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-21T20:51:35+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.15M` (raw: `1147558.38564861`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-21T20:51:35+00:00`)
- **[F05]** Single-sided token reserve across pools = `$218.48K` (raw: `218475.56689933347`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-21T20:51:35+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.7/100` (raw: `85.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-21T20:51:35+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-21T20:51:35+00:00`)
- **[F08]** Total onchain holders = `11,063` (raw: `11063`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-21T20:51:35+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `59.51%` (raw: `59.5104`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-21T20:51:35+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$390.13K` (raw: `390129.44`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-21T20:51:36+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$196.75K` (raw: `196748.74`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-21T20:51:36+00:00`)
- **[F12]** Primary pool 24h price change = `-27.92%` (raw: `-27.92`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-21T20:51:36+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `74.3% (13,936 buys / 4,820 sells)` (raw: `74.3`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-21T20:51:36+00:00`)
- **[F14]** Primary pool age = `234.9 days` (raw: `5636.8`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-21T20:51:36+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.94x` (raw: `2.94`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-21T20:51:35+00:00`)
- **[F16]** Top 10 holders combined share = `59.51%` (raw: `59.51`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-21T20:51:36+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.51%` (raw: `59.51`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-21T20:51:36+00:00`)
- **[F18]** 30-day high price = `$0.009321` (raw: `0.009320866095450126`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-21T20:51:36+00:00`)
- **[F19]** 30-day low price = `$0.000543` (raw: `0.0005426564550434379`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-21T20:51:36+00:00`)
- **[F20]** Drawdown from 30-day high = `-74.36%` (raw: `-74.36`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-21T20:51:36+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `203.32x` (raw: `203.32`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-21T20:51:36+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=agenc` (as of `2026-12-21T20:51:35+00:00`)
- **[F23]** Matched CoinGecko news articles = `1` (raw: `1`) — `GET /news?coin_id=agenc` (as of `2026-12-21T20:51:35+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T20:51:37+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T20:51:37+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T20:51:37+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (okx) = `$0.002403` (raw: `0.002403`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-21T20:51:37+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.55%` (raw: `0.55`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-21T20:51:37+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0124%` (raw: `-0.0124`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-21T20:51:37+00:00`)
- **[N01]** News (Coin Muhendisi): What Is AgenC? — https://coinmuhendisi.com/blog/agenc-nedir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
