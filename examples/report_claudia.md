# Dana Research Memo: Claudia (CLAUDIA) on Solana

> **As of:** `2026-12-09T14:56:36+00:00` | **Mint:** `2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM)

## Bottom line
**Claudia (CLAUDIA)** on Solana currently trades at $0.014704 [F01] with $1.77M [F04] in 24h DEX volume across $924.03K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 20.35% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.014704** [F01]; Fully diluted valuation (FDV): **$13.91M** [F02]; Verified market cap (USD): **$13.91M** [F03]; 24h DEX volume (USD): **$1.77M** [F04]; Single-sided token reserve across pools: **$384.97K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$924.03K** [F10]; Primary pool liquidity (pumpswap): **$578.80K** [F11]; Primary pool 24h price change: **+12.69%** [F12]; Primary pool 24h buy transaction share: **53.7% (6,729 buys / 5,791 sells)** [F13]; Primary pool age: **63.6 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **1.91x** [F15].
- **Holders:** Top 10 holders combined share: **20.35%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **20.35%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.023934** [F18]; 30-day low price: **$0.003671** [F19]; Drawdown from 30-day high: **-38.56%** [F20]; Peak-to-median daily volume ratio (lumpiness): **10.69x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (metis): **$0.014807** [F27]; Jupiter quote vs CoinGecko spot price gap: **+0.70%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0067%** [F29].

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
| `[F01]` | market | Spot price (USD) | **$0.014704** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$13.91M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$13.91M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.77M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$384.97K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **93.2/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **19,533** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **20.31%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$924.03K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$578.80K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+12.69%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **53.7% (6,729 buys / 5,791 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **63.6 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.91x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **20.35%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **20.35%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.023934** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.003671** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-38.56%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **10.69x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.014807** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.70%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0067%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $924,032 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 20.35% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 1525.2h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.91x | > 15.0x | +0 |
| low_gt_score | **PASS** | 93.2 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.70% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| CLAUDIA / SOL | pumpswap | $578.80K | $1.36M | 2026-10-07 |
| CLAUDIA / SOL | meteora | $228.22K | $172.42K | 2026-10-15 |
| CLAUDIA / USDC | meteora | $30.17K | $110.20K | 2026-10-10 |
| CLAUDIA / SOL | meteora | $37.88K | $74.66K | 2026-12-08 |
| CLAUDIA / SOL | meteora | $48.97K | $36.77K | 2026-12-01 |

## 4. Agent Execution & Verifier Trace

- Provider warning: gemini:gemini-3.5-flash-lite -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Draft 1 generated by gemini:gemini-3.6-flash.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.
-   -> UNGROUNDED_NUMBER: Line 5: number '-38.56%' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> Client error '429 Too Many Requests' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429
- Repair warning: gemini:gemini-3.5-flash-lite -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Repair warning: gemini:gemini-3.8-flash -> The read operation timed out
- Repair warning: groq:llama-3.3-70b-versatile -> HTTP 403: {"error":{"message":"Access denied. Please check your network settings."}}
- Repair warning: groq:openai/gpt-oss-120b -> HTTP 403: {"error":{"message":"Access denied. Please check your network settings."}}
- Repair call failed; activating deterministic fallback.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.014704` (raw: `0.01470388958`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T14:56:36+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$13.91M` (raw: `13912986.7780031`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T14:56:36+00:00`)
- **[F03]** Verified market cap (USD) = `$13.91M` (raw: `13912986.7780031`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T14:56:36+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.77M` (raw: `1766497.73001699`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T14:56:36+00:00`)
- **[F05]** Single-sided token reserve across pools = `$384.97K` (raw: `384970.9182835125`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T14:56:36+00:00`)
- **[F06]** GeckoTerminal (GT) score = `93.2/100` (raw: `93.2`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-09T14:26:36+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-09T14:26:36+00:00`)
- **[F08]** Total onchain holders = `19,533` (raw: `19533`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-09T14:26:36+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `20.31%` (raw: `20.306`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-09T14:26:36+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$924.03K` (raw: `924031.61`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-09T14:56:37+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$578.80K` (raw: `578798.96`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` (as of `2026-12-09T14:56:37+00:00`)
- **[F12]** Primary pool 24h price change = `+12.69%` (raw: `12.69`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` (as of `2026-12-09T14:56:37+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `53.7% (6,729 buys / 5,791 sells)` (raw: `53.7`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-09T14:56:37+00:00`)
- **[F14]** Primary pool age = `63.6 days` (raw: `1525.2`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-09T14:56:37+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.91x` (raw: `1.91`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-09T14:56:36+00:00`)
- **[F16]** Top 10 holders combined share = `20.35%` (raw: `20.35`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-09T14:56:38+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `20.35%` (raw: `20.35`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-09T14:56:38+00:00`)
- **[F18]** 30-day high price = `$0.023934` (raw: `0.023933557883980546`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-09T14:56:38+00:00`)
- **[F19]** 30-day low price = `$0.003671` (raw: `0.003671258407628044`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-09T14:56:38+00:00`)
- **[F20]** Drawdown from 30-day high = `-38.56%` (raw: `-38.56`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-09T14:56:38+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `10.69x` (raw: `10.69`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-09T14:56:38+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=claudia-2` (as of `2026-12-09T14:56:36+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=claudia-2` (as of `2026-12-09T14:56:36+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T14:56:38+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T14:56:38+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T14:56:38+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.014807` (raw: `0.014807`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-09T14:56:40+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.70%` (raw: `0.7`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-09T14:56:40+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0067%` (raw: `-0.0067`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-09T14:56:40+00:00`)
- **[N01]** News (Lookonchain): Solana-based meme coin CLAUDIA has surpassed a market capitalization of $12 million, hitting an all-time high. — https://lookonchain.com/feeds/83532
- **[N02]** News (Lookonchain): Analysis: Following the midterm elections, the Federal Reserve will focus its efforts on controlling inflation, and if the Iran conflict is resolved, no further interest rate hikes will be necessary. — https://lookonchain.com/feeds/80643
- **[N03]** News (BeInCrypto): 2 Fed Debates Could Move Bitcoin and Gold Now That a Hold Is Priced In — https://beincrypto.com/fed-debates-bitcoin-gold-hold-priced-in/
- **[N04]** News (PANews (EN)): "Sahm Rule" Creator: The Fed Can't Wait Any Longer, an October Rate Hike Is the Safer "Insurance" — https://www.panewslab.com/en/articles/01a15dfd-28f1-72de-83cb-989a0854d334
- **[N05]** News (PANews (EN)): Bybit营销主管Claudia因个人原因宣布离职 — https://www.panewslab.com/en/articles/01a1597b-9d7f-711d-866e-d53ecb928f1f

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
