# Dana Research Memo: DeadManRolln (DMR) on Solana

> **As of:** `2026-12-16T05:38:00+00:00` | **Mint:** `63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump` | **Arms Active:** `6/7` | **Risk:** `55/100 (HIGH)` | **Execution Guard:** `BLOCK`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: BLOCKED** — Elevated deterministic risk score. Swap action suppressed.

## Bottom line
**DeadManRolln (DMR)** on Solana currently trades at $0.001061 [F01] with $8.11M [F03] in 24h DEX volume across $153.91K [F09] of top-pool liquidity. Dana's deterministic risk engine scores this token **55/100 (HIGH) [RISK]** (Execution Guard: **BLOCK**) with 6/7 data arms active. Top 10 untagged wallets hold 18.46% [F16] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.001061** [F01]; Fully diluted valuation (FDV): **$1.06M** [F02]; 24h DEX volume (USD): **$8.11M** [F03]; Single-sided token reserve across pools: **$54.12K** [F04].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$153.91K** [F09]; Primary pool liquidity (pumpswap): **$77.96K** [F10]; Primary pool 24h price change: **+4486.14%** [F11]; Primary pool 24h buy transaction share: **56.6% (62,894 buys / 48,213 sells)** [F12]; Primary pool age: **10.5 hours** [F13]; 24h Volume / Top-5 Liquidity ratio: **52.67x** [F14].
- **Holders:** Top 10 holders combined share: **18.46%** [F15]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **18.46%** [F16].
- **30-Day Price & Volume Behavior:** 2-day high price: **$0.002140** [F17]; 2-day low price: **$0.000016** [F18]; Drawdown from 2-day high: **-50.42%** [F19]; Peak-to-median daily volume ratio (lumpiness): **1.75x** [F20].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F21]; On-chain mintAuthority status: **Revoked (null)** [F22]; On-chain freezeAuthority status: **Revoked (null)** [F23]; Jupiter executable price for $1,000 USDC buy (metis): **$0.001078** [F24]; Jupiter quote vs CoinGecko spot price gap: **+1.61%** [F25]; Jupiter reported price impact ($1,000 buy): **-0.0254%** [F26].

## Context & Recent Signals
- **CoinGecko AI Insights:** None returned for this token.
- **News:** No recent CoinGecko news articles matched this token.

## Risks and Unknowns
- CoinGecko verified market cap is null/unverified; FDV is shown separately and not substituted.
- Token includes bonding-curve launchpad metadata (graduated=True).
- Filtered 2 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- Token has no linked coingecko_coin_id; Coin Insights and News arms were skipped.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001061** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.06M** | Direct API |
| `[F03]` | market | 24h DEX volume (USD) | **$8.11M** | Direct API |
| `[F04]` | market | Single-sided token reserve across pools | **$54.12K** | Direct API |
| `[F05]` | metadata | GeckoTerminal (GT) score | **76.6/100** | Direct API |
| `[F06]` | metadata | GT verified metadata | **No** | Direct API |
| `[F07]` | metadata | Total onchain holders | **7,221** | Direct API |
| `[F08]` | metadata | Top 10 holders share (all wallet types) | **18.46%** | Direct API |
| `[F09]` | liquidity | Top 5 pools combined liquidity | **$153.91K** | Calculated |
| `[F10]` | liquidity | Primary pool liquidity (pumpswap) | **$77.96K** | Direct API |
| `[F11]` | liquidity | Primary pool 24h price change | **+4486.14%** | Direct API |
| `[F12]` | liquidity | Primary pool 24h buy transaction share | **56.6% (62,894 buys / 48,213 sells)** | Calculated |
| `[F13]` | liquidity | Primary pool age | **10.5 hours** | Calculated |
| `[F14]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **52.67x** | Calculated |
| `[F15]` | holders | Top 10 holders combined share | **18.46%** | Calculated |
| `[F16]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **18.46%** | Calculated |
| `[F17]` | ohlcv | 2-day high price | **$0.002140** | Calculated |
| `[F18]` | ohlcv | 2-day low price | **$0.000016** | Calculated |
| `[F19]` | ohlcv | Drawdown from 2-day high | **-50.42%** | Calculated |
| `[F20]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1.75x** | Calculated |
| `[F21]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F22]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F23]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F24]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.001078** | Calculated |
| `[F25]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.61%** | Calculated |
| `[F26]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0254%** | Direct API |

## 2. Rule-Based Risk Card — 55/100 (HIGH) | Guard: BLOCK

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $153,910 | < $250,000 | +15 |
| holder_concentration | **PASS** | 18.46% | <= 30.0% | +0 |
| young_top_pool | **TRIGGERED** | 10.5h | < 72.0h | +15 |
| abnormal_vol_liq_ratio | **TRIGGERED** | 52.67x | > 15.0x | +10 |
| low_gt_score | **PASS** | 76.6 | < 50.0 | +0 |
| unverified_market_cap | **TRIGGERED** | null | verified required | +5 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +1.61% (impact -0.03%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| DMR / SOL | pumpswap | $77.96K | $5.69M | 2026-12-15 |
| DMR / SOL | meteora | $64.74K | $1.59M | 2026-12-15 |
| DMR / USDC | meteora-dlmm-pro | $6.46K | $78.80K | 2026-12-15 |
| DMR / SOL | meteora-dlmm-pro | $2.69K | $188.27K | 2026-12-15 |
| VADER / DMR | pump-fun | $2.06K | $43.96K | 2026-12-15 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> INSUFFICIENT_GROUNDING: Draft verified only 2 numeric fact(s); at least 5 required.
- Repair attempt 2 still had 3 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 3: claimed '10', does not match cited source(s): [F13]=10.5 hours.
-   -> VALUE_MISMATCH: Line 7: claimed '10', does not match cited source(s): [F13]=10.5 hours.
-   -> UNGROUNDED_NUMBER: Line 21: number '$153,910' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001061` (raw: `0.001060850621`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump` (as of `2026-12-16T05:38:00+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.06M` (raw: `1060850.62088964`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump` (as of `2026-12-16T05:38:00+00:00`)
- **[F03]** 24h DEX volume (USD) = `$8.11M` (raw: `8106292.26932474`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump` (as of `2026-12-16T05:38:00+00:00`)
- **[F04]** Single-sided token reserve across pools = `$54.12K` (raw: `54115.11036706761`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump` (as of `2026-12-16T05:38:00+00:00`)
- **[F05]** GeckoTerminal (GT) score = `76.6/100` (raw: `76.6`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/info` (as of `2026-12-16T05:38:01+00:00`)
- **[F06]** GT verified metadata = `No` (raw: `False`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/info` (as of `2026-12-16T05:38:01+00:00`)
- **[F07]** Total onchain holders = `7,221` (raw: `7221`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/info` (as of `2026-12-16T05:38:01+00:00`)
- **[F08]** Top 10 holders share (all wallet types) = `18.46%` (raw: `18.4558`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/info` (as of `2026-12-16T05:38:01+00:00`)
- **[F09]** Top 5 pools combined liquidity = `$153.91K` (raw: `153909.99`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-16T05:38:01+00:00`)
- **[F10]** Primary pool liquidity (pumpswap) = `$77.96K` (raw: `77957.2`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/pools` (as of `2026-12-16T05:38:01+00:00`)
- **[F11]** Primary pool 24h price change = `+4486.14%` (raw: `4486.14`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/pools` (as of `2026-12-16T05:38:01+00:00`)
- **[F12]** Primary pool 24h buy transaction share = `56.6% (62,894 buys / 48,213 sells)` (raw: `56.6`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-16T05:38:01+00:00`)
- **[F13]** Primary pool age = `10.5 hours` (raw: `10.5`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-16T05:38:01+00:00`)
- **[F14]** 24h Volume / Top-5 Liquidity ratio = `52.67x` (raw: `52.67`) — `Calculated from F09 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-16T05:38:00+00:00`)
- **[F15]** Top 10 holders combined share = `18.46%` (raw: `18.46`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-16T05:38:01+00:00`)
- **[F16]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `18.46%` (raw: `18.46`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-16T05:38:01+00:00`)
- **[F17]** 2-day high price = `$0.002140` (raw: `0.0021395168101257887`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-16T05:38:01+00:00`)
- **[F18]** 2-day low price = `$0.000016` (raw: `1.618575123465045e-05`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-16T05:38:01+00:00`)
- **[F19]** Drawdown from 2-day high = `-50.42%` (raw: `-50.42`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-16T05:38:01+00:00`)
- **[F20]** Peak-to-median daily volume ratio (lumpiness) = `1.75x` (raw: `1.75`) — `GET /onchain/networks/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-16T05:38:01+00:00`)
- **[F21]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:38:01+00:00`)
- **[F22]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:38:01+00:00`)
- **[F23]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:38:01+00:00`)
- **[F24]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.001078` (raw: `0.001078`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-16T05:38:01+00:00`)
- **[F25]** Jupiter quote vs CoinGecko spot price gap = `+1.61%` (raw: `1.61`) — `Calculated from F24 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-16T05:38:01+00:00`)
- **[F26]** Jupiter reported price impact ($1,000 buy) = `-0.0254%` (raw: `-0.0254`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-16T05:38:01+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
