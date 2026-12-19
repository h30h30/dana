# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-19T16:34:49+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (14/14 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter trades at a spot price of $0.203501 [F01], yielding a verified market cap of $675.50M [F03] and a fully diluted valuation of $1.40B [F02]. The asset earns an overall risk score of twenty-five out of one hundred [RISK] and carries a low risk level [RISK], backed by an execution guard status of allow [RISK]. On-chain authority checks show that both the mint authority and freeze authority are successfully revoked [RISK]. However, heavy holder concentration presents a structural vulnerability, as the top ten untagged wallets control sixty-four point seventy-four percent [RISK] of the supply.

## Market, Liquidity & Holder Analysis
Market activity is supported by twenty-four hour DEX volume of $2.31M [F04], paired against a top-five pool combined liquidity of $2.38M [F10]. The volume-to-liquidity ratio sits at zero point ninety-seven times [F15], reflecting healthy trading activity without extreme wash-trading anomalies. Single-sided token reserves across pools total $3.17M [F05]. The primary liquidity pool on Meteora has a liquidity depth of $1.40M [F11], an age of one thousand fifty-five point six days [F14], and a twenty-four hour price change of plus two point twenty-seven percent [F12] alongside a buy transaction share of forty-two point nine percent spanning four hundred thirty-seven buys and five hundred eighty-one sells [F13]. Over a thirty-day window, the token reached a high of $0.254181 [F18] and a low of $0.169370 [F19], presenting a drawdown of nineteen point ninety-four percent [F20] from its peak alongside a lumpiness ratio of three point seventy-five times [F21]. Total on-chain holders reach eight hundred twenty-four thousand one hundred forty-five [F08], but the top ten holders combined share stands at sixty-four point seventy-four percent [F16], mirroring the top ten untagged wallets share of sixty-four point seventy-four percent [F17].

## Context & Recent Signals
GeckoTerminal awards the token a score of eighty-nine point six out of one hundred [F06], supported by verified metadata [F07]. Executable pricing via Jupiter for a one thousand dollar USDC buy evaluates to $0.201388 [F27], showing a minor price gap of minus one point zero four percent [F28] and zero point zero percent price impact [F29]. Contextual feeds reflect five matched CoinGecko AI insights [F22] and five matched news articles [F23]. Noteworthy ecosystem developments include Jupiter and Kamino jointly holding $2.28 billion—representing fifty-eight percent of Solana's $3.91 billion DeFi total value locked [I01]. In derivatives, Phoenix surpassed Jupiter's perpetual futures open interest, reaching $88.6 million compared to Jupiter's $42.5 million [I02]. Additionally, Jupiter has rolled out an Adaptive Swap beta feature to split large trades for better execution efficiency [I03, I04] and announced plans for Jupiter Lend to allow borrowing against tokenized Bullish Shares [I05].

## Risks and Unknowns
The primary rule trigger flagged in the evaluation is holder concentration, where the top ten untagged holders own more than fifty percent of the supply, adding twenty-five risk points [RISK]. All other monitored safety rules pass, including liquidity depth, pool age, volume-to-liquidity ratios, GeckoTerminal score, revoked mint and freeze authorities, and tight pricing alignment between Jupiter quotes and CoinGecko spot [RISK]. 

Logged coverage gaps and unknowns:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.203501** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.40B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$675.50M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.31M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.17M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,145** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.74%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.38M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.40M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+2.27%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **42.9% (437 buys / 581 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1005.6 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **0.97x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.74%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.74%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.254181** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-19.94%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.75x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.201388** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-1.04%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0000%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,384,453 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.74% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24133.4h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 0.97x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -1.04% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.40M | $682.25K | 2024-03-19 |
| JUP / SOL | orca | $411.41K | $800.94K | 2026-05-01 |
| JUP / USDC | zerofi | $57.28K | $380.73K | 2026-06-16 |
| JUP / USDC | meteora | $212.99K | $89.78K | 2024-05-27 |
| JUP / JitoSOL | meteora | $303.53K | $26.82K | 2024-03-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (14/14 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.203501` (raw: `0.2035014884`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T16:34:49+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.40B` (raw: `1396322475.14318`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T16:34:49+00:00`)
- **[F03]** Verified market cap (USD) = `$675.50M` (raw: `675496573.776157`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T16:34:49+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.31M` (raw: `2313733.30101096`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T16:34:49+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.17M` (raw: `3170717.019408762`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T16:34:49+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-19T16:34:49+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-19T16:34:49+00:00`)
- **[F08]** Total onchain holders = `824,145` (raw: `824145`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-19T16:34:49+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.74%` (raw: `64.7354`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-19T16:34:49+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.38M` (raw: `2384452.69`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-19T16:34:50+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.40M` (raw: `1399245.12`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-19T16:34:50+00:00`)
- **[F12]** Primary pool 24h price change = `+2.27%` (raw: `2.27`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-19T16:34:50+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `42.9% (437 buys / 581 sells)` (raw: `42.9`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-19T16:34:50+00:00`)
- **[F14]** Primary pool age = `1005.6 days` (raw: `24133.4`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-19T16:34:50+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `0.97x` (raw: `0.97`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-19T16:34:49+00:00`)
- **[F16]** Top 10 holders combined share = `64.74%` (raw: `64.74`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-19T16:34:50+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.74%` (raw: `64.74`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-19T16:34:50+00:00`)
- **[F18]** 30-day high price = `$0.254181` (raw: `0.2541809188929491`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-19T16:34:50+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-19T16:34:50+00:00`)
- **[F20]** Drawdown from 30-day high = `-19.94%` (raw: `-19.94`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-19T16:34:50+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.75x` (raw: `3.75`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-19T16:34:50+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-19T16:34:49+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-19T16:34:49+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:34:51+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:34:51+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:34:51+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.201388` (raw: `0.201388`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-19T16:34:51+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-1.04%` (raw: `-1.04`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-19T16:34:51+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0000%` (raw: `-0.0`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-19T16:34:51+00:00`)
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
