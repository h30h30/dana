# Dana Research Memo: ni hao cat (mihao) on Solana

> **As of:** `2026-12-09T16:18:51+00:00` | **Mint:** `4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump)

## Bottom line
**ni hao cat (mihao)** on Solana currently trades at $0.002787 [F01] with $747.39K [F04] in 24h DEX volume across $468.60K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 25.64% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.002787** [F01]; Fully diluted valuation (FDV): **$2.62M** [F02]; Verified market cap (USD): **$2.62M** [F03]; 24h DEX volume (USD): **$747.39K** [F04]; Single-sided token reserve across pools: **$233.48K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$468.60K** [F10]; Primary pool liquidity (pumpswap): **$206.38K** [F11]; Primary pool 24h price change: **-10.46%** [F12]; Primary pool 24h buy transaction share: **63.8% (4,121 buys / 2,341 sells)** [F13]; Primary pool age: **45.0 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **1.59x** [F15].
- **Holders:** Top 10 holders combined share: **25.64%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **25.64%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.027639** [F18]; 30-day low price: **$0.000497** [F19]; Drawdown from 30-day high: **-89.92%** [F20]; Peak-to-median daily volume ratio (lumpiness): **30.33x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (metis): **$0.002797** [F27]; Jupiter quote vs CoinGecko spot price gap: **+0.36%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0043%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** MIHAO Promoted for Solana Meme-Coin Pairing and Rewards — MIHAO is promoted as a pairing and reward token for new Solana meme-coin launches. Holders can earn rewards, and tokens for launches are locked in pools. An airdrop is also offered.
- **CoinGecko AI Insight [I02]:** Ni Hao Cat (MIHAO) Market Cap Surges After Ansem's Promotion — Following Ansem's profile picture update and promotion, the Solana-based Ni Hao Cat (MIHAO) token's market cap reportedly rose from $2 million to $13 million.
- **News:** No recent CoinGecko news articles matched this token.

## Risks and Unknowns
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko News articles found for coin_id 'ni-hao-cat-2'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.002787** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.62M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.62M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$747.39K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$233.48K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.7/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **48,841** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **25.64%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$468.60K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$206.38K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-10.46%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **63.8% (4,121 buys / 2,341 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **45.0 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.59x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **25.64%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **25.64%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.027639** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000497** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-89.92%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **30.33x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **2** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.002797** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.36%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0043%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $468,603 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 25.64% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 1079.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.59x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.7 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.36% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| mihao / SOL | pumpswap | $206.38K | $409.27K | 2026-10-25 |
| mihao / SOL | meteora | $200.87K | $229.56K | 2026-11-10 |
| mihao / SOL | meteora | $15.61K | $85.53K | 2026-11-10 |
| Ignore / mihao | pumpswap | $13.31K | $3.83K | 2026-11-15 |
| PI / mihao | pump-fun | $32.43K | $1.23K | 2026-11-03 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 16: number '2' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002787` (raw: `0.002786905977`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump` (as of `2026-12-09T16:18:51+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.62M` (raw: `2621901.68948664`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump` (as of `2026-12-09T16:18:51+00:00`)
- **[F03]** Verified market cap (USD) = `$2.62M` (raw: `2621901.68949421`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump` (as of `2026-12-09T16:18:51+00:00`)
- **[F04]** 24h DEX volume (USD) = `$747.39K` (raw: `747390.924198672`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump` (as of `2026-12-09T16:18:51+00:00`)
- **[F05]** Single-sided token reserve across pools = `$233.48K` (raw: `233478.15153312378`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump` (as of `2026-12-09T16:18:51+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.7/100` (raw: `85.7`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/info` (as of `2026-12-09T16:18:51+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/info` (as of `2026-12-09T16:18:51+00:00`)
- **[F08]** Total onchain holders = `48,841` (raw: `48841`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/info` (as of `2026-12-09T16:18:51+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `25.64%` (raw: `25.636`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/info` (as of `2026-12-09T16:18:51+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$468.60K` (raw: `468603.32`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-09T16:18:51+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$206.38K` (raw: `206382.44`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/pools` (as of `2026-12-09T16:18:51+00:00`)
- **[F12]** Primary pool 24h price change = `-10.46%` (raw: `-10.46`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/pools` (as of `2026-12-09T16:18:51+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `63.8% (4,121 buys / 2,341 sells)` (raw: `63.8`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-09T16:18:51+00:00`)
- **[F14]** Primary pool age = `45.0 days` (raw: `1079.6`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-09T16:18:51+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.59x` (raw: `1.59`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-09T16:18:51+00:00`)
- **[F16]** Top 10 holders combined share = `25.64%` (raw: `25.64`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-09T16:18:52+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `25.64%` (raw: `25.64`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-09T16:18:52+00:00`)
- **[F18]** 30-day high price = `$0.027639` (raw: `0.027638948741522167`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-09T16:18:52+00:00`)
- **[F19]** 30-day low price = `$0.000497` (raw: `0.0004972463658460121`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-09T16:18:52+00:00`)
- **[F20]** Drawdown from 30-day high = `-89.92%` (raw: `-89.92`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-09T16:18:52+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `30.33x` (raw: `30.33`) — `GET /onchain/networks/solana/tokens/4CxjZyMNoF1p6eXHXHv1TWpS2X47CuUmLwtGe18spump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-09T16:18:52+00:00`)
- **[F22]** Matched CoinGecko AI insights = `2` (raw: `2`) — `GET /insights?coin_id=ni-hao-cat-2` (as of `2026-12-09T16:18:51+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=ni-hao-cat-2` (as of `2026-12-09T16:18:51+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:18:52+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:18:52+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:18:52+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.002797` (raw: `0.002797`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-09T16:18:53+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.36%` (raw: `0.36`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-09T16:18:53+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0043%` (raw: `-0.0043`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-09T16:18:53+00:00`)
- **[I01]** CoinGecko AI Insight: MIHAO Promoted for Solana Meme-Coin Pairing and Rewards (posted `2026-11-11T15:56:05.030650Z`)
- **[I02]** CoinGecko AI Insight: Ni Hao Cat (MIHAO) Market Cap Surges After Ansem's Promotion (posted `2026-11-11T13:56:03.029867Z`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
