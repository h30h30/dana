# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-23T04:55:27+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `10/100 (LOW)` | **Execution Guard:** `CAUTION`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
**TwoStrangers (TWO)** on Solana currently trades at $0.001934 [F01] with $664.21K [F04] in 24h DEX volume across $289.55K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **10/100 (LOW) [RISK]** (Execution Guard: **CAUTION**) with 7/7 data arms active. Top 10 untagged wallets hold 21.67% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.001934** [F01]; Fully diluted valuation (FDV): **$1.85M** [F02]; Verified market cap (USD): **$1.85M** [F03]; 24h DEX volume (USD): **$664.21K** [F04]; Single-sided token reserve across pools: **$85.44K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$289.55K** [F10]; Primary pool liquidity (pumpswap): **$136.22K** [F11]; Primary pool 24h price change: **+8.73%** [F12]; Primary pool 24h buy transaction share: **56.9% (2,257 buys / 1,712 sells)** [F13]; Primary pool age: **13.7 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **2.29x** [F15].
- **Holders:** Top 10 holders combined share: **21.67%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **21.67%** [F17].
- **30-Day Price & Volume Behavior:** 15-day high price: **$0.006098** [F18]; 15-day low price: **$0.000015** [F19]; Drawdown from 15-day high: **-68.19%** [F20]; Peak-to-median daily volume ratio (lumpiness): **3.80x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (okx): **$0.001964** [F27]; Jupiter quote vs CoinGecko spot price gap: **+1.55%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0155%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insights:** None returned for this token.
- **News:** No recent CoinGecko news articles matched this token.

## Risks and Unknowns
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001934** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.85M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$1.85M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$664.21K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$85.44K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **83.4/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **11,993** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **21.67%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$289.55K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$136.22K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+8.73%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **56.9% (2,257 buys / 1,712 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **13.7 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.29x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **21.67%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **21.67%** | Calculated |
| `[F18]` | ohlcv | 15-day high price | **$0.006098** | Calculated |
| `[F19]` | ohlcv | 15-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 15-day high | **-68.19%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.80x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (okx) | **$0.001964** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.55%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0155%** | Direct API |

## 2. Rule-Based Risk Card — 10/100 (LOW) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $289,546 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 21.67% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 328.8h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.29x | > 15.0x | +0 |
| low_gt_score | **PASS** | 83.4 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +1.55% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $136.22K | $299.04K | 2026-12-09 |
| TWO / SOL | meteora | $104.50K | $91.31K | 2026-12-09 |
| TWO / SOL | meteora | $46.49K | $193.78K | 2026-12-11 |
| TWO / SOL | orca | $99.00 | $71.28K | 2026-12-09 |
| TWO / SOL | meteora-dlmm-pro | $2.24K | $2.87K | 2026-12-12 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 5: claimed '13', does not match cited source(s): [F04]=$664.21K, [F10]=$289.55K, [F15]=2.29x.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 2 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 5: claimed '13', does not match cited source(s): [F04]=$664.21K, [F10]=$289.55K, [F15]=2.29x.
-   -> UNGROUNDED_NUMBER: Line 15: number '0' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001934` (raw: `0.001933702726`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T04:55:27+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.85M` (raw: `1854277.65866362`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T04:55:27+00:00`)
- **[F03]** Verified market cap (USD) = `$1.85M` (raw: `1854277.65866362`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T04:55:27+00:00`)
- **[F04]** 24h DEX volume (USD) = `$664.21K` (raw: `664210.022883647`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T04:55:27+00:00`)
- **[F05]** Single-sided token reserve across pools = `$85.44K` (raw: `85438.48238339767`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T04:55:27+00:00`)
- **[F06]** GeckoTerminal (GT) score = `83.4/100` (raw: `83.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-23T04:55:27+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-23T04:55:27+00:00`)
- **[F08]** Total onchain holders = `11,993` (raw: `11993`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-23T04:55:27+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `21.67%` (raw: `21.6729`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-23T04:55:27+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$289.55K` (raw: `289545.77`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-23T04:55:27+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$136.22K` (raw: `136217.01`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-23T04:55:27+00:00`)
- **[F12]** Primary pool 24h price change = `+8.73%` (raw: `8.73`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-23T04:55:27+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `56.9% (2,257 buys / 1,712 sells)` (raw: `56.9`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-23T04:55:27+00:00`)
- **[F14]** Primary pool age = `13.7 days` (raw: `328.8`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-23T04:55:27+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.29x` (raw: `2.29`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-23T04:55:27+00:00`)
- **[F16]** Top 10 holders combined share = `21.67%` (raw: `21.67`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-23T04:55:28+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `21.67%` (raw: `21.67`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-23T04:55:28+00:00`)
- **[F18]** 15-day high price = `$0.006098` (raw: `0.006098022035657781`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-23T04:55:28+00:00`)
- **[F19]** 15-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-23T04:55:28+00:00`)
- **[F20]** Drawdown from 15-day high = `-68.19%` (raw: `-68.19`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-23T04:55:28+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.80x` (raw: `3.8`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-23T04:55:28+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-23T04:55:27+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-23T04:55:27+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:55:28+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:55:28+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:55:28+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (okx) = `$0.001964` (raw: `0.001964`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-23T04:55:28+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.55%` (raw: `1.55`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-23T04:55:28+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0155%` (raw: `-0.0155`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-23T04:55:28+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
