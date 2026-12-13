# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-13T11:49:34+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (31/31 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) is trading at a spot price of $0.202914 [F01] with a verified market cap of $673.55M [F03] and a fully diluted valuation (FDV) of $1.39B [F02]. The asset holds a low risk score of 25 out of 100 [RISK] and an execution guard of ALLOW [RISK]. On-chain authority checks show that both the mint authority and freeze authority are successfully revoked [RISK]. However, heavy holder concentration poses the primary structural risk to the token.

## Market, Liquidity & Holder Analysis
The token exhibits a thirty-day high price of $0.274930 [F18] and a thirty-day low price of $0.169370 [F19], representing a drawdown of -26.19% [F20] from its peak. Twenty-four-hour DEX volume is registered at $3.19M [F04] against a top-five pools combined liquidity of $2.31M [F10] ($2,314,847 actual depth [RISK]), producing a healthy volume-to-liquidity ratio of 1.38x [F15]. Single-sided token reserves across pools stand at $2.92M [F05]. The primary Meteora liquidity pool has $1.37M [F11] in depth, an age of 999.4 days [F14] (23,984.6 hours [RISK]), a twenty-four-hour price change of +4.09% [F12], and a transaction share featuring 52.6% buys from 767 buys versus 692 sells [F13]. Peak-to-median daily volume lumpiness is measured at 3.08x [F21]. Total on-chain holders reach 824,427 [F08], but holder concentration is high: the top ten holders own 64.71% [F09] of the supply, triggering a concentration risk warning [RISK]. The GeckoTerminal score is strong at 89.6 out of 100 [F06] with verified metadata [F07]. Executable Jupiter quotes for a one thousand dollar USDC buy sit at $0.203071 [F27], showing a negligible price gap of +0.08% [F28] and -0.0004% [F29] price impact compared to CoinGecko spot.

## Context & Recent Signals
Ecosystem developments show mixed competitive dynamics alongside product rollouts. Phoenix overtook Jupiter in Solana perpetual futures open interest, surging to $88.6 million compared to Jupiter's $42.5 million [I01, N03]. On the product side, Jupiter launched an Adaptive Swap beta feature designed to split large trades automatically for better execution efficiency without extra fees [I02, I03, N04, N05]. Additionally, Jupiter Lend announced restricted-access lending against tokenized Bullish Shares [I04], and Jupiter Vaults integrated a Re7-curated USDC strategy backed by card receivables [I05]. Broader market context is tracked across five curated insights [F22] and five news items [F23, N01, N02].

## Risks and Unknowns
The evaluation flagged one rule trigger: the top ten untagged holders own 64.71% of the supply, exceeding the fifty percent threshold [RISK]. The on-chain mint authority and freeze authority are both revoked, posing no direct inflation or freezing threats [RISK]. One specific unknown/coverage gap was logged: the top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top ten wallets, meaning the untagged share equals the total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.202914** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.39B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$673.55M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.19M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$2.92M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,427** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.71%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.31M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.37M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+4.09%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **52.6% (767 buys / 692 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **999.4 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.38x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.71%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.71%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-26.19%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.08x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.203071** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.08%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0004%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,314,847 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.71% | > 50.0% | +25 |
| young_top_pool | **PASS** | 23984.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.38x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.08% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.37M | $1.27M | 2024-03-19 |
| JUP / SOL | orca | $411.11K | $792.00K | 2026-05-01 |
| JUP / JitoSOL | meteora | $296.18K | $87.71K | 2024-03-19 |
| JUP / USDC | zerofi | $57.66K | $404.58K | 2026-06-16 |
| JUP / USDC | meteora | $175.88K | $114.88K | 2024-05-27 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (31/31 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.202914` (raw: `0.2029136711`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-13T11:49:34+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.39B` (raw: `1392289176.54933`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-13T11:49:34+00:00`)
- **[F03]** Verified market cap (USD) = `$673.55M` (raw: `673545390.922714`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-13T11:49:34+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.19M` (raw: `3193803.86426376`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-13T11:49:34+00:00`)
- **[F05]** Single-sided token reserve across pools = `$2.92M` (raw: `2916237.8163530016`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-13T11:49:34+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-13T11:49:34+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-13T11:49:34+00:00`)
- **[F08]** Total onchain holders = `824,427` (raw: `824427`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-13T11:49:34+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.71%` (raw: `64.7132`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-13T11:49:34+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.31M` (raw: `2314846.53`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-13T11:49:34+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.37M` (raw: `1374026.26`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-13T11:49:34+00:00`)
- **[F12]** Primary pool 24h price change = `+4.09%` (raw: `4.09`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-13T11:49:34+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `52.6% (767 buys / 692 sells)` (raw: `52.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-13T11:49:34+00:00`)
- **[F14]** Primary pool age = `999.4 days` (raw: `23984.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-13T11:49:34+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.38x` (raw: `1.38`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-13T11:49:34+00:00`)
- **[F16]** Top 10 holders combined share = `64.71%` (raw: `64.71`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-13T11:49:34+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.71%` (raw: `64.71`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-13T11:49:34+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-13T11:49:34+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-13T11:49:34+00:00`)
- **[F20]** Drawdown from 30-day high = `-26.19%` (raw: `-26.19`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-13T11:49:34+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.08x` (raw: `3.08`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-13T11:49:34+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-13T11:49:34+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-13T11:49:34+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:49:35+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:49:35+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:49:35+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.203071` (raw: `0.203071`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-13T11:49:35+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.08%` (raw: `0.08`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-13T11:49:35+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0004%` (raw: `-0.0004`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-13T11:49:35+00:00`)
- **[I01]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[N01]** News (CryptoPotato): Pi Network’s PI Continues to Defy Market Sluggishness, BTC Taps $48K: Weekend Watch — https://cryptopotato.com/pi-networks-pi-continues-to-defy-market-sluggishness-btc-taps-48k-weekend-watch/
- **[N02]** News (BSC News): Quant (QNT) Up 6.5%, Ethereum Classic (ETC) Up 5.8% as Altcoins Rebound — https://bsc.news/news/quant-qnt-ethereum-classic-etc-gains?utm_source=coingecko&utm_medium=feed
- **[N03]** News (The Defiant): Phoenix Overtakes Jupiter in Solana Perps Open Interest — https://thedefiant.io/news/defi/phoenix-overtakes-jupiter-in-solana-perps-open-interest
- **[N04]** News (Lookonchain): Jupiter launches the Adaptive Swap beta, automatically splitting large swaps only when order splitting is more favorable. — https://lookonchain.com/feeds/85453
- **[N05]** News (Crypto Briefing): Jupiter launches Adaptive Swap in beta to split large Solana trades — https://cryptobriefing.com/jupiter-launches-adaptive-swap-beta/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
