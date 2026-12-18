# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-18T17:27:22+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (28/28 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) trades at a spot price of $0.197439 [F01] with a verified market cap of $655.37M [F03] and a fully diluted valuation of $1.35B [F02]. The overall risk score is 25/100 [RISK] (LOW level [RISK], execution guard ALLOW [RISK]), underpinned by healthy liquidity depth [RISK] and revoked token authorities [RISK]. However, heavy holder concentration presents the primary structural vulnerability [RISK].

## Market, Liquidity & Holder Analysis
Top-5 pools command $2.25M [F10] in combined liquidity, comfortably exceeding the warning threshold [RISK]. The primary Meteora pool holds $1.34M [F11] in liquidity with an age of 1004.6 days [F14] and experienced a -2.29% [F12] 24-hour price change alongside a buy transaction share of 57.9% (445 buys / 323 sells) [F13]. DEX volume over twenty-four hours stands at $2.08M [F04], yielding a volume-to-top-five-liquidity ratio of 0.92x [F15]. Across all channels, the single-sided token reserve rests at $2.93M [F05]. 

The asset counts 824,142 [F08] on-chain holders. The top ten holders jointly control 64.74% [F16] of the supply, which triggers the critical holder concentration rule [RISK] since untagged wallets exceed the fifty percent threshold [RISK]. Over a thirty-day window, JUP reached a high of $0.274930 [F18] and a low of $0.169370 [F19], creating a current drawdown of -28.19% [F20] from its peak. Peak-to-median daily volume lumpy behavior registers at 3.55x [F21]. On-chain parameters show standard SPL token implementation [F24] with both mint authority [F25] and freeze authority [F26] successfully revoked. Executable routing for a one thousand USDC buy yields $0.198093 [F27] with a minimal price impact of -0.0007% [F29] and a negligible price gap of +0.33% [F28] against the spot price.

## Context & Recent Signals
GeckoTerminal awards the asset an 89.6/100 [F06] score with verified metadata [F07]. Recent platform updates include the launch of an Adaptive Swap beta [I02], [I03] designed to split large trades for better execution efficiency [I03]. In derivatives, Phoenix surpassed Jupiter's perpetual futures open interest, climbing to $88.6 million compared to Jupiter's $42.5 million [I01]. Additional ecosystem developments involve Jupiter Lend planning a restricted-access market for borrowing against tokenized Bullish Shares [I04], and Jupiter Vaults integrating an Re7-curated USDC strategy backed by card receivables [I05]. Macro and broader market news tracked five related items [F23], noting record stablecoin card spending of $1.48 billion in November [N02], [N03], alongside structural governance and closure votes across other venues [N01], [N05].

## Risks and Unknowns
The risk scoring engine flagged one concentration warning: the top ten untagged holders own 64.74% [RISK] of the supply, crossing the fifty percent threshold [RISK] and adding twenty-five points [RISK] to the composite risk score. No coverage gaps were logged other than the following explicit unknown: top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets, meaning the untagged share equals the total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.197439** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.35B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$655.37M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.08M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$2.93M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,142** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.74%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.25M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.34M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-2.29%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **57.9% (445 buys / 323 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1004.6 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **0.92x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.74%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.74%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-28.19%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.55x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.198093** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.33%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0007%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,251,894 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.74% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24110.3h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 0.92x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.33% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.34M | $637.37K | 2024-03-19 |
| JUP / SOL | orca | $393.55K | $728.76K | 2026-05-01 |
| JUP / USDC | zerofi | $57.00K | $308.00K | 2026-06-16 |
| JUP / USDC | meteora | $172.40K | $79.84K | 2024-05-27 |
| JUP / JitoSOL | meteora | $291.26K | $27.35K | 2024-03-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (28/28 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.197439` (raw: `0.1974385288`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T17:27:22+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.35B` (raw: `1354721566.31067`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T17:27:22+00:00`)
- **[F03]** Verified market cap (USD) = `$655.37M` (raw: `655371372.102818`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T17:27:22+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.08M` (raw: `2080968.83943506`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T17:27:22+00:00`)
- **[F05]** Single-sided token reserve across pools = `$2.93M` (raw: `2929009.0248835008`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-18T17:27:22+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-18T17:27:23+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-18T17:27:23+00:00`)
- **[F08]** Total onchain holders = `824,142` (raw: `824142`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-18T17:27:23+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.74%` (raw: `64.7354`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-18T17:27:23+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.25M` (raw: `2251893.95`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-18T17:27:23+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.34M` (raw: `1337676.78`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-18T17:27:23+00:00`)
- **[F12]** Primary pool 24h price change = `-2.29%` (raw: `-2.29`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-18T17:27:23+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `57.9% (445 buys / 323 sells)` (raw: `57.9`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-18T17:27:23+00:00`)
- **[F14]** Primary pool age = `1004.6 days` (raw: `24110.3`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-18T17:27:23+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `0.92x` (raw: `0.92`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-18T17:27:22+00:00`)
- **[F16]** Top 10 holders combined share = `64.74%` (raw: `64.74`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-18T17:27:23+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.74%` (raw: `64.74`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-18T17:27:23+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-18T17:27:23+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-18T17:27:23+00:00`)
- **[F20]** Drawdown from 30-day high = `-28.19%` (raw: `-28.19`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-18T17:27:23+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.55x` (raw: `3.55`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-18T17:27:23+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-18T17:27:22+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-18T17:27:22+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:27:24+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:27:24+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:27:24+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.198093` (raw: `0.198093`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-18T17:27:24+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.33%` (raw: `0.33`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-18T17:27:24+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0007%` (raw: `-0.0007`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-18T17:27:24+00:00`)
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
