# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-23T04:54:08+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
**Jupiter (JUP)** on Solana currently trades at $0.190542 [F01] with $2.50M [F04] in 24h DEX volume across $2.28M [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **25/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 64.24% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.190542** [F01]; Fully diluted valuation (FDV): **$1.31B** [F02]; Verified market cap (USD): **$648.19M** [F03]; 24h DEX volume (USD): **$2.50M** [F04]; Single-sided token reserve across pools: **$3.18M** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$2.28M** [F10]; Primary pool liquidity (meteora): **$1.36M** [F11]; Primary pool 24h price change: **+1.46%** [F12]; Primary pool 24h buy transaction share: **43.0% (578 buys / 767 sells)** [F13]; Primary pool age: **1009.1 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **1.10x** [F15].
- **Holders:** Top 10 holders combined share: **64.24%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **64.24%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.254181** [F18]; 30-day low price: **$0.169370** [F19]; Drawdown from 30-day high: **-25.04%** [F20]; Peak-to-median daily volume ratio (lumpiness): **4.54x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$0.190670** [F27]; Jupiter quote vs CoinGecko spot price gap: **+0.07%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0001%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Jupiter DAO Votes on Extending Staking Rewards with Reduced Yields — Jupiter DAO initiated a vote to extend Active Staking Rewards through 2027. The proposal would halve quarterly JUP distribution to 25 million, reducing yields from 18% to 8.8%.
- **CoinGecko AI Insight [I02]:** Jupiter Holds Significant Share of Solana's DeFi Total Value Locked — Jupiter and Kamino collectively held $2.28 billion, representing 58% of Solana's $3.91 billion DeFi Total Value Locked on December 18, according to DefiLlama data.
- **CoinGecko AI Insight [I03]:** Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest — Phoenix's Solana perpetuals open interest surged over sixfold in 26 days to $88.6 million. This surpassed Jupiter's open interest, which stood at $42.5 million on December 11th.
- **News [N01] (CoinGecko):** How to Get Solana Wallet Balances, Trades, Transfers and PnL
- **News [N02] (Crypto.news):** Jupiter DAO puts JUP staking rewards to a vote: half or nothing?
- **News [N03] (PANews (EN)):** Jupiter Launches ASR Vote to Halve Quarterly Rewards to 25 Million JUP

## Risks and Unknowns
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.190542** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.31B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$648.19M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.50M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.18M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **823,978** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.24%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.28M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.36M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+1.46%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **43.0% (578 buys / 767 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1009.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.10x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.24%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.24%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.254181** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-25.04%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **4.54x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.190670** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.07%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0001%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,279,241 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.24% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24217.7h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.10x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.07% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.36M | $658.36K | 2024-03-19 |
| JUP / SOL | orca | $396.29K | $905.99K | 2026-05-01 |
| JUP / USDC | zerofi | $55.54K | $456.40K | 2026-06-16 |
| JUP / USDC | meteora | $175.53K | $137.33K | 2024-05-27 |
| JUP / JitoSOL | meteora | $292.69K | $44.36K | 2024-03-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 8: claimed '11', does not match cited source(s): [I03]=context_item.
- Repair attempt 2 still had 7 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## bottom line, ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> UNGROUNDED_NUMBER: Line 2: number '0' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 2: number '1' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 2: number '2' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 2: number '3' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> ... and 2 more issue(s) omitted for brevity.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.190542` (raw: `0.1905415185`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-23T04:54:08+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.31B` (raw: `1307397829.7765`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-23T04:54:08+00:00`)
- **[F03]** Verified market cap (USD) = `$648.19M` (raw: `648187436.35608`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-23T04:54:08+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.50M` (raw: `2501247.19402455`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-23T04:54:08+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.18M` (raw: `3178452.183661926`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-23T04:54:08+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-23T04:54:08+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-23T04:54:08+00:00`)
- **[F08]** Total onchain holders = `823,978` (raw: `823978`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-23T04:54:08+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.24%` (raw: `64.2435`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-23T04:54:08+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.28M` (raw: `2279240.59`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-23T04:54:09+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.36M` (raw: `1359196.2`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-23T04:54:09+00:00`)
- **[F12]** Primary pool 24h price change = `+1.46%` (raw: `1.46`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-23T04:54:09+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `43.0% (578 buys / 767 sells)` (raw: `43.0`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-23T04:54:09+00:00`)
- **[F14]** Primary pool age = `1009.1 days` (raw: `24217.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-23T04:54:09+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.10x` (raw: `1.1`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-23T04:54:08+00:00`)
- **[F16]** Top 10 holders combined share = `64.24%` (raw: `64.24`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-23T04:54:09+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.24%` (raw: `64.24`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-23T04:54:09+00:00`)
- **[F18]** 30-day high price = `$0.254181` (raw: `0.2541809188929491`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-23T04:54:09+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-23T04:54:09+00:00`)
- **[F20]** Drawdown from 30-day high = `-25.04%` (raw: `-25.04`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-23T04:54:09+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `4.54x` (raw: `4.54`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-23T04:54:09+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-23T04:54:08+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-23T04:54:08+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:54:10+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:54:10+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:54:10+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.190670` (raw: `0.19067`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-23T04:54:10+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.07%` (raw: `0.07`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-23T04:54:10+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0001%` (raw: `-0.0001`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-23T04:54:10+00:00`)
- **[I01]** CoinGecko AI Insight: Jupiter DAO Votes on Extending Staking Rewards with Reduced Yields (posted `2026-12-22T14:56:19.327506Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Holds Significant Share of Solana's DeFi Total Value Locked (posted `2026-12-19T06:55:57.645409Z`)
- **[I03]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[N01]** News (CoinGecko): How to Get Solana Wallet Balances, Trades, Transfers and PnL — https://www.coingecko.com/learn/get-solana-wallet-balances-trades-transfers-pnl
- **[N02]** News (Crypto.news): Jupiter DAO puts JUP staking rewards to a vote: half or nothing? — https://crypto.news/jupiter-dao-jup-staking-rewards-vote/
- **[N03]** News (PANews (EN)): Jupiter Launches ASR Vote to Halve Quarterly Rewards to 25 Million JUP — https://www.panewslab.com/en/articles/01a29e78-131c-74f5-93df-ad57bbbaac9f
- **[N04]** News (Lookonchain): Jupiter DAO votes on halving or eliminating staking rewards — https://lookonchain.com/feeds/87156
- **[N05]** News (TechFlow): Jupiter DAO Votes on Halving or Terminating Staking Rewards — https://www.techflowpost.com/en-US/newsletter/150863/jupiter-dao-votes-on-halving-or-ending-staking-rewards-35d1279bee

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
