# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-25T04:46:16+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (14/14 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) is evaluated with a risk score of twenty-five out of one hundred [RISK], placing it in a low-risk category with an execution guard of allow [RISK]. The spot price is $0.198218 [F01] with a verified market cap of $674.30M [F03] and a fully diluted valuation of $1.36B [F02]. On-chain parameters show a secure posture with revoked mint authority [F25] and revoked freeze authority [F26]. However, holder concentration is heavy, with the top ten wallets holding sixty-four point twenty-one percent [F09] of the supply.

## Market, Liquidity & Holder Analysis
The asset records a twenty-four-hour decentralized exchange volume of $3.20M [F04], paired with a top-five pool combined liquidity of $2.37M [F10]. The primary liquidity pool resides on Meteora, holding $1.42M [F11] with an age of one thousand eleven point one days [F14] and a twenty-four-hour price change of plus three point seventeen percent [F12]. Primary pool activity reflects forty point six percent buy transactions spanning two hundred forty-four buys versus three hundred fifty-seven sells [F13]. The volume-to-liquidity ratio sits at one point thirty-five times [F15]. Total on-chain holders equal eight hundred twenty-three thousand seven12 [F08], while the top ten holders combined share accounts for sixty-four point twenty-one percent [F16] and the top ten untagged wallets share accounts for sixty-four point twenty-one percent [F17]. Over a thirty-day window, the price reached a high of $0.254181 [F18] and a low of $0.169370 [F19], presenting a drawdown of twenty-two point zero two percent [F20] alongside a peak-to-median daily volume lumpiness ratio of four point nine0 times [F21].

## Context & Recent Signals
The asset has recorded five matched CoinGecko AI insights [F22] and five matched CoinGecko news articles [F23]. Recent network signals show that AMA Hub integrated Jupiter for cross-chain swap fallback routing [I01], and the Jupiter DAO initiated a vote to extend Active Staking Rewards through 2027 by halving quarterly distributions to twenty-five million, lowering yields from eighteen percent to eight point eight percent [I02, N02, N03, N04, N05]. DefiLlama data from December eighteenth noted that Jupiter and Kamino collectively held $2.28 billion, or fifty-eight percent of Solana's $3.91 billion DeFi total value locked [I03]. In derivatives, Phoenix surpassed Jupiter in Solana perpetual futures open interest, reaching $88.6 million compared to Jupiter's $42.5 million as of December eleventh [I04]. Additionally, Jupiter launched an Adaptive Swap beta to split large Solana trades into smaller parts [I05]. Executable routing checks via jupiterz quote a price of $0.198827 [F27] for a one thousand dollar USDC buy, reflecting a minimal price gap of plus zero point thirty-one percent [F28] against the spot price with a price impact of minus zero point zero003 percent [F29].

## Risks and Unknowns
The risk model triggered one caution rule due to high holder concentration, noting that the top ten untagged holders own sixty-four point twenty-one percent [RISK] of the supply, exceeding the fifty percent threshold [RISK]. All other rules passed, including liquidity depth above the two hundred fifty thousand dollar threshold [RISK], primary pool age well above seventy hours [RISK], volume-to-liquidity ratio below fifteen times [RISK], a GeckoTerminal score of eighty-nine point six [F06, RISK], and revoked mint and freeze authorities [RISK]. The price gap versus CoinGecko stayed within acceptable bounds [RISK]. 

The following coverage gaps were logged in unknowns:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.198218** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.36B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$674.30M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.20M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.28M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **823,712** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.21%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.37M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.42M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+3.17%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **40.6% (244 buys / 357 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1011.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.35x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.21%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.21%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.254181** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-22.02%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **4.90x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.198827** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.31%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,366,392 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.21% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24265.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.35x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.31% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.42M | $800.32K | 2024-03-19 |
| JUP / SOL | orca | $410.53K | $1.13M | 2026-05-01 |
| JUP / USDC | zerofi | $55.93K | $588.21K | 2026-06-16 |
| JUP / USDC | meteora | $177.93K | $125.60K | 2024-05-27 |
| JUP / JitoSOL | meteora | $304.88K | $51.70K | 2024-03-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (14/14 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.198218` (raw: `0.1982183305`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-25T04:46:16+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.36B` (raw: `1360072154.94745`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-25T04:46:16+00:00`)
- **[F03]** Verified market cap (USD) = `$674.30M` (raw: `674302548.214712`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-25T04:46:16+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.20M` (raw: `3199176.49200153`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-25T04:46:16+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.28M` (raw: `3276595.9626831356`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-25T04:46:16+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-25T04:46:17+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-25T04:46:17+00:00`)
- **[F08]** Total onchain holders = `823,712` (raw: `823712`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-25T04:46:17+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.21%` (raw: `64.2093`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-25T04:46:17+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.37M` (raw: `2366392.25`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-25T04:46:17+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.42M` (raw: `1417118.49`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-25T04:46:17+00:00`)
- **[F12]** Primary pool 24h price change = `+3.17%` (raw: `3.17`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-25T04:46:17+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `40.6% (244 buys / 357 sells)` (raw: `40.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-25T04:46:17+00:00`)
- **[F14]** Primary pool age = `1011.1 days` (raw: `24265.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-25T04:46:17+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.35x` (raw: `1.35`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-25T04:46:16+00:00`)
- **[F16]** Top 10 holders combined share = `64.21%` (raw: `64.21`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-25T04:46:17+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.21%` (raw: `64.21`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-25T04:46:17+00:00`)
- **[F18]** 30-day high price = `$0.254181` (raw: `0.2541809188929491`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-25T04:46:17+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-25T04:46:17+00:00`)
- **[F20]** Drawdown from 30-day high = `-22.02%` (raw: `-22.02`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-25T04:46:17+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `4.90x` (raw: `4.9`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-25T04:46:17+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-25T04:46:16+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-25T04:46:16+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-25T04:46:17+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-25T04:46:17+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-25T04:46:17+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.198827` (raw: `0.198827`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-25T04:46:17+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.31%` (raw: `0.31`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-25T04:46:17+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-25T04:46:17+00:00`)
- **[I01]** CoinGecko AI Insight: AMA Hub Integrates Jupiter for Cross-Chain Swap Fallback Routing (posted `2026-12-24T03:56:25.062609Z`)
- **[I02]** CoinGecko AI Insight: Jupiter DAO Votes on Extending Staking Rewards with Reduced Yields (posted `2026-12-22T14:56:19.327506Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Holds Significant Share of Solana's DeFi Total Value Locked (posted `2026-12-19T06:55:57.645409Z`)
- **[I04]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[N01]** News (CoinGecko): How to Get Solana Wallet Balances, Trades, Transfers and PnL — https://www.coingecko.com/learn/get-solana-wallet-balances-trades-transfers-pnl
- **[N02]** News (Crypto.news): Jupiter DAO puts JUP staking rewards to a vote: half or nothing? — https://crypto.news/jupiter-dao-jup-staking-rewards-vote/
- **[N03]** News (PANews (EN)): Jupiter Launches ASR Vote to Halve Quarterly Rewards to 25 Million JUP — https://www.panewslab.com/en/articles/01a29e78-131c-74f5-93df-ad57bbbaac9f
- **[N04]** News (Lookonchain): Jupiter DAO votes on halving or eliminating staking rewards — https://lookonchain.com/feeds/87156
- **[N05]** News (TechFlow): Jupiter DAO Votes on Halving or Terminating Staking Rewards — https://www.techflowpost.com/en-US/newsletter/150863/jupiter-dao-votes-on-halving-or-ending-staking-rewards-35d1279bee

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
