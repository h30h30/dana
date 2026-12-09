# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-09T16:17:07+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $62.5658 [F07] with $2.17B [F08] in 24h DEX volume across $22.09M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.57% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$62.5658** [F07]; WSOL onchain 24h DEX volume (USD): **$2.17B** [F08]; WSOL onchain Single-sided token reserve across pools: **$16.06B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$22.09M** [F14]; Primary pool liquidity (orca): **$14.91M** [F15]; Primary pool 24h price change: **+5.93%** [F16]; Primary pool 24h buy transaction share: **43.7% (33,314 buys / 42,875 sells)** [F17]; Primary pool age: **222.7 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **98.33x** [F19].
- **Holders:** Top 10 holders combined share: **59.57%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.57%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$86.6039** [F22]; 30-day Native SOL low close: **$56.5745** [F23]; Drawdown from 30-day high: **-31.08%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.42x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$62.4225** [F31]; Jupiter quote vs CoinGecko spot price gap: **-0.08%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0003%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** SOL Spot Price Briefly Diverges on Hyperliquid Exchange — SOL spot on Hyperliquid briefly reached $71, creating a 14.8% divergence from its perp price near $62. About 78,900 SOL traded above a 1% premium.
- **CoinGecko AI Insight [I02]:** Solana Establishes Post-Quantum Working Group with Industry Leaders — Solana formed a post-quantum working group with over 60 participants, including Google Cloud and Mastercard, to address quantum risks, targeting 2027 mainnet quantum resistance.
- **CoinGecko AI Insight [I03]:** Solana Foundation Joins FASE Foundation as Founding Partner — The Solana Foundation has officially become a founding partner of the FASE Foundation. This collaboration highlights Solana's engagement in broader industry initiatives.
- **News [N01] (COINTURK NEWS):** Megaport confirms server breach at Latitude.sh, 100 Solana validators affected
- **News [N02] (Crypto.news):** Solana bounces from $52. What stands in the way of $65?
- **News [N03] (Crypto.news):** Solana bounces from $52, what stands in the way of $65?

## Risks and Unknowns
- Filtered 12 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$62.4700** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$37.10B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$39.91B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$3.29B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **593.87M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-78.70%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$62.5658** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$2.17B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$16.06B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **4,371,520** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.57%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$22.09M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.91M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+5.93%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **43.7% (33,314 buys / 42,875 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **222.7 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **98.33x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.57%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.57%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$86.6039** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$56.5745** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-31.08%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.42x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$62.4225** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.08%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $22,088,850 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.57% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5344.3h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 98.33x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.08% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.91M | $74.19M | 2026-05-01 |
| SOL / USDC | meteora | $2.55M | $28.19M | 2026-05-01 |
| GTA 7 VII / SOL | pumpswap | $138.69K | $18.60M | 2026-12-09 |
| STRN / SOL | pumpswap | $4.33M | $15.44M | 2026-12-08 |
| ACR / SOL | pumpswap | $163.29K | $15.17M | 2026-12-09 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> INCOMPLETE_OUTPUT: Draft is too short (40 chars; minimum 300 required).
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> INSUFFICIENT_GROUNDING: Draft verified only 0 numeric fact(s); at least 5 required.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 10: claimed '$12.2M', does not match cited source(s): [F26]=5, [F27]=5, [I01]=context_item.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$62.4700` (raw: `62.47`) — `GET /coins/solana` (as of `2026-12-09T16:17:07+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$37.10B` (raw: `37096694818.0`) — `GET /coins/solana` (as of `2026-12-09T16:17:07+00:00`)
- **[F03]** Native SOL FDV (USD) = `$39.91B` (raw: `39913085640.0`) — `GET /coins/solana` (as of `2026-12-09T16:17:07+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$3.29B` (raw: `3289833903.0`) — `GET /coins/solana` (as of `2026-12-09T16:17:07+00:00`)
- **[F05]** Native SOL circulating supply = `593.87M SOL` (raw: `593866041.49`) — `GET /coins/solana` (as of `2026-12-09T16:17:07+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-78.70%` (raw: `-78.7`) — `GET /coins/solana` (as of `2026-12-09T16:17:07+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$62.5658` (raw: `62.5657878735`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-09T16:17:08+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$2.17B` (raw: `2172053014.13039`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-09T16:17:08+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$16.06B` (raw: `16061149327.68845`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-09T16:17:08+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-09T16:17:08+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-09T16:17:08+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `4,371,520` (raw: `4371520`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-09T16:17:08+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.57%` (raw: `59.5693`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-09T16:17:08+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$22.09M` (raw: `22088849.63`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-09T16:17:08+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.91M` (raw: `14905751.96`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-09T16:17:08+00:00`)
- **[F16]** Primary pool 24h price change = `+5.93%` (raw: `5.93`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-09T16:17:08+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `43.7% (33,314 buys / 42,875 sells)` (raw: `43.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-09T16:17:08+00:00`)
- **[F18]** Primary pool age = `222.7 days` (raw: `5344.3`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-09T16:17:08+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `98.33x` (raw: `98.33`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-09T16:17:07+00:00`)
- **[F20]** Top 10 holders combined share = `59.57%` (raw: `59.57`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-09T16:17:08+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.57%` (raw: `59.57`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-09T16:17:08+00:00`)
- **[F22]** 30-day Native SOL high close = `$86.6039` (raw: `86.60389333544822`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-09T16:17:08+00:00`)
- **[F23]** 30-day Native SOL low close = `$56.5745` (raw: `56.5745236876818`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-09T16:17:08+00:00`)
- **[F24]** Drawdown from 30-day high = `-31.08%` (raw: `-31.08`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-09T16:17:08+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.42x` (raw: `3.42`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-09T16:17:08+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-09T16:17:07+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-09T16:17:07+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:17:09+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:17:09+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T16:17:09+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$62.4225` (raw: `62.422537`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-09T16:17:09+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.08%` (raw: `-0.08`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-09T16:17:09+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-09T16:17:09+00:00`)
- **[I01]** CoinGecko AI Insight: SOL Spot Price Briefly Diverges on Hyperliquid Exchange (posted `2026-12-09T15:57:10.650240Z`)
- **[I02]** CoinGecko AI Insight: Solana Establishes Post-Quantum Working Group with Industry Leaders (posted `2026-12-09T15:57:10.621897Z`)
- **[I03]** CoinGecko AI Insight: Solana Foundation Joins FASE Foundation as Founding Partner (posted `2026-12-09T11:56:15.126965Z`)
- **[I04]** CoinGecko AI Insight: Solana-Based Proto Raises $5M for Leveraged Prediction Markets (posted `2026-12-09T09:56:00.776039Z`)
- **[I05]** CoinGecko AI Insight: US SOL Spot ETFs Record $12.2 Million Net Outflow (posted `2026-12-09T05:56:15.671198Z`)
- **[N01]** News (COINTURK NEWS): Megaport confirms server breach at Latitude.sh, 100 Solana validators affected — https://en.coin-turk.com/megaport-confirms-server-breach-at-latitude-sh-100-solana-validators-affected/?utm_source=rss&utm_medium=rss&utm_campaign=megaport-confirms-server-breach-at-latitude-sh-100-solana-validators-affected
- **[N02]** News (Crypto.news): Solana bounces from $52. What stands in the way of $65? — https://crypto.news/solana-price-rebound-december-9/
- **[N03]** News (Crypto.news): Solana bounces from $52, what stands in the way of $65? — https://crypto.news/solana-price-rebound-december-9/
- **[N04]** News (BSC News): Solana (SOL) Post-Quantum Working Group Adds Coinbase Among 62 Members — https://bsc.news/news/solana-sol-post-quantum-working-group-coinbase?utm_source=coingecko&utm_medium=feed
- **[N05]** News (Crypto Briefing): Solana launches post-quantum working group, sets 2027 mainnet deadlines — https://cryptobriefing.com/solana-post-quantum-asset-security-2027/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
