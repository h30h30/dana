# Dana Research Memo: AgenC (AgenC) on Solana

> **As of:** `2026-12-24T18:22:17+00:00` | **Mint:** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (20/20 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)

## Bottom line
AgenC trades at a spot price of $0.002543 [F01] with a fully diluted valuation of $2.54M [F02] and a verified market cap of $2.54M [F03]. The asset carries a low risk score of 25/100 [RISK] and an execution guard status of ALLOW [RISK], backed by a robust top-five pool liquidity of $441.11K [F10] and revoked mint and freeze authorities [F25, F26]. However, heavy holder concentration warrants caution [RISK].

## Market, Liquidity & Holder Analysis
The token's primary pumpswap pool holds $210.88K [F11] in liquidity and has survived for 237.8 days [F14]. Over the past twenty-four hours, the pool generated $579.05K [F04] in DEX volume, resulting in a volume-to-liquidity ratio of 1.31x [F15]. Buying pressure dominated trading with six thousand seven hundred twenty-two buys against two thousand twenty-five sells, reflecting a buy transaction share of 76.8% [F13] alongside a price gain of 5.93% [F12]. On the holder front, the token has ten thousand six hundred ninety-two total onchain holders [F08]. The top ten holders control 59.60% [F09] of the supply, matching the untagged wallet share of 59.60% [F17]. Peak-to-median daily volume exhibits lumpy behavior at 68.20x [F21], and the spot price is down -72.71% [F20] from its thirty-day high of $0.009321 [F18]. 

## Context & Recent Signals
AgenC operates on the SPL Token-2022 [F24] standard with verified metadata [F07] and a GeckoTerminal score of 82.6/100 [F06]. Execution viability is healthy; a one thousand dollar USDC buy on Jupiter quotes an executable price of $0.002558 [F27] with a minimal price gap of +0.57% [F28] and negligible price impact of -0.0095% [F29]. Contextually, zero AI insights were matched [F22], but one news article titled "What Is AgenC?" was published by Coin Muhendisi [N01].

## Risks and Unknowns
Risk evaluation triggered one warning rule regarding holder concentration, noting that the top ten untagged holders own more than fifty percent of the supply [RISK]. No coverage gaps were logged beyond the explicit unknowns: token includes bonding-curve launchpad metadata where graduated is false, the top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top ten wallets so the untagged share may include unlabeled protocol or exchange custody wallets, no CoinGecko AI insights were found for the coin ID, and Token-2022 extensions metadataPointer and tokenMetadata were detected on-chain.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'agenc'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.002543** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.54M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.54M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$579.05K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$227.04K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **82.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **10,692** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **59.60%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$441.11K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$210.88K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+5.93%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **76.8% (6,722 buys / 2,025 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **237.8 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.31x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **59.60%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.60%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.009321** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000543** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-72.71%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **68.20x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **1** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.002558** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.57%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0095%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $441,105 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 59.60% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5706.3h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.31x | > 15.0x | +0 |
| low_gt_score | **PASS** | 82.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.57% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| AgenC / SOL | pumpswap | $210.88K | $318.23K | 2026-05-01 |
| BROK / AgenC | pumpswap | $60.88K | $80.59K | 2026-12-13 |
| AgenC / SOL | meteora | $79.64K | $43.77K | 2026-02-25 |
| SI-01 / AgenC | pumpswap | $54.34K | $31.80K | 2026-12-07 |
| WAVE / AgenC | pumpswap | $35.36K | $21.04K | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (20/20 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002543` (raw: `0.002543316676`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-24T18:22:17+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.54M` (raw: `2540950.38663512`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-24T18:22:17+00:00`)
- **[F03]** Verified market cap (USD) = `$2.54M` (raw: `2540950.38663512`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-24T18:22:17+00:00`)
- **[F04]** 24h DEX volume (USD) = `$579.05K` (raw: `579050.657985694`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-24T18:22:17+00:00`)
- **[F05]** Single-sided token reserve across pools = `$227.04K` (raw: `227037.77192401444`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-24T18:22:17+00:00`)
- **[F06]** GeckoTerminal (GT) score = `82.6/100` (raw: `82.6`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-24T18:22:18+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-24T18:22:18+00:00`)
- **[F08]** Total onchain holders = `10,692` (raw: `10692`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-24T18:22:18+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `59.60%` (raw: `59.5956`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-24T18:22:18+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$441.11K` (raw: `441105.02`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-24T18:22:18+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$210.88K` (raw: `210883.6`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-24T18:22:18+00:00`)
- **[F12]** Primary pool 24h price change = `+5.93%` (raw: `5.93`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-24T18:22:18+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `76.8% (6,722 buys / 2,025 sells)` (raw: `76.8`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-24T18:22:18+00:00`)
- **[F14]** Primary pool age = `237.8 days` (raw: `5706.3`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-24T18:22:18+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.31x` (raw: `1.31`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-24T18:22:17+00:00`)
- **[F16]** Top 10 holders combined share = `59.60%` (raw: `59.6`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-24T18:22:18+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.60%` (raw: `59.6`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-24T18:22:18+00:00`)
- **[F18]** 30-day high price = `$0.009321` (raw: `0.009320866095450126`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-24T18:22:18+00:00`)
- **[F19]** 30-day low price = `$0.000543` (raw: `0.0005426564550434379`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-24T18:22:18+00:00`)
- **[F20]** Drawdown from 30-day high = `-72.71%` (raw: `-72.71`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-24T18:22:18+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `68.20x` (raw: `68.2`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-24T18:22:18+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=agenc` (as of `2026-12-24T18:22:17+00:00`)
- **[F23]** Matched CoinGecko news articles = `1` (raw: `1`) — `GET /news?coin_id=agenc` (as of `2026-12-24T18:22:17+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T18:22:19+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T18:22:19+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T18:22:19+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.002558` (raw: `0.002558`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-24T18:22:19+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.57%` (raw: `0.57`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-24T18:22:19+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0095%` (raw: `-0.0095`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-24T18:22:19+00:00`)
- **[N01]** News (Coin Muhendisi): What Is AgenC? — https://coinmuhendisi.com/blog/agenc-nedir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
