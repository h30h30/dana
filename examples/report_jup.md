# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-17T04:45:35+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (26/26 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) is trading at a spot price of $0.186073 [F01] with a verified market cap of $617.65M [F03] and a fully diluted valuation of $1.28B [F02]. The asset registers an overall risk score of twenty-five out of one hundred [RISK] and a low-risk classification [RISK], alongside an execution guard status of allow [RISK]. While token fundamentals and liquidity depth are sound, high holder concentration represents the primary vector for caution [RISK].

## Market, Liquidity & Holder Analysis
The token demonstrates active secondary market participation with a twenty-four-hour DEX volume of $2.82M [F04] and a single-sided token reserve across pools valued at $2.99M [F05]. Combined liquidity across the top five pools stands at $2.06M [F10], supported by a primary Meteora pool holding $1.29M [F11] in liquidity that has operated for 24,073.6 hours [RISK] (equivalent to 1,003.1 days [F14]). The twenty-four-hour volume-to-liquidity ratio is 1.37x [F15], indicating low wash-trading or artificial volume spike risk [RISK]. Price action over the primary pool shows a 1.59% [F12] twenty-four-hour change with four hundred eighty-five buys and six hundred ninety-seven sells, yielding a buy transaction share of 41.0% [F13]. Over a thirty-day window, the asset reached a high of $0.274930 [F18] and a low of $0.169370 [F19], creating a current drawdown of -32.32% [F20] from its peak. Daily volume lumpiness reflects a peak-to-median ratio of 3.53x [F21]. On-chain distribution spans 824,281 total holders [F08], but ownership is heavily concentrated: the top ten holders control 64.73% of the supply [F16], triggering the holder concentration critical rule [RISK]. GeckoTerminal awards the token a score of 89.6 out of one hundred [F06], supported by verified metadata [F07]. Executable pricing via Jupiter for a one thousand dollar USDC buy is recorded at $0.186892 [F27], showing a tight price gap of +0.44% [F28] against the CoinGecko spot price with a negligible price impact of -0.0007% [F29].

## Context & Recent Signals
Recent ecosystem developments highlight active platform expansion alongside competitive pressures. Phoenix recently surpassed Jupiter in Solana perpetual futures open interest, reaching $88.6 million compared to Jupiter's $42.5 million [I01]. To optimize trading infrastructure, Jupiter launched an Adaptive Swap beta feature designed to split large Solana trades into smaller execution fragments without extra fees [I02, I03]. In lending and vaults, Jupiter Lend announced a restricted-access market to allow eligible users to borrow against tokenized Bullish Shares [I04], while Jupiter Vaults integrated an Re7-curated USDC strategy backed by card receivables [I05]. Macro and broader news signals also note that stablecoin card spending achieved a record $1.48 billion in November, surging 157% [N02, N03], alongside governance actions across other decentralized protocols [N01, N04, N05].

## Risks and Unknowns
The evaluation logs zero block reasons [RISK] and zero caution reasons [RISK]. On-chain authority checks confirm that both the mint authority [F25] and freeze authority [F26] have been successfully revoked [RISK]. 

The following coverage gaps and unknowns were logged:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.186073** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.28B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$617.65M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.82M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$2.99M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,281** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.73%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.06M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.29M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+1.59%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **41.0% (485 buys / 697 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1003.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.37x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.73%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.73%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-32.32%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.53x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.186892** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.44%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0007%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,059,585 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.73% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24073.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.37x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.44% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.29M | $809.89K | 2024-03-19 |
| JUP / SOL | orca | $398.81K | $1.10M | 2026-05-01 |
| JUP / USDC | zerofi | $55.20K | $444.15K | 2026-06-16 |
| JUP / USDC | meteora | $164.47K | $116.74K | 2024-05-27 |
| JUP / SOL | meteora | $153.26K | $69.29K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (26/26 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.186073` (raw: `0.1860731952`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T04:45:35+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.28B` (raw: `1276738496.89865`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T04:45:35+00:00`)
- **[F03]** Verified market cap (USD) = `$617.65M` (raw: `617645633.838547`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T04:45:35+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.82M` (raw: `2818946.13215674`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T04:45:35+00:00`)
- **[F05]** Single-sided token reserve across pools = `$2.99M` (raw: `2993193.639876696`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T04:45:35+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-17T04:45:36+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-17T04:45:36+00:00`)
- **[F08]** Total onchain holders = `824,281` (raw: `824281`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-17T04:45:36+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.73%` (raw: `64.7291`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-17T04:45:36+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.06M` (raw: `2059584.57`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-17T04:45:36+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.29M` (raw: `1287847.2`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-17T04:45:36+00:00`)
- **[F12]** Primary pool 24h price change = `+1.59%` (raw: `1.59`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-17T04:45:36+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `41.0% (485 buys / 697 sells)` (raw: `41.0`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-17T04:45:36+00:00`)
- **[F14]** Primary pool age = `1003.1 days` (raw: `24073.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-17T04:45:36+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.37x` (raw: `1.37`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-17T04:45:35+00:00`)
- **[F16]** Top 10 holders combined share = `64.73%` (raw: `64.73`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-17T04:45:36+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.73%` (raw: `64.73`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-17T04:45:36+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-17T04:45:36+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-17T04:45:36+00:00`)
- **[F20]** Drawdown from 30-day high = `-32.32%` (raw: `-32.32`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-17T04:45:36+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.53x` (raw: `3.53`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-17T04:45:36+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-17T04:45:35+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-17T04:45:35+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:45:37+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:45:37+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:45:37+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.186892` (raw: `0.186892`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-17T04:45:37+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.44%` (raw: `0.44`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-17T04:45:37+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0007%` (raw: `-0.0007`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-17T04:45:37+00:00`)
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
