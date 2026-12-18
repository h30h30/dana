# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-18T17:27:44+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
**TwoStrangers (TWO)** on Solana currently trades at $0.002537 [F01] with $1.41M [F04] in 24h DEX volume across $350.12K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 18.44% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.002537** [F01]; Fully diluted valuation (FDV): **$2.43M** [F02]; Verified market cap (USD): **$2.43M** [F03]; 24h DEX volume (USD): **$1.41M** [F04]; Single-sided token reserve across pools: **$101.68K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$350.12K** [F10]; Primary pool liquidity (pumpswap): **$149.04K** [F11]; Primary pool 24h price change: **+11.51%** [F12]; Primary pool 24h buy transaction share: **53.8% (4,753 buys / 4,075 sells)** [F13]; Primary pool age: **9.2 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **4.02x** [F15].
- **Holders:** Top 10 holders combined share: **18.44%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **18.44%** [F17].
- **30-Day Price & Volume Behavior:** 10-day high price: **$0.006098** [F18]; 10-day low price: **$0.000015** [F19]; Drawdown from 10-day high: **-58.39%** [F20]; Peak-to-median daily volume ratio (lumpiness): **1.96x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (metis): **$0.002573** [F27]; Jupiter quote vs CoinGecko spot price gap: **+1.41%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0196%** [F29].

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
| `[F01]` | market | Spot price (USD) | **$0.002537** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.43M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.43M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.41M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$101.68K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.1/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **12,832** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **18.44%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$350.12K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$149.04K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+11.51%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **53.8% (4,753 buys / 4,075 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **9.2 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **4.02x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **18.44%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **18.44%** | Calculated |
| `[F18]` | ohlcv | 10-day high price | **$0.006098** | Calculated |
| `[F19]` | ohlcv | 10-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 10-day high | **-58.39%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1.96x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.002573** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.41%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0196%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $350,121 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 18.44% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 221.3h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 4.02x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.1 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.41% (impact -0.02%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $149.04K | $646.85K | 2026-12-09 |
| TWO / SOL | meteora | $135.22K | $261.81K | 2026-12-09 |
| TWO / SOL | meteora | $55.94K | $308.24K | 2026-12-11 |
| TWO / USDC | meteora-dlmm-pro | $7.85K | $36.61K | 2026-12-14 |
| TWO / SOL | meteora | $2.07K | $11.36K | 2026-12-15 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 12: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 12: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002537` (raw: `0.002537223328`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-18T17:27:44+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.43M` (raw: `2433022.95327742`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-18T17:27:44+00:00`)
- **[F03]** Verified market cap (USD) = `$2.43M` (raw: `2433022.98722153`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-18T17:27:44+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.41M` (raw: `1405819.03366423`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-18T17:27:44+00:00`)
- **[F05]** Single-sided token reserve across pools = `$101.68K` (raw: `101675.94050259044`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-18T17:27:44+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.1/100` (raw: `89.1`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-18T17:27:44+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-18T17:27:44+00:00`)
- **[F08]** Total onchain holders = `12,832` (raw: `12832`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-18T17:27:44+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `18.44%` (raw: `18.4363`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-18T17:27:44+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$350.12K` (raw: `350121.14`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-18T17:27:44+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$149.04K` (raw: `149044.01`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-18T17:27:44+00:00`)
- **[F12]** Primary pool 24h price change = `+11.51%` (raw: `11.51`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-18T17:27:44+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `53.8% (4,753 buys / 4,075 sells)` (raw: `53.8`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-18T17:27:44+00:00`)
- **[F14]** Primary pool age = `9.2 days` (raw: `221.3`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-18T17:27:44+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `4.02x` (raw: `4.02`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-18T17:27:44+00:00`)
- **[F16]** Top 10 holders combined share = `18.44%` (raw: `18.44`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-18T17:27:44+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `18.44%` (raw: `18.44`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-18T17:27:44+00:00`)
- **[F18]** 10-day high price = `$0.006098` (raw: `0.006098022035657781`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-18T17:27:44+00:00`)
- **[F19]** 10-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-18T17:27:44+00:00`)
- **[F20]** Drawdown from 10-day high = `-58.39%` (raw: `-58.39`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-18T17:27:44+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `1.96x` (raw: `1.96`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-18T17:27:44+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-18T17:27:44+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-18T17:27:44+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:27:45+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:27:45+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:27:45+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.002573` (raw: `0.002573`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-18T17:27:45+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.41%` (raw: `1.41`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-18T17:27:45+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0196%` (raw: `-0.0196`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-18T17:27:45+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
