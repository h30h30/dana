# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-18T04:00:23+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (23/23 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) carries a low risk score of twenty-five out of one hundred [RISK] and an execution guard status of ALLOW [RISK]. The token trades at a spot price of $0.194598 [F01] with a verified market cap of $645.94M [F03] and a fully diluted valuation of $1.34B [F02]. On-chain security parameters are sound, with both mint authority [F25] and freeze authority [F26] successfully revoked. However, heavy holder concentration warrants caution [RISK].

## Market, Liquidity & Holder Analysis
Market activity reflects a twenty-four-hour DEX volume of $2.98M [F04], yielding a volume-to-top-five-liquidity ratio of 1.43x [F15]. Combined liquidity across the top five pools stands at $2.08M [F10], with the primary Meteora pool holding $1.31M [F11] in liquidity and an age of 1,004.0 days [F14]. The primary pool exhibited a twenty-four-hour price change of +4.18% [F12] and a buy transaction share of 57.7% [F13] across five hundred ninety-eight buys and four hundred thirty-nine sells [F13]. Over a thirty-day window, JUP reached a high of $0.274930 [F18] and a low of $0.169370 [F19], creating a drawdown of -29.22% [F20] and a lumpiness (peak-to-median daily volume ratio) of 3.55x [F21]. On-chain distribution spans eight hundred twenty-four thousand one hundred seventy-two holders [F08], though the top ten wallets control 64.73% of the supply [F09]. Executable pricing via Jupiter for a one thousand USDC buy is $0.193978 [F27], representing a minor price gap of -0.32% [F28] relative to the spot price and a negligible price impact of -0.0011% [F29].

## Context & Recent Signals
Recent protocol and ecosystem developments feature five matched AI insights [F22] and five news articles [F23]. Noteworthy protocol updates include the launch of Adaptive Swap beta to split large Solana trades efficiently [I02, I03] and the introduction of Jupiter Lend's restricted-access market for tokenized Bullish Shares [I04]. Additionally, Jupiter Vaults integrated an Re7-curated USDC strategy backed by card receivables [I05]. On the competitive front, Phoenix recently surpassed Jupiter in Solana perpetual futures open interest, reaching $88.6 million compared to Jupiter's $42.5 million [I01]. Broader market headlines cover stablecoin card spending reaching a record $1.48 billion in November [N02, N03], dYdX opening a vote to close twenty-seven token markets [N01], and general-purpose chain perpetual platforms experiencing structural shifts [N05].

## Risks and Unknowns
The risk evaluation flagged holder concentration as the primary trigger [RISK], because the top ten untagged holders own 64.73% of the supply, exceeding the fifty percent threshold [RISK]. No other warning rules were breached: liquidity depth satisfies requirements [RISK], the primary pool age significantly exceeds the seventy-two-hour warning limit [RISK], volume-to-liquidity ratios show no extreme spike or wash trading anomalies [RISK], the GeckoTerminal score sits at a healthy 89.6 out of one hundred [F06, RISK], and authority controls are fully revoked [RISK]. 

The following coverage gaps and unknowns were logged by the research arm:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.194598** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.34B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$645.94M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.98M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$2.90M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,172** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.73%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.08M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.31M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+4.18%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **57.7% (598 buys / 439 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1004.0 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.43x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.73%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.73%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-29.22%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.55x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.193978** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.32%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0011%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,081,765 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.73% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24096.8h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.43x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.32% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.31M | $879.22K | 2024-03-19 |
| JUP / SOL | orca | $392.00K | $1.14M | 2026-05-01 |
| JUP / USDC | zerofi | $56.22K | $346.74K | 2026-06-16 |
| JUP / USDC | meteora | $170.69K | $86.76K | 2024-05-27 |
| JUP / SOL | meteora | $153.21K | $83.20K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (23/23 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.194598` (raw: `0.1945979693`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T04:00:23+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.34B` (raw: `1335231109.66109`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T04:00:23+00:00`)
- **[F03]** Verified market cap (USD) = `$645.94M` (raw: `645942506.676186`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T04:00:23+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.98M` (raw: `2981004.83001314`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T04:00:23+00:00`)
- **[F05]** Single-sided token reserve across pools = `$2.90M` (raw: `2899359.1973817963`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T04:00:23+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-18T04:00:24+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-18T04:00:24+00:00`)
- **[F08]** Total onchain holders = `824,172` (raw: `824172`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-18T04:00:24+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.73%` (raw: `64.7348`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-18T04:00:24+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.08M` (raw: `2081764.73`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-18T04:00:24+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.31M` (raw: `1309644.48`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-18T04:00:24+00:00`)
- **[F12]** Primary pool 24h price change = `+4.18%` (raw: `4.18`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-18T04:00:24+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `57.7% (598 buys / 439 sells)` (raw: `57.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-18T04:00:24+00:00`)
- **[F14]** Primary pool age = `1004.0 days` (raw: `24096.8`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-18T04:00:24+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.43x` (raw: `1.43`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-18T04:00:23+00:00`)
- **[F16]** Top 10 holders combined share = `64.73%` (raw: `64.73`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-18T04:00:24+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.73%` (raw: `64.73`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-18T04:00:24+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-18T04:00:24+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-18T04:00:24+00:00`)
- **[F20]** Drawdown from 30-day high = `-29.22%` (raw: `-29.22`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-18T04:00:24+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.55x` (raw: `3.55`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-18T04:00:24+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-18T04:00:23+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-18T04:00:23+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:00:25+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:00:25+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:00:25+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.193978` (raw: `0.193978`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-18T04:00:25+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.32%` (raw: `-0.32`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-18T04:00:25+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0011%` (raw: `-0.0011`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-18T04:00:25+00:00`)
- **[I01]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[N01]** News (TechFlow): dYdX launches on-chain vote to close 27 token markets — https://www.techflowpost.com/en-US/newsletter/150014/dydx-on-chain-vote-to-close-27-token-markets
- **[N02]** News (Lookonchain): Stablecoin card spending hit a record $1.48 billion in November, up 157% from January. — https://lookonchain.com/feeds/86100
- **[N03]** News (Blockonomi): Stablecoin Card Spending Hits Record $1.48B, Surges 157% — https://blockonomi.com/stablecoin-card-spending-hits-record-1-48b-surges-157/
- **[N04]** News (TechFlow): Behind Oracle's Glowing Financial Report: 200 Billion in Highly Leveraged AI Data Centers, Equity Has Shrunk by 40% — https://www.techflowpost.com/en-US/article/36212/oracle-earnings-ai-datacenter-leverage-equity
- **[N05]** News (TechFlow): Velocity Shut Down: No Matter How Fast Solana Runs, It Can't Save Perpetual Contracts on General-Purpose Chains — https://www.techflowpost.com/en-US/article/36210/velocity-shutdown-solana-perps-general-purpose-chains

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
