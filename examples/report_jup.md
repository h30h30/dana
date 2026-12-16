# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-16T20:49:01+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (21/21 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) carries a low risk score of twenty-five out of one hundred [RISK] and an execution guard status of ALLOW [RISK]. Spot price trades at $0.180664 [F01], backed by a verified market cap of $599.69M [F03] and a fully diluted valuation of $1.24B [F02]. On-chain parameters show that both mint and freeze authorities have been revoked [F25, F26], providing proper structural safety against arbitrary supply inflation or wallet freezing. However, heavy holder concentration warrants caution as the top ten holders control more than half of the total supply [RISK].

## Market, Liquidity & Holder Analysis
Market activity is supported by twenty-four hour DEX volume of $2.46M [F04] and a volume-to-liquidity ratio of 1.23x [F15], indicating healthy turnover without immediate spikes of wash trading risk [RISK]. Combined liquidity across the top five pools stands at $2.00M [F10], with the primary Meteora pool holding $1.25M [F11] in liquidity and a mature age of 1002.7 days [F14]. The primary pool experienced a price change of -1.52% [F12] over twenty-four hours with a buy share of 43.0% across four hundred twenty-one buys and five hundred fifty-nine sells [F13]. Over a thirty-day window, JUP reached a high of $0.274930 [F18] and a low of $0.169370 [F19], reflecting a drawdown of -34.29% [F20] from its peak alongside a volume lumpiness ratio of 3.38x [F21]. Total on-chain holders equal eight hundred twenty-four thousand two hundred eighty-seven [F08], though the top ten wallets control 64.73% [F09, F16, F17] of the token supply, which triggers the critical holder concentration risk rule [RISK].

## Context & Recent Signals
GeckoTerminal assigns the token a verified score of 89.6 out of one hundred [F06, F07]. Executable pricing via Jupiter for a one thousand dollar USDC purchase yields $0.181744 [F27] with a minimal price impact of 0.0007% [F29] and a tight price gap of +0.60% [F28] relative to the CoinGecko spot price. Recent platform developments include Jupiter launching an Adaptive Swap beta to split large trades for improved execution [I02, I03], and Jupiter Lend announcing plans for a restricted-access market enabling borrowing against tokenized Bullish Shares [I04]. Additionally, Jupiter Vaults integrated an Re7-curated USDC strategy backed by card receivables [I05], while competitive pressures arose as Phoenix surpassed Jupiter in Solana perpetual futures open interest [I01]. External market news highlights broader sector trends, including stablecoin card spending hitting a record $1.48 billion in November [N02, N03], dYdX launching a vote to close twenty-seven token markets [N01], and updates regarding leverage and protocol shutdowns on general-purpose chains [N04, N05].

## Risks and Unknowns
The evaluation flagged one rule trigger regarding holder concentration, where the top ten untagged holders own 64.73% [RISK] of the supply. No coverage gaps were logged outside of the explicit unknown noted below.

Unknowns:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.180664** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.24B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$599.69M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.46M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$2.95M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,287** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.73%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.00M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.25M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-1.52%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **43.0% (421 buys / 559 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1002.7 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.23x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.73%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.73%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-34.29%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.38x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.181744** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.60%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0007%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,003,535 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.73% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24065.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.23x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.60% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.25M | $664.54K | 2024-03-19 |
| JUP / SOL | orca | $386.59K | $996.20K | 2026-05-01 |
| JUP / USDC | zerofi | $54.50K | $379.87K | 2026-06-16 |
| JUP / USDC | meteora | $161.15K | $109.83K | 2024-05-27 |
| JUP / SOL | meteora | $148.91K | $59.17K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (21/21 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.180664` (raw: `0.1806640626`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T20:49:01+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.24B` (raw: `1239623813.14047`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T20:49:01+00:00`)
- **[F03]** Verified market cap (USD) = `$599.69M` (raw: `599690725.742215`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T20:49:01+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.46M` (raw: `2461183.47625663`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T20:49:01+00:00`)
- **[F05]** Single-sided token reserve across pools = `$2.95M` (raw: `2947733.4282375774`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T20:49:01+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-16T20:49:01+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-16T20:49:01+00:00`)
- **[F08]** Total onchain holders = `824,287` (raw: `824287`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-16T20:49:01+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.73%` (raw: `64.7269`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-16T20:49:01+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.00M` (raw: `2003535.14`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-16T20:49:02+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.25M` (raw: `1252380.26`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-16T20:49:02+00:00`)
- **[F12]** Primary pool 24h price change = `-1.52%` (raw: `-1.52`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-16T20:49:02+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `43.0% (421 buys / 559 sells)` (raw: `43.0`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-16T20:49:02+00:00`)
- **[F14]** Primary pool age = `1002.7 days` (raw: `24065.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-16T20:49:02+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.23x` (raw: `1.23`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-16T20:49:01+00:00`)
- **[F16]** Top 10 holders combined share = `64.73%` (raw: `64.73`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-16T20:49:02+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.73%` (raw: `64.73`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-16T20:49:02+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-16T20:49:02+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-16T20:49:02+00:00`)
- **[F20]** Drawdown from 30-day high = `-34.29%` (raw: `-34.29`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-16T20:49:02+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.38x` (raw: `3.38`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-16T20:49:02+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-16T20:49:01+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-16T20:49:01+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:49:03+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:49:03+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:49:03+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.181744` (raw: `0.181744`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-16T20:49:03+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.60%` (raw: `0.6`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-16T20:49:03+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `0.0007%` (raw: `0.0007`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-16T20:49:03+00:00`)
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
