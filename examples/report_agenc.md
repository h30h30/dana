# Dana Research Memo: AgenC (AgenC) on Solana

> **As of:** `2026-12-18T17:27:34+00:00` | **Mint:** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (26/26 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)

## Bottom line
AgenC trades at a spot price of $0.002970 [F01] with a verified market cap of $2.97M [F03] and a fully diluted valuation (FDV) of $2.97M [F02]. The asset records a risk score of 25/100 [RISK] translating to a low risk rating [RISK] and an execution guard of allow [RISK]. Technical hygiene is supported by revoked mint [F25] and freeze authorities [F26], alongside a clean GeckoTerminal score of 85.7/100 [F06]. However, high holder concentration demands careful monitoring.

## Market, Liquidity & Holder Analysis
Volume over the past twenty-four hours stands at $2.12M [F04], paired against a combined top-five pool liquidity of $475.63K [F10]. The volume-to-liquidity ratio is 4.46x [F15], remaining safely beneath abnormal spike parameters. The primary pumpswap pool accounts for $215.76K [F11] in liquidity, shows a twenty-four hour price shift of -2.06% [F12], and exhibits a buy transaction share of 67.8% [F13] spanning 18,256 buys versus 8,665 sells [F13]. Single-sided token reserves across pools sit at $256.62K [F05]. On-chain holders total 10,928 [F08], but the top ten wallets control a combined share of 58.63% [F16], triggering holder concentration warnings [RISK]. 

## Context & Recent Signals
The asset has maintained an extended market footprint, with the primary pool holding an age of 231.7 days [F14]. Over the trailing thirty days, AgenC reached a high price of $0.009321 [F18] and a low of $0.000543 [F19], reflecting a deep drawdown of -68.13% [F20] from its peak. Price action is marked by volume lumpiness, showing a peak-to-median daily volume ratio of 241.09x [F21]. Zero AI insights were matched [F22], while one news article titled "What Is AgenC?" was recorded from Coin Muhendisi [N01]. Execution routing via Jupiter for a $1,000 USDC buy returns an executable price of $0.003000 [F27] with a minimal price impact of -0.0148% [F29] and a negligible price gap of +0.99% [F28] against the spot price.

## Risks and Unknowns
The primary risk factor is holder concentration, with the top ten untagged wallets holding 58.63% [F17] of the supply, exceeding the fifty percent threshold [RISK]. Coverage gaps and unknowns logged for AgenC include: token includes bonding-curve launchpad metadata (graduated=False); top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets, meaning untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets; no CoinGecko AI Insights found for coin_id 'agenc'; and Token-2022 extensions detected on-chain include metadataPointer and tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'agenc'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.002970** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.97M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.97M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.12M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$256.62K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.7/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **10,928** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **58.63%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$475.63K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$215.76K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-2.06%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **67.8% (18,256 buys / 8,665 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **231.7 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **4.46x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **58.63%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **58.63%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.009321** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000543** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-68.13%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **241.09x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **1** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.003000** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.99%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0148%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $475,633 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 58.63% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5561.4h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 4.46x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.7 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.99% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| AgenC / SOL | pumpswap | $215.76K | $1.09M | 2026-05-01 |
| BROK / AgenC | pumpswap | $88.43K | $431.14K | 2026-12-13 |
| AgenC / SOL | meteora | $65.30K | $146.70K | 2026-02-25 |
| SI-01 / AgenC | pumpswap | $65.31K | $48.19K | 2026-12-07 |
| AgenC / SOL | meteora | $40.84K | $52.02K | 2026-02-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (26/26 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002970` (raw: `0.002970435539`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T17:27:34+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.97M` (raw: `2967710.38666846`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T17:27:34+00:00`)
- **[F03]** Verified market cap (USD) = `$2.97M` (raw: `2967711.07708087`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T17:27:34+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.12M` (raw: `2119373.56375533`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T17:27:34+00:00`)
- **[F05]** Single-sided token reserve across pools = `$256.62K` (raw: `256618.0237997571`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T17:27:34+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.7/100` (raw: `85.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-18T17:27:35+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-18T17:27:35+00:00`)
- **[F08]** Total onchain holders = `10,928` (raw: `10928`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-18T17:27:35+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `58.63%` (raw: `58.631`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-18T17:27:35+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$475.63K` (raw: `475632.73`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-18T17:27:35+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$215.76K` (raw: `215755.23`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-18T17:27:35+00:00`)
- **[F12]** Primary pool 24h price change = `-2.06%` (raw: `-2.06`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-18T17:27:35+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `67.8% (18,256 buys / 8,665 sells)` (raw: `67.8`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-18T17:27:35+00:00`)
- **[F14]** Primary pool age = `231.7 days` (raw: `5561.4`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-18T17:27:35+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `4.46x` (raw: `4.46`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-18T17:27:34+00:00`)
- **[F16]** Top 10 holders combined share = `58.63%` (raw: `58.63`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-18T17:27:35+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `58.63%` (raw: `58.63`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-18T17:27:35+00:00`)
- **[F18]** 30-day high price = `$0.009321` (raw: `0.009320866095450126`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-18T17:27:35+00:00`)
- **[F19]** 30-day low price = `$0.000543` (raw: `0.0005426564550434379`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-18T17:27:35+00:00`)
- **[F20]** Drawdown from 30-day high = `-68.13%` (raw: `-68.13`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-18T17:27:35+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `241.09x` (raw: `241.09`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-18T17:27:35+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=agenc` (as of `2026-12-18T17:27:34+00:00`)
- **[F23]** Matched CoinGecko news articles = `1` (raw: `1`) — `GET /news?coin_id=agenc` (as of `2026-12-18T17:27:34+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:27:35+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:27:35+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:27:35+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.003000` (raw: `0.003`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-18T17:27:36+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.99%` (raw: `0.99`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-18T17:27:36+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0148%` (raw: `-0.0148`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-18T17:27:36+00:00`)
- **[N01]** News (Coin Muhendisi): What Is AgenC? — https://coinmuhendisi.com/blog/agenc-nedir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
