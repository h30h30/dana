# Dana Research Memo: Pino (PINO) on Solana

> **As of:** `2026-12-18T04:01:21+00:00` | **Mint:** `6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump` | **Arms Active:** `6/7` | **Risk:** `15/100 (LOW)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (19/19 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump)

## Bottom line
Pino (PINO) [meta] is trading at a spot price of $0.003072 [F01] with a fully diluted valuation (FDV) of $2.82M [F02]. The asset carries a low overall risk score of 15/100 [RISK] and a execution guard status of CAUTION [RISK]. Key caution items include an unverified CoinGecko market cap [RISK] and a Jupiter quote gap of +2.67% [RISK], which exceeds the 1.5% [RISK] threshold. On-chain authorities for both minting and freezing are revoked [F22, F23], and the token utilizes the SPL Token-2022 standard [F21] with metadata pointer and token metadata extensions.

## Market, Liquidity & Holder Analysis
The asset records a twenty-four-hour DEX volume of $2.48M [F03] and single-sided token reserves across pools totaling $121.66K [F04]. Combined top-five pool liquidity sits at $354.88K [F09], while the primary pumpswap pool holds $132.69K [F10] in liquidity and is seventy-nine point three days old [F13] (representing 1,904.0 hours [RISK]). Over the past twenty-four hours, the primary pool gained +20.33% [F11] with twenty thousand one hundred forty-six buys and eleven thousand six hundred eighty-seven sells, yielding a buy transaction share of sixty-three point three percent [F12]. The ratio of twenty-four-hour volume to top-five liquidity is six point nine-eight times [F14], staying below the fifteen times [RISK] warning threshold. Total on-chain holders stand at three thousand eight hundred eighty-one [F07], with the top ten wallets controlling twenty-four point three one percent [F15, F16] of the supply. Over a thirty-day window, the token reached a high of $0.004990 [F17] and a low of $0.000273 [F18], resulting in a drawdown of -38.43% [F19] and a peak-to-median daily volume lumpiness ratio of twenty-four point three nine times [F20].

## Context & Recent Signals
The GeckoTerminal score is 80.3/100 [F05], with metadata currently unverified [F06]. Executing a $1,000 USDC buy via Jupiter yields an effective price of $0.003155 [F24], representing a price gap of +2.67% [F25] and a reported price impact of -0.0156% [F26]. Coin Insights and News arms were skipped due to the absence of a linked CoinGecko coin ID.

## Risks and Unknowns
No coverage gaps were logged beyond the explicitly reported unknowns: CoinGecko verified market cap is null/unverified, and FDV is shown separately without substitution; the token includes bonding-curve launchpad metadata indicating graduation; the top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top ten wallets, meaning the untagged share matches the total top-ten share and may incorporate unlabeled custody wallets; the token has no linked CoinGecko coin ID, skipping coin insights and news arms; and Token-2022 extensions including metadataPointer and tokenMetadata were detected on-chain.

### Logged Unknowns & Coverage Boundaries (System Audit)
- CoinGecko verified market cap is null/unverified; FDV is shown separately and not substituted.
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- Token has no linked coingecko_coin_id; Coin Insights and News arms were skipped.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.003072** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.82M** | Direct API |
| `[F03]` | market | 24h DEX volume (USD) | **$2.48M** | Direct API |
| `[F04]` | market | Single-sided token reserve across pools | **$121.66K** | Direct API |
| `[F05]` | metadata | GeckoTerminal (GT) score | **80.3/100** | Direct API |
| `[F06]` | metadata | GT verified metadata | **No** | Direct API |
| `[F07]` | metadata | Total onchain holders | **3,881** | Direct API |
| `[F08]` | metadata | Top 10 holders share (all wallet types) | **24.31%** | Direct API |
| `[F09]` | liquidity | Top 5 pools combined liquidity | **$354.88K** | Calculated |
| `[F10]` | liquidity | Primary pool liquidity (pumpswap) | **$132.69K** | Direct API |
| `[F11]` | liquidity | Primary pool 24h price change | **+20.33%** | Direct API |
| `[F12]` | liquidity | Primary pool 24h buy transaction share | **63.3% (20,146 buys / 11,687 sells)** | Calculated |
| `[F13]` | liquidity | Primary pool age | **79.3 days** | Calculated |
| `[F14]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **6.98x** | Calculated |
| `[F15]` | holders | Top 10 holders combined share | **24.31%** | Calculated |
| `[F16]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **24.31%** | Calculated |
| `[F17]` | ohlcv | 30-day high price | **$0.004990** | Calculated |
| `[F18]` | ohlcv | 30-day low price | **$0.000273** | Calculated |
| `[F19]` | ohlcv | Drawdown from 30-day high | **-38.43%** | Calculated |
| `[F20]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **24.39x** | Calculated |
| `[F21]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F22]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F23]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F24]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.003155** | Calculated |
| `[F25]` | solana | Jupiter quote vs CoinGecko spot price gap | **+2.67%** | Calculated |
| `[F26]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0156%** | Direct API |

## 2. Rule-Based Risk Card — 15/100 (LOW) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $354,879 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 24.31% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 1904.0h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 6.98x | > 15.0x | +0 |
| low_gt_score | **PASS** | 80.3 | < 50.0 | +0 |
| unverified_market_cap | **TRIGGERED** | null | verified required | +5 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +2.67% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| PINO / SOL | pumpswap | $132.69K | $1.78M | 2026-09-29 |
| PINO / SOL | meteora | $160.61K | $247.15K | 2026-11-21 |
| PINO / SOL | meteora | $36.80K | $233.00K | 2026-12-17 |
| Dot / PINO | pump-fun | $22.64K | $6.27K | 2026-11-17 |
| PINA / PINO | pump-fun | $2.14K | $64.12K | 2026-12-17 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (19/19 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.003072` (raw: `0.003072337181`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump` (as of `2026-12-18T04:01:21+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.82M` (raw: `2823505.27312614`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump` (as of `2026-12-18T04:01:21+00:00`)
- **[F03]** 24h DEX volume (USD) = `$2.48M` (raw: `2477578.49577628`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump` (as of `2026-12-18T04:01:21+00:00`)
- **[F04]** Single-sided token reserve across pools = `$121.66K` (raw: `121662.9758287395`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump` (as of `2026-12-18T04:01:21+00:00`)
- **[F05]** GeckoTerminal (GT) score = `80.3/100` (raw: `80.3`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/info` (as of `2026-12-18T04:01:21+00:00`)
- **[F06]** GT verified metadata = `No` (raw: `False`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/info` (as of `2026-12-18T04:01:21+00:00`)
- **[F07]** Total onchain holders = `3,881` (raw: `3881`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/info` (as of `2026-12-18T04:01:21+00:00`)
- **[F08]** Top 10 holders share (all wallet types) = `24.31%` (raw: `24.3132`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/info` (as of `2026-12-18T04:01:21+00:00`)
- **[F09]** Top 5 pools combined liquidity = `$354.88K` (raw: `354878.69`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-18T04:01:21+00:00`)
- **[F10]** Primary pool liquidity (pumpswap) = `$132.69K` (raw: `132690.56`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/pools` (as of `2026-12-18T04:01:21+00:00`)
- **[F11]** Primary pool 24h price change = `+20.33%` (raw: `20.33`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/pools` (as of `2026-12-18T04:01:21+00:00`)
- **[F12]** Primary pool 24h buy transaction share = `63.3% (20,146 buys / 11,687 sells)` (raw: `63.3`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-18T04:01:21+00:00`)
- **[F13]** Primary pool age = `79.3 days` (raw: `1904.0`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-18T04:01:21+00:00`)
- **[F14]** 24h Volume / Top-5 Liquidity ratio = `6.98x` (raw: `6.98`) — `Calculated from F09 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-18T04:01:21+00:00`)
- **[F15]** Top 10 holders combined share = `24.31%` (raw: `24.31`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-18T04:01:21+00:00`)
- **[F16]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `24.31%` (raw: `24.31`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-18T04:01:21+00:00`)
- **[F17]** 30-day high price = `$0.004990` (raw: `0.004989847426740478`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-18T04:01:21+00:00`)
- **[F18]** 30-day low price = `$0.000273` (raw: `0.00027337698373912676`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-18T04:01:21+00:00`)
- **[F19]** Drawdown from 30-day high = `-38.43%` (raw: `-38.43`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-18T04:01:21+00:00`)
- **[F20]** Peak-to-median daily volume ratio (lumpiness) = `24.39x` (raw: `24.39`) — `GET /onchain/networks/solana/tokens/6d9fD5SxvN4DAG4SHQD8pebm8TM6XeSbYezPDjdapump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-18T04:01:21+00:00`)
- **[F21]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:01:22+00:00`)
- **[F22]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:01:22+00:00`)
- **[F23]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:01:22+00:00`)
- **[F24]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.003155` (raw: `0.003155`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-18T04:01:22+00:00`)
- **[F25]** Jupiter quote vs CoinGecko spot price gap = `+2.67%` (raw: `2.67`) — `Calculated from F24 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-18T04:01:22+00:00`)
- **[F26]** Jupiter reported price impact ($1,000 buy) = `-0.0156%` (raw: `-0.0156`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-18T04:01:22+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
