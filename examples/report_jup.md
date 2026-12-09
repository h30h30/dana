# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-09T16:18:21+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (10/10 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) is trading at a spot price of $0.204676 [F01], resulting in a verified market cap of $679.39M [F03] and a fully diluted valuation (FDV) of $1.40B [F02]. The asset receives an overall risk score of twenty-five out of one hundred [RISK] with a low risk level and an execution guard status of allow [RISK]. While token fundamentals and market liquidity remain robust, execution caution is warranted due to elevated supply concentration among top holders.

## Market, Liquidity & Holder Analysis
Market activity reflects twenty-four-hour DEX volume of $2.17M [F04], paired against a top-five pool combined liquidity of $2.52M [F10]. Single-sided token reserves across pools stand at $3.29M [F05]. The primary pool on Meteora holds $1.42M [F11] in liquidity, a primary pool age of nine hundred ninety-five point five days [F14], a twenty-four-hour price change of plus four point one-two percent [F12], and a buy transaction share of thirty-nine point zero percent spanning three hundred six buys versus four hundred seventy-eight sells [F13]. The twenty-four-hour volume-to-liquidity ratio is zero point eight-six times [F15], falling well below the fifteen times warning threshold [RISK]. Over a thirty-day window, the asset reached a high price of $0.274930 [F18] and a low of $0.169370 [F19], representing a drawdown of twenty-five point five-five percent from the thirty-day high [F20]. Daily volume lumpiness shows a peak-to-median ratio of two point nine-eight times [F21]. Total on-chain holders equal eight hundred twenty-four thousand seven hundred seventy-two [F08]. However, the top ten holders control sixty-four point seven zero percent [F09] of the supply, triggering the critical holder concentration rule [RISK].

## Context & Recent Signals
Recent protocol developments and intelligence highlights include five matched CoinGecko AI insights [F22] and five news articles [F23]. Key updates feature Jupiter Vaults integrating a Re7-curated USDC strategy backed by card receivables [I01], [N01]. Jupiter also captured seventy-four percent weekly volume share in the Solana DEX market, recording billions in weekly spot and perp trades [I02], [I04], [N03]. Furthermore, the Jupiter Mobile app introduced native SOL staking in its earn tab [I03], and the Jupiter Bridge launched to enable transfers between TON and Solana supporting gram and usdt [I05]. Broader ecosystem reports noted significant perp DEX liquidations across Solana, where Jupiter accounted for a large portion of weekly liquidation volumes during market volatility [N02], [N05]. Executable router quotes via Jupiter report a price of $0.204588 for a one thousand USDC buy [F27], showing a negligible price gap of minus zero point zero four percent compared to CoinGecko spot [F28] with a reported price impact of minus zero point zero zero zero nine percent [F29].

## Risks and Unknowns
On-chain security parameters show that both the mint authority [F25] and freeze authority [F26] are revoked, mitigating inflation and wallet freeze vectors. The GeckoTerminal score is strong at eighty-nine point six out of one hundred [F06] with verified metadata [F07]. Coverage gaps and unknown items logged in the ledger consist of the following: top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top ten wallets, meaning untagged share equals the total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.204676** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.40B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$679.39M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.17M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.29M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,772** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.70%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.52M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.42M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+4.12%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **39.0% (306 buys / 478 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **995.5 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **0.86x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.70%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.70%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-25.55%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **2.98x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.204588** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.04%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0009%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,522,035 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.70% | > 50.0% | +25 |
| young_top_pool | **PASS** | 23893.1h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 0.86x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.04% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.42M | $593.37K | 2024-03-19 |
| JUP / SOL | orca | $433.45K | $1.04M | 2026-05-01 |
| JUP / USDC | meteora | $182.53K | $122.16K | 2024-05-27 |
| JUP / JitoSOL | meteora | $311.86K | $30.78K | 2024-03-19 |
| JUP / SOL | meteora | $169.25K | $53.82K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (10/10 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.204676` (raw: `0.2046759218`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T16:18:21+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.40B` (raw: `1404380844.61258`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T16:18:21+00:00`)
- **[F03]** Verified market cap (USD) = `$679.39M` (raw: `679394951.749877`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T16:18:21+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.17M` (raw: `2168077.0284538`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T16:18:21+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.29M` (raw: `3294239.036497664`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T16:18:21+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-09T16:18:21+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-09T16:18:21+00:00`)
- **[F08]** Total onchain holders = `824,772` (raw: `824772`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-09T16:18:21+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.70%` (raw: `64.6991`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-09T16:18:21+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.52M` (raw: `2522034.78`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-09T16:18:21+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.42M` (raw: `1424937.94`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-09T16:18:21+00:00`)
- **[F12]** Primary pool 24h price change = `+4.12%` (raw: `4.12`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-09T16:18:21+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `39.0% (306 buys / 478 sells)` (raw: `39.0`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-09T16:18:21+00:00`)
- **[F14]** Primary pool age = `995.5 days` (raw: `23893.1`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-09T16:18:21+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `0.86x` (raw: `0.86`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-09T16:18:21+00:00`)
- **[F16]** Top 10 holders combined share = `64.70%` (raw: `64.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-09T16:18:21+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.70%` (raw: `64.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-09T16:18:21+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-09T16:18:22+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-09T16:18:22+00:00`)
- **[F20]** Drawdown from 30-day high = `-25.55%` (raw: `-25.55`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-09T16:18:22+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `2.98x` (raw: `2.98`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-09T16:18:22+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-09T16:18:21+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-09T16:18:21+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:18:22+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:18:22+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:18:22+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.204588` (raw: `0.204588`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-09T16:18:22+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.04%` (raw: `-0.04`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-09T16:18:22+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0009%` (raw: `-0.0009`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-09T16:18:22+00:00`)
- **[I01]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Leads Solana DEXs in Spot Volume with Billions in Weekly Trades (posted `2026-12-08T11:56:14.098232Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Mobile App Introduces Native SOL Staking (posted `2026-12-07T17:57:15.576693Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Achieves 74% Weekly Volume Share in Solana DEX Market (posted `2026-12-07T12:56:19.531745Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Bridge Launches for TON and Solana Transfers (posted `2026-12-07T11:56:07.752861Z`)
- **[N01]** News (Crypto Briefing): Jupiter Vaults adds Re7-curated USDC strategy backed by card receivables — https://cryptobriefing.com/jupiter-vaults-plume-nopal-usdc-strategy/
- **[N02]** News (SolanaFloor): Solana Perps Faced $306M in Weekly Liquidations as Lending Withdrawals Accelerate During Market Crash — https://solanafloor.com/news/solana-perps-faced-306-m-in-weekly-liquidations
- **[N03]** News (Crypto Briefing): Jupiter regains Solana aggregator dominance with 74% weekly volume share — https://cryptobriefing.com/jupiter-regains-solana-aggregator-market-share/
- **[N04]** News (PANews (EN)): DeFi and AI Tokens Rally Broadly, RAY Up Over 21% in 24 Hours — https://www.panewslab.com/en/articles/01a24b62-62f3-75a2-b017-3a82e3d46c53
- **[N05]** News (Crypto Briefing): Jupiter accounts for 81% of $117.8 million in Solana perp DEX liquidations — https://cryptobriefing.com/jupiter-81-percent-solana-perp-liquidations/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
