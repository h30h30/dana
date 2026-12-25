# Dana Research Memo: Kekius Maximus (KM) on Solana

> **As of:** `2026-12-25T04:47:13+00:00` | **Mint:** `FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `CAUTION`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42)

## Bottom line
**Kekius Maximus (KM)** on Solana currently trades at $0.000460 [F01] with $767.97K [F04] in 24h DEX volume across $114.19K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **25/100 (LOW) [RISK]** (Execution Guard: **CAUTION**) with 7/7 data arms active. Top 10 untagged wallets hold 23.15% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.000460** [F01]; Fully diluted valuation (FDV): **$459.73K** [F02]; Verified market cap (USD): **$459.73K** [F03]; 24h DEX volume (USD): **$767.97K** [F04]; Single-sided token reserve across pools: **$94.73K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$114.19K** [F10]; Primary pool liquidity (raydium): **$106.21K** [F11]; Primary pool 24h price change: **+295.36%** [F12]; Primary pool 24h buy transaction share: **58.7% (8,333 buys / 5,852 sells)** [F13]; Primary pool age: **741.1 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **6.73x** [F15].
- **Holders:** Top 10 holders combined share: **23.15%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **23.15%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.000922** [F18]; 30-day low price: **$0.000028** [F19]; Drawdown from 30-day high: **-50.09%** [F20]; Peak-to-median daily volume ratio (lumpiness): **2238.60x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (metis): **$0.000471** [F27]; Jupiter quote vs CoinGecko spot price gap: **+2.43%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0204%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insights:** None returned for this token.
- **News [N01] (NewsBTC):** Best Altcoins to Buy Now as Elon Musk Plans to Reshape Crypto Through a DEX on Twitter (X)
- **News [N02] (NewsBTC):** Fake Meme Coins Catapult After Musk Kekius Tweet: 3 Safe Meme Coins That Could Explode
- **News [N03] (Benzinga):** Elon Musk's 'Kekius Maximus' Gameplay Sends These Namesake Coins Surging

## Risks and Unknowns
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'kekius-maximus-4'.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.000460** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$459.73K** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$459.73K** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$767.97K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$94.73K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **82.9/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **9,919** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **23.15%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$114.19K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$106.21K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+295.36%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **58.7% (8,333 buys / 5,852 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **741.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **6.73x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **23.15%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **23.15%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.000922** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000028** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-50.09%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **2238.60x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.000471** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+2.43%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0204%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $114,189 | < $250,000 | +15 |
| holder_concentration | **PASS** | 23.15% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 17785.8h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 6.73x | > 15.0x | +0 |
| low_gt_score | **PASS** | 82.9 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +2.43% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| KM / SOL | raydium | $106.21K | $749.23K | 2024-12-14 |
| KM / SOL | meteora | $7.07K | $18.21K | 2026-12-23 |
| KM / SOL | meteora-dlmm-pro | $716.55 | $673.91 | 2026-12-23 |
| KM / SOL | raydium-clmm | $167.08 | $104.67 | 2026-12-25 |
| KM / MOBAMBO | meteora-damm-v2 | $22.03 | $80.67 | 2026-08-15 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 15: number '4' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 2 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 5: claimed '$1,000', does not match cited source(s): [RISK]=25/100.
-   -> UNGROUNDED_NUMBER: Line 15: number '4' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.000460` (raw: `0.0004600562424`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42` (as of `2026-12-25T04:47:13+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$459.73K` (raw: `459733.349907424`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42` (as of `2026-12-25T04:47:13+00:00`)
- **[F03]** Verified market cap (USD) = `$459.73K` (raw: `459733.349908616`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42` (as of `2026-12-25T04:47:13+00:00`)
- **[F04]** 24h DEX volume (USD) = `$767.97K` (raw: `767973.028188737`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42` (as of `2026-12-25T04:47:13+00:00`)
- **[F05]** Single-sided token reserve across pools = `$94.73K` (raw: `94733.21516938526`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42` (as of `2026-12-25T04:47:13+00:00`)
- **[F06]** GeckoTerminal (GT) score = `82.9/100` (raw: `82.9`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/info` (as of `2026-12-25T04:47:13+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/info` (as of `2026-12-25T04:47:13+00:00`)
- **[F08]** Total onchain holders = `9,919` (raw: `9919`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/info` (as of `2026-12-25T04:47:13+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `23.15%` (raw: `23.1495`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/info` (as of `2026-12-25T04:47:13+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$114.19K` (raw: `114188.86`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-25T04:47:13+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$106.21K` (raw: `106211.31`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/pools` (as of `2026-12-25T04:47:13+00:00`)
- **[F12]** Primary pool 24h price change = `+295.36%` (raw: `295.36`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/pools` (as of `2026-12-25T04:47:13+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `58.7% (8,333 buys / 5,852 sells)` (raw: `58.7`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-25T04:47:13+00:00`)
- **[F14]** Primary pool age = `741.1 days` (raw: `17785.8`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-25T04:47:13+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `6.73x` (raw: `6.73`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-25T04:47:13+00:00`)
- **[F16]** Top 10 holders combined share = `23.15%` (raw: `23.15`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-25T04:47:13+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `23.15%` (raw: `23.15`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-25T04:47:13+00:00`)
- **[F18]** 30-day high price = `$0.000922` (raw: `0.0009217965733129888`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-25T04:47:14+00:00`)
- **[F19]** 30-day low price = `$0.000028` (raw: `2.8428702142606284e-05`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-25T04:47:14+00:00`)
- **[F20]** Drawdown from 30-day high = `-50.09%` (raw: `-50.09`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-25T04:47:14+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `2238.60x` (raw: `2238.6`) — `GET /onchain/networks/solana/tokens/FThrNpdic79XRV6i9aCWQ2UTp7oRQuCXAgUWtZR2cs42/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-25T04:47:14+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=kekius-maximus-4` (as of `2026-12-25T04:47:13+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=kekius-maximus-4` (as of `2026-12-25T04:47:13+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-25T04:47:14+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-25T04:47:14+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-25T04:47:14+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.000471` (raw: `0.000471`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-25T04:47:14+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+2.43%` (raw: `2.43`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-25T04:47:14+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0204%` (raw: `-0.0204`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-25T04:47:14+00:00`)
- **[N01]** News (NewsBTC): Best Altcoins to Buy Now as Elon Musk Plans to Reshape Crypto Through a DEX on Twitter (X) — https://www.newsbtc.com/news/best-altcoins-elon-musk-reshape-crypto-dex-twitter-x/
- **[N02]** News (NewsBTC): Fake Meme Coins Catapult After Musk Kekius Tweet: 3 Safe Meme Coins That Could Explode — https://www.newsbtc.com/news/fake-meme-coins-catapult-after-musk-kekius-tweet-3-safe-meme-coins-that-could-explode/
- **[N03]** News (Benzinga): Elon Musk's 'Kekius Maximus' Gameplay Sends These Namesake Coins Surging — https://www.benzinga.com/cannabis/25/06/45714198/elon-musks-kekius-maximus-gameplay-sends-these-namesake-coins-surging?utm_source=coingecko&amp;utm_campaign=partner_feed&amp;utm_medium=partner_feed&amp;utm_content=site
- **[N04]** News (Benzinga): Elon Musk's New 'Emperor Kekius Maximus' Avatar Sends Pepe And This Namesake Coin Rallying — https://www.benzinga.com/trading-ideas/movers/25/05/45486627/elon-musks-new-emperor-kekius-maximus-avatar-sends-pepe-and-this-namesake-coin-rallying?utm_source=coingecko&amp;utm_campaign=partner_feed&amp;utm_medium=partner_feed&amp;utm_content=site
- **[N05]** News (TheNewsCrypto): KEKIUS Blasts Past $0.06 After Musk’s Profile Change—Will the Rally Last or Fade? — https://thenewscrypto.com/kekius-blasts-past-0-06-after-musks-profile-change-will-the-rally-last-or-fade/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
