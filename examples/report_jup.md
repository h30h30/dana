# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-20T03:45:35+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (38/38 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) carries a low risk score of 25/100 [RISK] and an execution guard status of ALLOW [RISK]. The token trades at a spot price of $0.198501 [F01] with a verified market cap of $658.90M [F03] and a fully diluted valuation (FDV) of $1.36B [F02]. On-chain parameters show that both mintAuthority and freezeAuthority are properly revoked [F25, F26], providing foundational protocol security. However, high holder concentration presents a structural vulnerability, with the top ten holders owning 64.74% [F09] of the supply.

## Market, Liquidity & Holder Analysis
Market activity reflects a twenty-four-hour DEX volume of $1.59M [F04], paired against a top-five pool combined liquidity of $2.32M [F10]. The twenty-four-hour volume-to-liquidity ratio rests at 0.68x [F15], indicating low wash trade or volume spike risk. Single-sided token reserves across pools sit at $3.12M [F05]. The primary liquidity pool on Meteora holds $1.38M [F11] in liquidity, has an age of 1006.0 days [F14], recorded a twenty-four-hour price change of -3.39% [F12], and displays a buy transaction share of 31.3% spanning 179 buys and 393 sells [F13]. Over a thirty-day window, JUP reached a high of $0.254181 [F18] and a low of $0.169370 [F19], creating a current drawdown of -21.91% [F20] from its peak. Daily volume lumpiness registers a peak-to-median ratio of 4.04x [F21]. The asset maintains a massive holder base of 824,268 [F08] total on-chain accounts, though concentration remains heavy with the top ten wallets controlling 64.74% [F16] of the supply. Executable Jupiter quotes for a one thousand dollar USDC buy align closely with spot markets at $0.199253 [F27], showing a negligible price impact of 0.0005% [F29] and a price gap of +0.38% [F28].

## Context & Recent Signals
Jupiter anchors a significant share of Solana's broader decentralized finance ecosystem. DefiLlama data from December 18 shows that Jupiter and Kamino collectively held $2.28 billion, representing 58% [I01] of Solana's $3.91 billion DeFi total value locked. In derivatives, Phoenix recently overtook Jupiter in Solana perpetual futures open interest, surging to $88.6 million compared to Jupiter's $42.5 million [I02]. To optimize execution, Jupiter rolled out an Adaptive Swap beta feature designed to split large Solana trades into smaller components without adding fees [I03, I04]. Furthermore, Jupiter Lend announced plans for a restricted-access market enabling eligible users to borrow against tokenized Bullish Shares without liquidating their holdings [I05].

## Risks and Unknowns
The primary evaluated risk involves holder concentration: the top ten untagged holders own 64.74% [F17] of the supply, exceeding the fifty percent warning threshold and adding 25 points [RISK] to the risk ledger. All other risk rules passed, including liquidity depth ($2,316,694 [RISK] versus the $250,000 threshold), primary pool age (24,144.6 hours [RISK]), volume-to-liquidity ratio (0.68x [RISK]), GeckoTerminal score (89.6 [RISK]), revoked mint and freeze authorities [RISK], and stable Jupiter price gaps (+0.38% [RISK]). 

Logged coverage gaps and unknowns: Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.198501** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.36B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$658.90M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.59M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.12M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,268** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.74%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.32M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.38M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-3.39%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **31.3% (179 buys / 393 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1006.0 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **0.68x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.74%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.74%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.254181** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-21.91%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **4.04x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.199253** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.38%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0005%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,316,694 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.74% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24144.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 0.68x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.38% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.38M | $402.44K | 2024-03-19 |
| JUP / SOL | orca | $408.79K | $553.87K | 2026-05-01 |
| JUP / USDC | zerofi | $56.88K | $332.39K | 2026-06-16 |
| JUP / USDC | meteora | $175.81K | $55.33K | 2024-05-27 |
| JUP / JitoSOL | meteora | $296.99K | $21.06K | 2024-03-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (38/38 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.198501` (raw: `0.1985005454`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-20T03:45:35+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.36B` (raw: `1362008577.94132`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-20T03:45:35+00:00`)
- **[F03]** Verified market cap (USD) = `$658.90M` (raw: `658896597.481387`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-20T03:45:35+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.59M` (raw: `1586060.42670419`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-20T03:45:35+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.12M` (raw: `3123099.677207965`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-20T03:45:35+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-20T03:45:35+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-20T03:45:35+00:00`)
- **[F08]** Total onchain holders = `824,268` (raw: `824268`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-20T03:45:35+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.74%` (raw: `64.742`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-20T03:45:35+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.32M` (raw: `2316693.76`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-20T03:45:36+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.38M` (raw: `1378228.32`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-20T03:45:36+00:00`)
- **[F12]** Primary pool 24h price change = `-3.39%` (raw: `-3.39`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-20T03:45:36+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `31.3% (179 buys / 393 sells)` (raw: `31.3`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-20T03:45:36+00:00`)
- **[F14]** Primary pool age = `1006.0 days` (raw: `24144.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-20T03:45:36+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `0.68x` (raw: `0.68`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-20T03:45:35+00:00`)
- **[F16]** Top 10 holders combined share = `64.74%` (raw: `64.74`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-20T03:45:36+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.74%` (raw: `64.74`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-20T03:45:36+00:00`)
- **[F18]** 30-day high price = `$0.254181` (raw: `0.2541809188929491`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-20T03:45:36+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-20T03:45:36+00:00`)
- **[F20]** Drawdown from 30-day high = `-21.91%` (raw: `-21.91`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-20T03:45:36+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `4.04x` (raw: `4.04`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-20T03:45:36+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-20T03:45:35+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-20T03:45:35+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:45:36+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:45:36+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:45:36+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.199253` (raw: `0.199253`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-20T03:45:36+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.38%` (raw: `0.38`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-20T03:45:36+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `0.0005%` (raw: `0.0005`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-20T03:45:36+00:00`)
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
