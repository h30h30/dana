# Dana Research Memo: Claudeligula (CALYPSO) on Solana

> **As of:** `2026-12-13T11:49:38+00:00` | **Mint:** `HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` | **Arms Active:** `6/7` | **Risk:** `55/100 (HIGH)` | **Execution Guard:** `BLOCK`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: BLOCKED** — Elevated deterministic risk score. Swap action suppressed.

## Bottom line
**Claudeligula (CALYPSO)** on Solana currently trades at $0.001220 [F01] with $2.97M [F03] in 24h DEX volume across $195.59K [F09] of top-pool liquidity. Dana's deterministic risk engine scores this token **55/100 (HIGH) [RISK]** (Execution Guard: **BLOCK**) with 6/7 data arms active. Top 10 untagged wallets hold 19.45% [F16] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.001220** [F01]; Fully diluted valuation (FDV): **$1.20M** [F02]; 24h DEX volume (USD): **$2.97M** [F03]; Single-sided token reserve across pools: **$77.05K** [F04].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$195.59K** [F09]; Primary pool liquidity (pumpswap): **$117.03K** [F10]; Primary pool 24h price change: **-18.08%** [F11]; Primary pool 24h buy transaction share: **52.3% (12,849 buys / 11,723 sells)** [F12]; Primary pool age: **39.7 hours** [F13]; 24h Volume / Top-5 Liquidity ratio: **15.17x** [F14].
- **Holders:** Top 10 holders combined share: **19.45%** [F15]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **19.45%** [F16].
- **30-Day Price & Volume Behavior:** 3-day high price: **$0.002191** [F17]; 3-day low price: **$0.000039** [F18]; Drawdown from 3-day high: **-44.62%** [F19]; Peak-to-median daily volume ratio (lumpiness): **1.41x** [F20].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F21]; On-chain mintAuthority status: **Revoked (null)** [F22]; On-chain freezeAuthority status: **Revoked (null)** [F23]; Jupiter executable price for $1,000 USDC buy (okx): **$0.001241** [F24]; Jupiter quote vs CoinGecko spot price gap: **+1.71%** [F25]; Jupiter reported price impact ($1,000 buy): **-0.0262%** [F26].

## Context & Recent Signals
- **CoinGecko AI Insights:** None returned for this token.
- **News:** No recent CoinGecko news articles matched this token.

## Risks and Unknowns
- CoinGecko verified market cap is null/unverified; FDV is shown separately and not substituted.
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- Token has no linked coingecko_coin_id; Coin Insights and News arms were skipped.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001220** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.20M** | Direct API |
| `[F03]` | market | 24h DEX volume (USD) | **$2.97M** | Direct API |
| `[F04]` | market | Single-sided token reserve across pools | **$77.05K** | Direct API |
| `[F05]` | metadata | GeckoTerminal (GT) score | **80.3/100** | Direct API |
| `[F06]` | metadata | GT verified metadata | **No** | Direct API |
| `[F07]` | metadata | Total onchain holders | **4,657** | Direct API |
| `[F08]` | metadata | Top 10 holders share (all wallet types) | **19.45%** | Direct API |
| `[F09]` | liquidity | Top 5 pools combined liquidity | **$195.59K** | Calculated |
| `[F10]` | liquidity | Primary pool liquidity (pumpswap) | **$117.03K** | Direct API |
| `[F11]` | liquidity | Primary pool 24h price change | **-18.08%** | Direct API |
| `[F12]` | liquidity | Primary pool 24h buy transaction share | **52.3% (12,849 buys / 11,723 sells)** | Calculated |
| `[F13]` | liquidity | Primary pool age | **39.7 hours** | Calculated |
| `[F14]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **15.17x** | Calculated |
| `[F15]` | holders | Top 10 holders combined share | **19.45%** | Calculated |
| `[F16]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **19.45%** | Calculated |
| `[F17]` | ohlcv | 3-day high price | **$0.002191** | Calculated |
| `[F18]` | ohlcv | 3-day low price | **$0.000039** | Calculated |
| `[F19]` | ohlcv | Drawdown from 3-day high | **-44.62%** | Calculated |
| `[F20]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1.41x** | Calculated |
| `[F21]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F22]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F23]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F24]` | solana | Jupiter executable price for $1,000 USDC buy (okx) | **$0.001241** | Calculated |
| `[F25]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.71%** | Calculated |
| `[F26]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0262%** | Direct API |

## 2. Rule-Based Risk Card — 55/100 (HIGH) | Guard: BLOCK

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $195,587 | < $250,000 | +15 |
| holder_concentration | **PASS** | 19.45% | <= 30.0% | +0 |
| young_top_pool | **TRIGGERED** | 39.7h | < 72.0h | +15 |
| abnormal_vol_liq_ratio | **TRIGGERED** | 15.17x | > 15.0x | +10 |
| low_gt_score | **PASS** | 80.3 | < 50.0 | +0 |
| unverified_market_cap | **TRIGGERED** | null | verified required | +5 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +1.71% (impact -0.03%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| CALYPSO / ANT | pumpswap | $117.03K | $2.12M | 2026-12-11 |
| CALYPSO / SOL | meteora | $52.61K | $384.74K | 2026-12-11 |
| CALYPSO / SOL | meteora | $22.13K | $258.55K | 2026-12-11 |
| CALYPSO / SOL | meteora-dlmm-pro | $2.89K | $62.30K | 2026-12-11 |
| CALYPSO / USDC | meteora | $919.14 | $66.10K | 2026-12-12 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 2: claimed '2.0', does not match cited source(s): [RISK]=55/100.
- Repair warning: gemini:gemini-3.6-flash -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001220` (raw: `0.001220312132`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` (as of `2026-12-13T11:49:38+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.20M` (raw: `1199818.1404258`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` (as of `2026-12-13T11:49:38+00:00`)
- **[F03]** 24h DEX volume (USD) = `$2.97M` (raw: `2966899.45911762`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` (as of `2026-12-13T11:49:38+00:00`)
- **[F04]** Single-sided token reserve across pools = `$77.05K` (raw: `77052.12113976956`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` (as of `2026-12-13T11:49:38+00:00`)
- **[F05]** GeckoTerminal (GT) score = `80.3/100` (raw: `80.3`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/info` (as of `2026-12-13T11:49:38+00:00`)
- **[F06]** GT verified metadata = `No` (raw: `False`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/info` (as of `2026-12-13T11:49:38+00:00`)
- **[F07]** Total onchain holders = `4,657` (raw: `4657`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/info` (as of `2026-12-13T11:49:38+00:00`)
- **[F08]** Top 10 holders share (all wallet types) = `19.45%` (raw: `19.4538`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/info` (as of `2026-12-13T11:49:38+00:00`)
- **[F09]** Top 5 pools combined liquidity = `$195.59K` (raw: `195587.37`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-13T11:49:38+00:00`)
- **[F10]** Primary pool liquidity (pumpswap) = `$117.03K` (raw: `117034.01`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` (as of `2026-12-13T11:49:38+00:00`)
- **[F11]** Primary pool 24h price change = `-18.08%` (raw: `-18.08`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` (as of `2026-12-13T11:49:38+00:00`)
- **[F12]** Primary pool 24h buy transaction share = `52.3% (12,849 buys / 11,723 sells)` (raw: `52.3`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-13T11:49:38+00:00`)
- **[F13]** Primary pool age = `39.7 hours` (raw: `39.7`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-13T11:49:38+00:00`)
- **[F14]** 24h Volume / Top-5 Liquidity ratio = `15.17x` (raw: `15.17`) — `Calculated from F09 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-13T11:49:38+00:00`)
- **[F15]** Top 10 holders combined share = `19.45%` (raw: `19.45`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-13T11:49:39+00:00`)
- **[F16]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `19.45%` (raw: `19.45`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-13T11:49:39+00:00`)
- **[F17]** 3-day high price = `$0.002191` (raw: `0.002191232295165299`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-13T11:49:39+00:00`)
- **[F18]** 3-day low price = `$0.000039` (raw: `3.936822125563448e-05`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-13T11:49:39+00:00`)
- **[F19]** Drawdown from 3-day high = `-44.62%` (raw: `-44.62`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-13T11:49:39+00:00`)
- **[F20]** Peak-to-median daily volume ratio (lumpiness) = `1.41x` (raw: `1.41`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-13T11:49:39+00:00`)
- **[F21]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:49:39+00:00`)
- **[F22]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:49:39+00:00`)
- **[F23]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:49:39+00:00`)
- **[F24]** Jupiter executable price for $1,000 USDC buy (okx) = `$0.001241` (raw: `0.001241`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-13T11:49:39+00:00`)
- **[F25]** Jupiter quote vs CoinGecko spot price gap = `+1.71%` (raw: `1.71`) — `Calculated from F24 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-13T11:49:39+00:00`)
- **[F26]** Jupiter reported price impact ($1,000 buy) = `-0.0262%` (raw: `-0.0262`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-13T11:49:39+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
