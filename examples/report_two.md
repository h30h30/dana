# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-16T05:37:07+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
**TwoStrangers (TWO)** on Solana currently trades at $0.004545 [F01] with $4.70M [F04] in 24h DEX volume across $549.00K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 17.00% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.004545** [F01]; Fully diluted valuation (FDV): **$4.36M** [F02]; Verified market cap (USD): **$4.36M** [F03]; 24h DEX volume (USD): **$4.70M** [F04]; Single-sided token reserve across pools: **$133.82K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$549.00K** [F10]; Primary pool liquidity (pumpswap): **$194.72K** [F11]; Primary pool 24h price change: **+44.46%** [F12]; Primary pool 24h buy transaction share: **54.4% (22,206 buys / 18,651 sells)** [F13]; Primary pool age: **6.7 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **8.55x** [F15].
- **Holders:** Top 10 holders combined share: **17.00%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **17.00%** [F17].
- **30-Day Price & Volume Behavior:** 8-day high price: **$0.006098** [F18]; 8-day low price: **$0.000015** [F19]; Drawdown from 8-day high: **-25.47%** [F20]; Peak-to-median daily volume ratio (lumpiness): **1.73x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (metis): **$0.004594** [F27]; Jupiter quote vs CoinGecko spot price gap: **+1.07%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0109%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insights:** None returned for this token.
- **News:** No recent CoinGecko news articles matched this token.

## Risks and Unknowns
- Token includes bonding-curve launchpad metadata (graduated=True).
- Filtered 1 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.004545** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$4.36M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$4.36M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$4.70M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$133.82K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.1/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **13,831** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **17.00%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$549.00K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$194.72K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+44.46%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **54.4% (22,206 buys / 18,651 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **6.7 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **8.55x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **17.00%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **17.00%** | Calculated |
| `[F18]` | ohlcv | 8-day high price | **$0.006098** | Calculated |
| `[F19]` | ohlcv | 8-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 8-day high | **-25.47%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1.73x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.004594** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.07%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0109%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $548,998 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 17.00% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 161.4h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 8.55x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.1 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.07% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $194.72K | $2.83M | 2026-12-09 |
| TWO / SOL | meteora | $272.32K | $823.84K | 2026-12-09 |
| TWO / SOL | meteora | $65.62K | $427.25K | 2026-12-11 |
| TWO / USDC | meteora-dlmm-pro | $11.83K | $159.47K | 2026-12-14 |
| TWO / SOL | meteora-dlmm-pro | $4.51K | $89.39K | 2026-12-12 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> VALUE_MISMATCH: Line 5: claimed '6', does not match cited source(s): [F04]=$4.70M, [F10]=$549.00K, [F11]=$194.72K.
-   -> UNGROUNDED_NUMBER: Line 15: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 15: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 3 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 5: claimed '6', does not match cited source(s): [F04]=$4.70M, [F10]=$549.00K, [F11]=$194.72K.
-   -> UNGROUNDED_NUMBER: Line 15: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 15: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.004545` (raw: `0.00454507966`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-16T05:37:07+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$4.36M` (raw: `4358430.88170252`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-16T05:37:07+00:00`)
- **[F03]** Verified market cap (USD) = `$4.36M` (raw: `4358430.88170278`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-16T05:37:07+00:00`)
- **[F04]** 24h DEX volume (USD) = `$4.70M` (raw: `4695997.48382193`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-16T05:37:07+00:00`)
- **[F05]** Single-sided token reserve across pools = `$133.82K` (raw: `133823.8146848805`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-16T05:37:07+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.1/100` (raw: `89.1`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-16T05:37:08+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-16T05:37:08+00:00`)
- **[F08]** Total onchain holders = `13,831` (raw: `13831`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-16T05:37:08+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `17.00%` (raw: `17.0011`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-16T05:37:08+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$549.00K` (raw: `548998.42`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-16T05:37:08+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$194.72K` (raw: `194719.65`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-16T05:37:08+00:00`)
- **[F12]** Primary pool 24h price change = `+44.46%` (raw: `44.46`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-16T05:37:08+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `54.4% (22,206 buys / 18,651 sells)` (raw: `54.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-16T05:37:08+00:00`)
- **[F14]** Primary pool age = `6.7 days` (raw: `161.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-16T05:37:08+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `8.55x` (raw: `8.55`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-16T05:37:07+00:00`)
- **[F16]** Top 10 holders combined share = `17.00%` (raw: `17.0`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-16T05:37:08+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `17.00%` (raw: `17.0`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-16T05:37:08+00:00`)
- **[F18]** 8-day high price = `$0.006098` (raw: `0.006098022035657781`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-16T05:37:08+00:00`)
- **[F19]** 8-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-16T05:37:08+00:00`)
- **[F20]** Drawdown from 8-day high = `-25.47%` (raw: `-25.47`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-16T05:37:08+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `1.73x` (raw: `1.73`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-16T05:37:08+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-16T05:37:07+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-16T05:37:07+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:37:08+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:37:08+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:37:08+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.004594` (raw: `0.004594`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-16T05:37:09+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.07%` (raw: `1.07`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-16T05:37:09+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0109%` (raw: `-0.0109`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-16T05:37:09+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
