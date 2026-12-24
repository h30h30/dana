# Dana Research Memo: Claudia (CLAUDIA) on Solana

> **As of:** `2026-12-24T04:58:49+00:00` | **Mint:** `2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM)

## Bottom line
**Claudia (CLAUDIA)** on Solana currently trades at $0.007884 [F01] with $899.72K [F04] in 24h DEX volume across $741.66K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 20.81% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.007884** [F01]; Fully diluted valuation (FDV): **$7.45M** [F02]; Verified market cap (USD): **$7.45M** [F03]; 24h DEX volume (USD): **$899.72K** [F04]; Single-sided token reserve across pools: **$373.69K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$741.66K** [F10]; Primary pool liquidity (pumpswap): **$425.70K** [F11]; Primary pool 24h price change: **-14.42%** [F12]; Primary pool 24h buy transaction share: **57.5% (3,033 buys / 2,243 sells)** [F13]; Primary pool age: **78.1 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **1.21x** [F15].
- **Holders:** Top 10 holders combined share: **20.81%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **20.81%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.023934** [F18]; 30-day low price: **$0.005971** [F19]; Drawdown from 30-day high: **-67.06%** [F20]; Peak-to-median daily volume ratio (lumpiness): **13.56x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (dflow): **$0.007906** [F27]; Jupiter quote vs CoinGecko spot price gap: **+0.29%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0095%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insights:** None returned for this token.
- **News [N01] (Lookonchain):** Solana-based meme coin CLAUDIA has surpassed a market capitalization of $12 million, hitting an all-time high.
- **News [N02] (Lookonchain):** Analysis: Following the midterm elections, the Federal Reserve will focus its efforts on controlling inflation, and if the Iran conflict is resolved, no further interest rate hikes will be necessary.
- **News [N03] (BeInCrypto):** 2 Fed Debates Could Move Bitcoin and Gold Now That a Hold Is Priced In

## Risks and Unknowns
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'claudia-2'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.007884** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$7.45M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$7.45M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$899.72K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$373.69K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **86.0/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **19,665** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **20.81%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$741.66K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$425.70K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-14.42%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **57.5% (3,033 buys / 2,243 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **78.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.21x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **20.81%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **20.81%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.023934** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.005971** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-67.06%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **13.56x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (dflow) | **$0.007906** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.29%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0095%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $741,664 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 20.81% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 1875.2h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.21x | > 15.0x | +0 |
| low_gt_score | **PASS** | 86.0 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.29% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| CLAUDIA / SOL | pumpswap | $425.70K | $556.48K | 2026-10-07 |
| CLAUDIA / SOL | meteora | $208.60K | $196.85K | 2026-10-15 |
| CLAUDIA / SOL | meteora | $41.95K | $90.05K | 2026-12-01 |
| CLAUDIA / USDC | meteora | $30.81K | $24.03K | 2026-10-10 |
| CLAUDIA / SOL | meteora | $34.60K | $16.53K | 2026-12-08 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 13: claimed '2', does not match cited source(s): [RISK]=0/100, [RISK]=0/100, [RISK]=0/100.
- Repair attempt 2 still had 5 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## bottom line, ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> VALUE_MISMATCH: Line 2: claimed '2.0', does not match cited source(s): [RISK]=0/100, [RISK]=0/100.
-   -> VALUE_MISMATCH: Line 2: claimed '2.0', does not match cited source(s): [RISK]=0/100.
-   -> VALUE_MISMATCH: Line 2: claimed '2.0', does not match cited source(s): [RISK]=0/100, [RISK]=0/100.
-   -> UNGROUNDED_NUMBER: Line 10: number '$7.45' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.007884` (raw: `0.007883818644`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-24T04:58:49+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$7.45M` (raw: `7451865.99920623`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-24T04:58:49+00:00`)
- **[F03]** Verified market cap (USD) = `$7.45M` (raw: `7451865.99920852`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-24T04:58:49+00:00`)
- **[F04]** 24h DEX volume (USD) = `$899.72K` (raw: `899716.033685343`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-24T04:58:49+00:00`)
- **[F05]** Single-sided token reserve across pools = `$373.69K` (raw: `373688.8842872496`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-24T04:58:49+00:00`)
- **[F06]** GeckoTerminal (GT) score = `86.0/100` (raw: `86.0`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-24T04:58:49+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-24T04:58:49+00:00`)
- **[F08]** Total onchain holders = `19,665` (raw: `19665`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-24T04:58:49+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `20.81%` (raw: `20.8055`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-24T04:58:49+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$741.66K` (raw: `741663.76`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-24T04:58:49+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$425.70K` (raw: `425697.92`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` (as of `2026-12-24T04:58:49+00:00`)
- **[F12]** Primary pool 24h price change = `-14.42%` (raw: `-14.42`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` (as of `2026-12-24T04:58:49+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `57.5% (3,033 buys / 2,243 sells)` (raw: `57.5`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-24T04:58:49+00:00`)
- **[F14]** Primary pool age = `78.1 days` (raw: `1875.2`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-24T04:58:49+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.21x` (raw: `1.21`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-24T04:58:49+00:00`)
- **[F16]** Top 10 holders combined share = `20.81%` (raw: `20.81`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-24T04:58:49+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `20.81%` (raw: `20.81`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-24T04:58:49+00:00`)
- **[F18]** 30-day high price = `$0.023934` (raw: `0.023933557883980546`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-24T04:58:49+00:00`)
- **[F19]** 30-day low price = `$0.005971` (raw: `0.005970860100856656`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-24T04:58:49+00:00`)
- **[F20]** Drawdown from 30-day high = `-67.06%` (raw: `-67.06`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-24T04:58:49+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `13.56x` (raw: `13.56`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-24T04:58:49+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=claudia-2` (as of `2026-12-24T04:58:49+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=claudia-2` (as of `2026-12-24T04:58:49+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T04:58:50+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T04:58:50+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T04:58:50+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (dflow) = `$0.007906` (raw: `0.007906`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-24T04:58:50+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.29%` (raw: `0.29`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-24T04:58:50+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0095%` (raw: `-0.0095`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-24T04:58:50+00:00`)
- **[N01]** News (Lookonchain): Solana-based meme coin CLAUDIA has surpassed a market capitalization of $12 million, hitting an all-time high. — https://lookonchain.com/feeds/83532
- **[N02]** News (Lookonchain): Analysis: Following the midterm elections, the Federal Reserve will focus its efforts on controlling inflation, and if the Iran conflict is resolved, no further interest rate hikes will be necessary. — https://lookonchain.com/feeds/80643
- **[N03]** News (BeInCrypto): 2 Fed Debates Could Move Bitcoin and Gold Now That a Hold Is Priced In — https://beincrypto.com/fed-debates-bitcoin-gold-hold-priced-in/
- **[N04]** News (PANews (EN)): "Sahm Rule" Creator: The Fed Can't Wait Any Longer, an October Rate Hike Is the Safer "Insurance" — https://www.panewslab.com/en/articles/01a15dfd-28f1-72de-83cb-989a0854d334
- **[N05]** News (PANews (EN)): Bybit营销主管Claudia因个人原因宣布离职 — https://www.panewslab.com/en/articles/01a1597b-9d7f-711d-866e-d53ecb928f1f

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
