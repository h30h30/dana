# Dana Research Memo: Claudia (CLAUDIA) on Solana

> **As of:** `2026-12-09T16:18:37+00:00` | **Mint:** `2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (35/35 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM)

## Bottom line
Claudia (CLAUDIA) is evaluated with an execution guard status of ALLOW [RISK] and a risk score of zero [RISK]. The asset trades at a spot price of $0.014915 [F01], backed by a verified market cap and fully diluted valuation of $14.11M [F02] [F03]. On-chain authority settings indicate that both the mint authority and freeze authority are revoked [F25] [F26].

## Market, Liquidity & Holder Analysis
The token's twenty-four-hour DEX volume reaches $1.85M [F04], paired with a top-five pools combined liquidity of $930.12K [F10] and a primary pump-swap pool liquidity of $580.12K [F11]. This generates a volume-to-liquidity ratio of 1.99x [F15]. The primary pool has an age of 63.6 days [F14], a twenty-four-hour price change of +16.83% [F12], and a transaction structure consisting of 52.7% buy share out of six thousand seven hundred seventy-two buys and six thousand seventy-four sells [F13]. Single-sided token reserves across pools stand at $381.84K [F05]. Holder distribution shows a total of 19,585 on-chain holders [F08], with the top ten holders controlling 20.35% [F09] [F16] [F17]. Over a thirty-day window, the price reached a high of $0.023934 [F18] and a low of $0.003671 [F19], presenting a drawdown from the thirty-day high of -37.68% [F20] and a peak-to-median daily volume lumpiness ratio of 10.69x [F21]. Executable pricing via Jupiter for a one thousand USDC buy sits at $0.015028 [F27], representing a price gap of +0.76% [F28] with a reported price impact of -0.0087% [F29].

## Context & Recent Signals
The asset has zero matched CoinGecko AI insights [F22] and five matched CoinGecko news articles [F23]. Recent news highlights that CLAUDIA surpassed a market capitalization of $12 million hitting an all-time high [N01], alongside broader macroeconomic and industry coverage including Federal Reserve and interest rate commentary [N02] [N03] [N04], and personnel shifts at Bybit [N05].

## Risks and Unknowns
Risk evaluation rules passed across all parameters with zero penalty points, including liquidity depth ($930,119 actual vs >= $250,000 threshold) [RISK], holder concentration (20.35% actual vs <= 30.0% threshold) [RISK], primary pool age (1526.6h actual vs < 72.0h threshold) [RISK], volume-to-liquidity ratio (1.99x actual vs > 15.0x threshold) [RISK], GeckoTerminal score (93.2 actual vs < 50.0 threshold, with an actual GT score of 93.2/100 [F06] and verified metadata [F07]) [RISK], revoked mint and freeze authorities [RISK], and Jupiter price gap (+0.76% with -0.01% impact vs <= 1.5% threshold) [RISK]. On-chain standards operate via SPL Token-2022 [F24]. Explicitly reported unknowns and coverage gaps logged for the asset include: token includes bonding-curve launchpad metadata with graduated set to true; top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top ten wallets, meaning the untagged share equals the total top-10 share and may include unlabeled protocol or exchange custody wallets; no CoinGecko AI insights were found for coin ID claudia-2; and Token-2022 extensions detected on-chain include metadataPointer and tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'claudia-2'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.014915** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$14.11M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$14.11M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.85M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$381.84K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **93.2/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **19,585** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **20.35%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$930.12K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$580.12K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+16.83%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **52.7% (6,772 buys / 6,074 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **63.6 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.99x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **20.35%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **20.35%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.023934** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.003671** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-37.68%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **10.69x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.015028** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.76%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0087%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $930,119 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 20.35% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 1526.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.99x | > 15.0x | +0 |
| low_gt_score | **PASS** | 93.2 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.76% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| CLAUDIA / SOL | pumpswap | $580.12K | $1.38M | 2026-10-07 |
| CLAUDIA / SOL | meteora | $227.12K | $195.26K | 2026-10-15 |
| CLAUDIA / SOL | meteora | $46.36K | $83.48K | 2026-12-08 |
| CLAUDIA / USDC | meteora | $30.80K | $111.33K | 2026-10-10 |
| CLAUDIA / SOL | meteora | $45.72K | $40.86K | 2026-12-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> INSUFFICIENT_GROUNDING: Draft verified only 2 numeric fact(s); at least 5 required.
- Repair warning: gemini:gemini-3.6-flash -> Client error '429 Too Many Requests' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (35/35 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.014915` (raw: `0.01491483803`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T16:18:37+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$14.11M` (raw: `14112588.5914154`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T16:18:37+00:00`)
- **[F03]** Verified market cap (USD) = `$14.11M` (raw: `14112588.5914154`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T16:18:37+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.85M` (raw: `1852712.63012642`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T16:18:37+00:00`)
- **[F05]** Single-sided token reserve across pools = `$381.84K` (raw: `381838.0507195571`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-09T16:18:37+00:00`)
- **[F06]** GeckoTerminal (GT) score = `93.2/100` (raw: `93.2`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-09T16:18:37+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-09T16:18:37+00:00`)
- **[F08]** Total onchain holders = `19,585` (raw: `19585`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-09T16:18:37+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `20.35%` (raw: `20.35`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-09T16:18:37+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$930.12K` (raw: `930118.84`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-09T16:18:37+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$580.12K` (raw: `580115.62`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` (as of `2026-12-09T16:18:37+00:00`)
- **[F12]** Primary pool 24h price change = `+16.83%` (raw: `16.83`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` (as of `2026-12-09T16:18:37+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `52.7% (6,772 buys / 6,074 sells)` (raw: `52.7`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-09T16:18:37+00:00`)
- **[F14]** Primary pool age = `63.6 days` (raw: `1526.6`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-09T16:18:37+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.99x` (raw: `1.99`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-09T16:18:37+00:00`)
- **[F16]** Top 10 holders combined share = `20.35%` (raw: `20.35`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-09T16:18:37+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `20.35%` (raw: `20.35`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-09T16:18:37+00:00`)
- **[F18]** 30-day high price = `$0.023934` (raw: `0.023933557883980546`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-09T16:18:38+00:00`)
- **[F19]** 30-day low price = `$0.003671` (raw: `0.003671258407628044`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-09T16:18:38+00:00`)
- **[F20]** Drawdown from 30-day high = `-37.68%` (raw: `-37.68`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-09T16:18:38+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `10.69x` (raw: `10.69`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-09T16:18:38+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=claudia-2` (as of `2026-12-09T16:18:37+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=claudia-2` (as of `2026-12-09T16:18:37+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:18:38+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:18:38+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:18:38+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.015028` (raw: `0.015028`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-09T16:18:38+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.76%` (raw: `0.76`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-09T16:18:38+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0087%` (raw: `-0.0087`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-09T16:18:38+00:00`)
- **[N01]** News (Lookonchain): Solana-based meme coin CLAUDIA has surpassed a market capitalization of $12 million, hitting an all-time high. — https://lookonchain.com/feeds/83532
- **[N02]** News (Lookonchain): Analysis: Following the midterm elections, the Federal Reserve will focus its efforts on controlling inflation, and if the Iran conflict is resolved, no further interest rate hikes will be necessary. — https://lookonchain.com/feeds/80643
- **[N03]** News (BeInCrypto): 2 Fed Debates Could Move Bitcoin and Gold Now That a Hold Is Priced In — https://beincrypto.com/fed-debates-bitcoin-gold-hold-priced-in/
- **[N04]** News (PANews (EN)): "Sahm Rule" Creator: The Fed Can't Wait Any Longer, an October Rate Hike Is the Safer "Insurance" — https://www.panewslab.com/en/articles/01a15dfd-28f1-72de-83cb-989a0854d334
- **[N05]** News (PANews (EN)): Bybit营销主管Claudia因个人原因宣布离职 — https://www.panewslab.com/en/articles/01a1597b-9d7f-711d-866e-d53ecb928f1f

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
