# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-21T04:04:49+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (38/38 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) trades at a spot price of $0.193782 [F01] with a verified market cap of $643.24M [F03] and a fully diluted valuation (FDV) of $1.33B [F02]. The asset receives an overall risk score of twenty-five out of one hundred [RISK] and a LOW [RISK] risk level, backed by an execution guard status of ALLOW [RISK]. On-chain authority checks show that both mint and freeze authorities have been revoked [F25, F26]. However, holder concentration presents a notable vulnerability, as the top ten holders control more than half of the total supply [RISK]. No coverage gaps were logged beyond the explicitly noted unknown regarding wallet labels.

## Market, Liquidity & Holder Analysis
The token exhibits a thirty-day high price of $0.254181 [F18] and a thirty-day low price of $0.169370 [F19], translating to a drawdown of -23.76% [F20] from its peak. Daily volume metrics show lumpiness with a peak-to-median daily volume ratio of 4.24x [F21]. Total DEX volume over twenty-four hours rests at $2.40M [F04], paired with a top-five pools combined liquidity of $2.28M [F10]. The primary liquidity pool on Meteora accounts for $1.35M [F11] in liquidity, has a primary pool age of 1,007.0 days [F14], and recorded a twenty-four-hour price change of -2.80% [F12] alongside a buy transaction share of twenty percent based on 249 buys versus 995 sells [F13]. The twenty-four-hour volume-to-liquidity ratio is 1.05x [F15]. Single-sided token reserves across pools stand at $3.18M [F05]. On-chain metrics track a total of 824,262 [F08] holders, while the top ten holders combined share sits at 64.75% [F16]. The top ten untagged wallets share mirrors this at 64.75% [F17], reflecting zero labeled CEX, LP, or vault wallets in that cohort. Executable pricing via Jupiter for a one thousand dollar USDC buy is quoted at $0.193442 [F27], showing a minor price gap of -0.18% [F28] against the CoinGecko spot price and a reported price impact of -0.0005% [F29].

## Context & Recent Signals
GeckoTerminal awards the asset a score of 89.6 out of 100 [F06] with verified metadata [F07]. Ecosystem data indicates that Jupiter and Kamino collectively held $2.28 billion, representing 58% of Solana's $3.91 billion DeFi Total Value Locked as of December 18 [I01]. In derivatives, Phoenix surpassed Jupiter's perpetual open interest with $88.6 million compared to Jupiter's $42.5 million [I02]. Product updates include the beta launch of Adaptive Swap to split large Solana trades for better execution efficiency [I03, I04], as well as plans for Jupiter Lend to offer restricted-access borrowing against tokenized Bullish Shares [I05]. Broader crypto news highlights related developments, including reports on Solana TVL concentration [N01], enterprise site activity [N02], market closures [N03], and record stablecoin card spending [N04, N05]. Five AI insights [F22] and five news articles [F23] were matched for context.

## Risks and Unknowns
The evaluation logged one critical rule trigger: the top ten untagged holders own 64.75% [RISK] of the supply, exceeding the fifty percent warning threshold [RISK]. All other rules passed, including liquidity depth ($2,277,896 [RISK] actual versus a $250,000 threshold), primary pool age (24,168.9 hours [RISK] versus a maximum seventy-two-hour youth threshold), volume-to-liquidity ratio (1.05x [RISK] versus a 15.0x ceiling), GeckoTerminal score (89.6 [RISK] versus a fifty-point floor), revoked mint and freeze authorities [RISK], and a tight Jupiter price gap of -0.18% [RISK]. Outstanding unknowns: Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.193782** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.33B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$643.24M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.40M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.18M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,262** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.75%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.28M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.35M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-2.80%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **20.0% (249 buys / 995 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1007.0 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.05x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.75%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.75%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.254181** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-23.76%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **4.24x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.193442** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.18%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0005%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,277,896 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.75% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24168.9h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.05x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.18% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.35M | $653.42K | 2024-03-19 |
| JUP / SOL | orca | $398.44K | $616.63K | 2026-05-01 |
| JUP / USDC | zerofi | $56.10K | $808.57K | 2026-06-16 |
| JUP / USDC | meteora | $175.46K | $78.62K | 2024-05-27 |
| JUP / JitoSOL | meteora | $294.26K | $18.31K | 2024-03-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (38/38 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.193782` (raw: `0.1937823052`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-21T04:04:49+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.33B` (raw: `1329634441.24595`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-21T04:04:49+00:00`)
- **[F03]** Verified market cap (USD) = `$643.24M` (raw: `643235016.130675`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-21T04:04:49+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.40M` (raw: `2399492.94666914`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-21T04:04:49+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.18M` (raw: `3180756.792098319`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-21T04:04:49+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-21T04:04:50+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-21T04:04:50+00:00`)
- **[F08]** Total onchain holders = `824,262` (raw: `824262`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-21T04:04:50+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.75%` (raw: `64.7456`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-21T04:04:50+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.28M` (raw: `2277896.05`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-21T04:04:50+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.35M` (raw: `1353639.61`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-21T04:04:50+00:00`)
- **[F12]** Primary pool 24h price change = `-2.80%` (raw: `-2.8`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-21T04:04:50+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `20.0% (249 buys / 995 sells)` (raw: `20.0`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-21T04:04:50+00:00`)
- **[F14]** Primary pool age = `1007.0 days` (raw: `24168.9`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-21T04:04:50+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.05x` (raw: `1.05`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-21T04:04:49+00:00`)
- **[F16]** Top 10 holders combined share = `64.75%` (raw: `64.75`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-21T04:04:50+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.75%` (raw: `64.75`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-21T04:04:50+00:00`)
- **[F18]** 30-day high price = `$0.254181` (raw: `0.2541809188929491`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-21T04:04:50+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-21T04:04:50+00:00`)
- **[F20]** Drawdown from 30-day high = `-23.76%` (raw: `-23.76`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-21T04:04:50+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `4.24x` (raw: `4.24`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-21T04:04:50+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-21T04:04:49+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-21T04:04:49+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:04:51+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:04:51+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:04:51+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.193442` (raw: `0.193442`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-21T04:04:51+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.18%` (raw: `-0.18`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-21T04:04:51+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0005%` (raw: `-0.0005`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-21T04:04:51+00:00`)
- **[I01]** CoinGecko AI Insight: Jupiter Holds Significant Share of Solana's DeFi Total Value Locked (posted `2026-12-19T06:55:57.645409Z`)
- **[I02]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[N01]** News (BSC News): 58% of Solana (SOL) TVL Sits in Just Two Apps: Jupiter and Kamino — https://bsc.news/news/solana-tvl-jupiter-kamino-58-percent?utm_source=coingecko&utm_medium=feed
- **[N02]** News (Crypto Briefing): UBS reports positive signs at Oracle’s Project Jupiter AI site in New Mexico — https://cryptobriefing.com/ubs-oracle-project-jupiter-site-visit/
- **[N03]** News (TechFlow): dYdX launches on-chain vote to close 27 token markets — https://www.techflowpost.com/en-US/newsletter/150014/dydx-on-chain-vote-to-close-27-token-markets
- **[N04]** News (Lookonchain): Stablecoin card spending hit a record $1.48 billion in November, up 157% from January. — https://lookonchain.com/feeds/86100
- **[N05]** News (Blockonomi): Stablecoin Card Spending Hits Record $1.48B, Surges 157% — https://blockonomi.com/stablecoin-card-spending-hits-record-1-48b-surges-157/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
