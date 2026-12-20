# Dana Research Memo: jelly-my-jelly (jellyjelly) on Solana

> **As of:** `2026-12-20T16:52:51+00:00` | **Mint:** `FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump)

## Bottom line
**jelly-my-jelly (jellyjelly)** on Solana currently trades at $0.022727 [F01] with $11.42M [F04] in 24h DEX volume across $2.59M [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **25/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 91.18% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.022727** [F01]; Fully diluted valuation (FDV): **$22.73M** [F02]; Verified market cap (USD): **$22.73M** [F03]; 24h DEX volume (USD): **$11.42M** [F04]; Single-sided token reserve across pools: **$1.61M** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$2.59M** [F10]; Primary pool liquidity (raydium): **$2.52M** [F11]; Primary pool 24h price change: **-66.39%** [F12]; Primary pool 24h buy transaction share: **48.4% (27,766 buys / 29,582 sells)** [F13]; Primary pool age: **233.7 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **4.42x** [F15].
- **Holders:** Top 10 holders combined share: **91.18%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **91.18%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.078682** [F18]; 30-day low price: **$0.019733** [F19]; Drawdown from 30-day high: **-71.02%** [F20]; Peak-to-median daily volume ratio (lumpiness): **23.74x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (metis): **$0.022864** [F27]; Jupiter quote vs CoinGecko spot price gap: **+0.61%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0044%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** JELLYJELLY Listed as Hotcoin Daily Top Gainer — Hotcoin's official posts listed JELLYJELLY as a Daily Top Gainer. Independent traders noted sudden activity and a pump, enhancing JELLYJELLY's short-term visibility and liquidity.
- **CoinGecko AI Insight [I02]:** JELLY Market Cap Drops 87.6% — On November 7th, Jelly-My-Jelly (JELLY) market cap fell to $87.5 million. This represents an 87.6% decline from its $500 million peak within two days. Current price is $0.087.
- **CoinGecko AI Insight [I03]:** JELLYJELLY Past Manipulation Led to Delisting — In March 2025, JELLYJELLY faced whale manipulation on HyperLiquid DEX. The incident resulted in its delisting, trader refunds, and enhanced security measures by the platform.
- **News [N01] (Lookonchain):** Trader 0x9236 Gains $103.6K on 4x $JELLYJELLY Long in 1 Day, 73.67% Return
- **News [N02] (Lookonchain):** Trader 0x9236 opened a 4x long on 13.04M $JELLYJELLY ($563K) on Aster yesterday and is already up $103.6K in just 1 day, a 73.67% return!
- **News [N03] (Lookonchain):** JELLY Market Cap Sees 87% Evaporation from All-Time High, AIA Skyrockets 800% Before Slight Pullback

## Risks and Unknowns
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.022727** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$22.73M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$22.73M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$11.42M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$1.61M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **34,310** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **91.18%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.59M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$2.52M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-66.39%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **48.4% (27,766 buys / 29,582 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **233.7 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **4.42x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **91.18%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **91.18%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.078682** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.019733** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-71.02%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **23.74x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.022864** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.61%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0044%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,586,415 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 91.18% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5608.9h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 4.42x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.61% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| jellyjelly / SOL | raydium | $2.52M | $11.30M | 2026-05-01 |
| jellyjelly / SOL | meteora | $40.68K | $64.14K | 2025-01-30 |
| jellyjelly / SOL | orca | $8.43K | $14.51K | 2025-01-30 |
| Coinomi / jellyjelly | orca | $9.64K | $7.30K | 2026-04-08 |
| jellyjelly / SOL | meteora | $10.78K | $2.91K | 2025-01-29 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 11: claimed '2.0', does not match cited source(s): [RISK]=25/100.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 2 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 2: claimed '2.0', does not match cited source(s): [RISK]=25/100.
-   -> VALUE_MISMATCH: Line 11: claimed '2.0', does not match cited source(s): [RISK]=25/100.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.022727` (raw: `0.02272673958`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T16:52:51+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$22.73M` (raw: `22725966.126608`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T16:52:51+00:00`)
- **[F03]** Verified market cap (USD) = `$22.73M` (raw: `22726719.1064966`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T16:52:51+00:00`)
- **[F04]** 24h DEX volume (USD) = `$11.42M` (raw: `11419908.5185835`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T16:52:51+00:00`)
- **[F05]** Single-sided token reserve across pools = `$1.61M` (raw: `1608307.0993386055`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T16:52:51+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-20T16:52:51+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-20T16:52:51+00:00`)
- **[F08]** Total onchain holders = `34,310` (raw: `34310`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-20T16:52:51+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `91.18%` (raw: `91.181`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-20T16:52:51+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.59M` (raw: `2586415.08`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-20T16:53:01+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$2.52M` (raw: `2516893.09`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` (as of `2026-12-20T16:53:01+00:00`)
- **[F12]** Primary pool 24h price change = `-66.39%` (raw: `-66.39`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` (as of `2026-12-20T16:53:01+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `48.4% (27,766 buys / 29,582 sells)` (raw: `48.4`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-20T16:53:01+00:00`)
- **[F14]** Primary pool age = `233.7 days` (raw: `5608.9`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-20T16:53:01+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `4.42x` (raw: `4.42`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-20T16:52:51+00:00`)
- **[F16]** Top 10 holders combined share = `91.18%` (raw: `91.18`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-20T16:53:01+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `91.18%` (raw: `91.18`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-20T16:53:01+00:00`)
- **[F18]** 30-day high price = `$0.078682` (raw: `0.0786824603020951`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-20T16:53:02+00:00`)
- **[F19]** 30-day low price = `$0.019733` (raw: `0.0197326538466938`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-20T16:53:02+00:00`)
- **[F20]** Drawdown from 30-day high = `-71.02%` (raw: `-71.02`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-20T16:53:02+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `23.74x` (raw: `23.74`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-20T16:53:02+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jelly-my-jelly` (as of `2026-12-20T16:52:51+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jelly-my-jelly` (as of `2026-12-20T16:52:51+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T16:53:03+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T16:53:03+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T16:53:03+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.022864` (raw: `0.022864`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-20T16:53:03+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.61%` (raw: `0.61`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-20T16:53:03+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0044%` (raw: `-0.0044`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-20T16:53:03+00:00`)
- **[I01]** CoinGecko AI Insight: JELLYJELLY Listed as Hotcoin Daily Top Gainer (posted `2026-06-15T08:56:11.185623Z`)
- **[I02]** CoinGecko AI Insight: JELLY Market Cap Drops 87.6% (posted `2025-11-07T06:55:55.103164Z`)
- **[I03]** CoinGecko AI Insight: JELLYJELLY Past Manipulation Led to Delisting (posted `2025-11-05T07:56:08.422131Z`)
- **[I04]** CoinGecko AI Insight: Bubblemaps Flags JELLYJELLY Manipulation Concerns (posted `2025-11-05T07:56:08.401400Z`)
- **[I05]** CoinGecko AI Insight: JELLYJELLY Soars Amidst Crypto Downturn (posted `2025-11-05T07:56:08.377787Z`)
- **[N01]** News (Lookonchain): Trader 0x9236 Gains $103.6K on 4x $JELLYJELLY Long in 1 Day, 73.67% Return — https://lookonchain.com/feeds/84748
- **[N02]** News (Lookonchain): Trader 0x9236 opened a 4x long on 13.04M $JELLYJELLY ($563K) on Aster yesterday and is already up $103.6K in just 1 day, a 73.67% return! — https://lookonchain.com/feeds/84742
- **[N03]** News (Lookonchain): JELLY Market Cap Sees 87% Evaporation from All-Time High, AIA Skyrockets 800% Before Slight Pullback — https://lookonchain.com/feeds/36096
- **[N04]** News (BeInCrypto): JELLYJELLY Hits $500 Million Market Cap Amid Crypto Crash, Attracts Manipulation Scrutiny — https://beincrypto.com/jellyjelly-crypto-surge-manipulation-claims/
- **[N05]** News (Lookonchain): JELLY Surges 130% in 24 Hours, Market Cap Hits Above $220 Million — https://lookonchain.com/feeds/35632

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
