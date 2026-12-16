# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-16T05:36:28+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
**Jupiter (JUP)** on Solana currently trades at $0.184779 [F01] with $3.20M [F04] in 24h DEX volume across $2.05M [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **25/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 64.72% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.184779** [F01]; Fully diluted valuation (FDV): **$1.27B** [F02]; Verified market cap (USD): **$613.35M** [F03]; 24h DEX volume (USD): **$3.20M** [F04]; Single-sided token reserve across pools: **$3.08M** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$2.05M** [F10]; Primary pool liquidity (meteora): **$1.29M** [F11]; Primary pool 24h price change: **+1.50%** [F12]; Primary pool 24h buy transaction share: **43.9% (585 buys / 747 sells)** [F13]; Primary pool age: **1002.1 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **1.56x** [F15].
- **Holders:** Top 10 holders combined share: **64.72%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **64.72%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.274930** [F18]; 30-day low price: **$0.169370** [F19]; Drawdown from 30-day high: **-32.79%** [F20]; Peak-to-median daily volume ratio (lumpiness): **3.38x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$0.183897** [F27]; Jupiter quote vs CoinGecko spot price gap: **-0.48%** [F28]; Jupiter reported price impact ($1,000 buy): **0.0003%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest — Phoenix's Solana perpetuals open interest surged over sixfold in 26 days to $88.6 million. This surpassed Jupiter's open interest, which stood at $42.5 million on December 11th.
- **CoinGecko AI Insight [I02]:** Jupiter Launches Adaptive Swap Beta for Large Solana Trades — Jupiter's Adaptive Swap beta splits large Solana trades into smaller parts to improve execution. There are no added fees, and unfilled amounts return to users.
- **CoinGecko AI Insight [I03]:** Jupiter Launches Adaptive Swap Beta for Solana Trades — Jupiter has introduced Adaptive Swap in beta. This new feature aims to split large Solana trades, enhancing execution efficiency for users.
- **News [N01] (Lookonchain):** Stablecoin card spending hit a record $1.48 billion in November, up 157% from January.
- **News [N02] (Blockonomi):** Stablecoin Card Spending Hits Record $1.48B, Surges 157%
- **News [N03] (TechFlow):** Behind Oracle's Glowing Financial Report: 200 Billion in Highly Leveraged AI Data Centers, Equity Has Shrunk by 40%

## Risks and Unknowns
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.184779** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.27B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$613.35M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.20M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.08M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,294** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.72%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.05M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.29M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+1.50%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **43.9% (585 buys / 747 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1002.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.56x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.72%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.72%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-32.79%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.38x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.183897** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.48%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,051,978 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.72% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24050.4h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.56x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.48% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.29M | $1.01M | 2024-03-19 |
| JUP / SOL | orca | $393.62K | $1.35M | 2026-05-01 |
| JUP / USDC | meteora | $163.16K | $131.51K | 2024-05-27 |
| JUP / USDC | zerofi | $55.00K | $273.05K | 2026-06-16 |
| JUP / SOL | meteora | $153.17K | $70.55K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> INSUFFICIENT_GROUNDING: Draft verified only 0 numeric fact(s); at least 5 required.
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 12: claimed '11', does not match cited source(s): [I01]=context_item.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.184779` (raw: `0.1847787055`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T05:36:28+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.27B` (raw: `1267856376.2487`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T05:36:28+00:00`)
- **[F03]** Verified market cap (USD) = `$613.35M` (raw: `613348744.641491`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T05:36:28+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.20M` (raw: `3197906.7722059`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T05:36:28+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.08M` (raw: `3079987.2557471083`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-16T05:36:28+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-16T05:36:28+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-16T05:36:28+00:00`)
- **[F08]** Total onchain holders = `824,294` (raw: `824294`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-16T05:36:28+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.72%` (raw: `64.7235`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-16T05:36:28+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.05M` (raw: `2051977.8`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-16T05:36:28+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.29M` (raw: `1287028.06`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-16T05:36:28+00:00`)
- **[F12]** Primary pool 24h price change = `+1.50%` (raw: `1.5`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-16T05:36:28+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `43.9% (585 buys / 747 sells)` (raw: `43.9`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-16T05:36:28+00:00`)
- **[F14]** Primary pool age = `1002.1 days` (raw: `24050.4`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-16T05:36:28+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.56x` (raw: `1.56`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-16T05:36:28+00:00`)
- **[F16]** Top 10 holders combined share = `64.72%` (raw: `64.72`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-16T05:36:29+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.72%` (raw: `64.72`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-16T05:36:29+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-16T05:36:29+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-16T05:36:29+00:00`)
- **[F20]** Drawdown from 30-day high = `-32.79%` (raw: `-32.79`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-16T05:36:29+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.38x` (raw: `3.38`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-16T05:36:29+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-16T05:36:28+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-16T05:36:28+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:36:29+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:36:29+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:36:29+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.183897` (raw: `0.183897`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-16T05:36:29+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.48%` (raw: `-0.48`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-16T05:36:29+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `0.0003%` (raw: `0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-16T05:36:29+00:00`)
- **[I01]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[N01]** News (Lookonchain): Stablecoin card spending hit a record $1.48 billion in November, up 157% from January. — https://lookonchain.com/feeds/86100
- **[N02]** News (Blockonomi): Stablecoin Card Spending Hits Record $1.48B, Surges 157% — https://blockonomi.com/stablecoin-card-spending-hits-record-1-48b-surges-157/
- **[N03]** News (TechFlow): Behind Oracle's Glowing Financial Report: 200 Billion in Highly Leveraged AI Data Centers, Equity Has Shrunk by 40% — https://www.techflowpost.com/en-US/article/36212/oracle-earnings-ai-datacenter-leverage-equity
- **[N04]** News (TechFlow): Velocity Shut Down: No Matter How Fast Solana Runs, It Can't Save Perpetual Contracts on General-Purpose Chains — https://www.techflowpost.com/en-US/article/36210/velocity-shutdown-solana-perps-general-purpose-chains
- **[N05]** News (TechFlow): USDD Centers on Core Security to Build Trust in the New Era of Digital Finance — https://www.techflowpost.com/en-US/article/36195/usdd-focus-on-security-building-trust-in-digital-finance

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
