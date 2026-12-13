# Dana Research Memo: パンチ (Punch) on Solana

> **As of:** `2026-12-13T11:49:53+00:00` | **Mint:** `NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump)

## Bottom line
**パンチ (Punch)** on Solana currently trades at $0.001636 [F01] with $2.57M [F04] in 24h DEX volume across $420.93K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 20.34% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.001636** [F01]; Fully diluted valuation (FDV): **$1.64M** [F02]; Verified market cap (USD): **$1.64M** [F03]; 24h DEX volume (USD): **$2.57M** [F04]; Single-sided token reserve across pools: **$303.84K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$420.93K** [F10]; Primary pool liquidity (pumpswap): **$279.04K** [F11]; Primary pool 24h price change: **-37.91%** [F12]; Primary pool 24h buy transaction share: **58.3% (9,544 buys / 6,835 sells)** [F13]; Primary pool age: **311.1 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **6.11x** [F15].
- **Holders:** Top 10 holders combined share: **20.34%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **20.34%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.008544** [F18]; 30-day low price: **$0.000164** [F19]; Drawdown from 30-day high: **-80.85%** [F20]; Peak-to-median daily volume ratio (lumpiness): **1265.08x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (metis): **$0.001648** [F27]; Jupiter quote vs CoinGecko spot price gap: **+0.77%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0032%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** PUNCH Launch Saw Large Buyer Exit Early — A single buyer acquired ~8% of PUNCH at launch, then sold early. This suggests concentrated distribution and potential volatility from large holders.
- **CoinGecko AI Insight [I02]:** PUNCH Achieves Widespread Global Viral Exposure — PUNCH gained widespread mainstream and global viral exposure. Multiple independent social accounts reported broad attention, with references to major outlets circulating.
- **CoinGecko AI Insight [I03]:** Binance-Linked Wallets Accumulate PUNCH — Reports confirm Binance-linked wallets are accumulating significant PUNCH tokens, with purchases including ~2000 SOL worth and 600,000 PUNCH, indicating potential exchange interest.
- **News:** No recent CoinGecko news articles matched this token.

## Risks and Unknowns
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko News articles found for coin_id 'punch-2'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001636** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.64M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$1.64M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.57M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$303.84K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **91.7/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **31,228** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **20.34%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$420.93K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$279.04K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-37.91%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **58.3% (9,544 buys / 6,835 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **311.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **6.11x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **20.34%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **20.34%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.008544** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000164** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-80.85%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1265.08x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.001648** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.77%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0032%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $420,927 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 20.34% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 7466.8h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 6.11x | > 15.0x | +0 |
| low_gt_score | **PASS** | 91.7 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.77% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| Punch / SOL | pumpswap | $279.04K | $1.55M | 2026-02-05 |
| Punch / SOL | meteora | $102.86K | $347.16K | 2026-02-14 |
| Punch / SOL | meteora | $31.23K | $592.84K | 2026-02-19 |
| Punch / SOL | meteora-dlmm-pro | $6.42K | $10.05K | 2026-12-11 |
| モエ / Punch | pump-fun | $1.38K | $8.34K | 2026-12-12 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 16: number '2' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> UNGROUNDED_NUMBER: Line 16: number '2' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001636` (raw: `0.001635801023`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-13T11:49:53+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.64M` (raw: `1635272.58809207`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-13T11:49:53+00:00`)
- **[F03]** Verified market cap (USD) = `$1.64M` (raw: `1635272.59571309`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-13T11:49:53+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.57M` (raw: `2571264.8537769`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-13T11:49:53+00:00`)
- **[F05]** Single-sided token reserve across pools = `$303.84K` (raw: `303844.428537632`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-13T11:49:53+00:00`)
- **[F06]** GeckoTerminal (GT) score = `91.7/100` (raw: `91.7`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/info` (as of `2026-12-13T11:49:53+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/info` (as of `2026-12-13T11:49:53+00:00`)
- **[F08]** Total onchain holders = `31,228` (raw: `31228`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/info` (as of `2026-12-13T11:49:53+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `20.34%` (raw: `20.3422`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/info` (as of `2026-12-13T11:49:53+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$420.93K` (raw: `420927.03`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-13T11:49:53+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$279.04K` (raw: `279035.43`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` (as of `2026-12-13T11:49:53+00:00`)
- **[F12]** Primary pool 24h price change = `-37.91%` (raw: `-37.91`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` (as of `2026-12-13T11:49:53+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `58.3% (9,544 buys / 6,835 sells)` (raw: `58.3`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-13T11:49:53+00:00`)
- **[F14]** Primary pool age = `311.1 days` (raw: `7466.8`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-13T11:49:53+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `6.11x` (raw: `6.11`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-13T11:49:53+00:00`)
- **[F16]** Top 10 holders combined share = `20.34%` (raw: `20.34`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-13T11:49:54+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `20.34%` (raw: `20.34`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-13T11:49:54+00:00`)
- **[F18]** 30-day high price = `$0.008544` (raw: `0.008544152868208693`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-13T11:49:54+00:00`)
- **[F19]** 30-day low price = `$0.000164` (raw: `0.00016410893869941444`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-13T11:49:54+00:00`)
- **[F20]** Drawdown from 30-day high = `-80.85%` (raw: `-80.85`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-13T11:49:54+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `1265.08x` (raw: `1265.08`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-13T11:49:54+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=punch-2` (as of `2026-12-13T11:49:53+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=punch-2` (as of `2026-12-13T11:49:53+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:49:54+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:49:54+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:49:54+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.001648` (raw: `0.001648`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-13T11:49:54+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.77%` (raw: `0.77`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-13T11:49:54+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0032%` (raw: `-0.0032`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-13T11:49:54+00:00`)
- **[I01]** CoinGecko AI Insight: PUNCH Launch Saw Large Buyer Exit Early (posted `2026-02-25T19:56:10.639951Z`)
- **[I02]** CoinGecko AI Insight: PUNCH Achieves Widespread Global Viral Exposure (posted `2026-02-25T00:56:03.665509Z`)
- **[I03]** CoinGecko AI Insight: Binance-Linked Wallets Accumulate PUNCH (posted `2026-02-24T19:56:14.990561Z`)
- **[I04]** CoinGecko AI Insight: PUNCH Listed on KuCoin Alpha (posted `2026-02-24T11:56:48.033526Z`)
- **[I05]** CoinGecko AI Insight: PUNCH Whale Realizes Significant Profit (posted `2026-02-23T23:56:12.422665Z`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
