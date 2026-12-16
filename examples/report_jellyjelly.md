# Dana Research Memo: jelly-my-jelly (jellyjelly) on Solana

> **As of:** `2026-12-16T20:49:11+00:00` | **Mint:** `FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump)

## Bottom line
**jelly-my-jelly (jellyjelly)** on Solana currently trades at $0.068256 [F01] with $3.88M [F04] in 24h DEX volume across $4.12M [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **25/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 87.93% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.068256** [F01]; Fully diluted valuation (FDV): **$68.25M** [F02]; Verified market cap (USD): **$68.26M** [F03]; 24h DEX volume (USD): **$3.88M** [F04]; Single-sided token reserve across pools: **$2.38M** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$4.12M** [F10]; Primary pool liquidity (raydium): **$4.06M** [F11]; Primary pool 24h price change: **+28.29%** [F12]; Primary pool 24h buy transaction share: **48.3% (10,550 buys / 11,286 sells)** [F13]; Primary pool age: **229.9 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **0.94x** [F15].
- **Holders:** Top 10 holders combined share: **87.93%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **87.93%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.070849** [F18]; 30-day low price: **$0.028717** [F19]; Drawdown from 30-day high: **-3.66%** [F20]; Peak-to-median daily volume ratio (lumpiness): **10.19x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$0.068220** [F27]; Jupiter quote vs CoinGecko spot price gap: **-0.05%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0003%** [F29].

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
| `[F01]` | market | Spot price (USD) | **$0.068256** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$68.25M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$68.26M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.88M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$2.38M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **33,907** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **87.93%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$4.12M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$4.06M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+28.29%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **48.3% (10,550 buys / 11,286 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **229.9 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **0.94x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **87.93%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **87.93%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.070849** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.028717** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-3.66%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **10.19x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.068220** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.05%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $4,117,641 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 87.93% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5516.8h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 0.94x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.05% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| jellyjelly / SOL | raydium | $4.06M | $3.85M | 2026-05-01 |
| jellyjelly / SOL | orca | $17.66K | $13.18K | 2025-01-30 |
| jellyjelly / SOL | meteora | $5.06K | $8.37K | 2025-01-30 |
| Coinomi / jellyjelly | orca | $15.71K | $2.57K | 2026-04-08 |
| jellyjelly / SOL | meteora | $20.04K | $319.30 | 2025-01-29 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> INSUFFICIENT_GROUNDING: Draft verified only 4 numeric fact(s); at least 5 required.
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.068256` (raw: `0.06825573577`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-16T20:49:11+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$68.25M` (raw: `68253412.9890976`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-16T20:49:11+00:00`)
- **[F03]** Verified market cap (USD) = `$68.26M` (raw: `68255674.2997107`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-16T20:49:11+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.88M` (raw: `3876587.15141056`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-16T20:49:11+00:00`)
- **[F05]** Single-sided token reserve across pools = `$2.38M` (raw: `2383250.289689649`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-16T20:49:11+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-16T20:49:11+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-16T20:49:11+00:00`)
- **[F08]** Total onchain holders = `33,907` (raw: `33907`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-16T20:49:11+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `87.93%` (raw: `87.9311`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-16T20:49:11+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$4.12M` (raw: `4117640.69`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-16T20:49:11+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$4.06M` (raw: `4059165.98`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` (as of `2026-12-16T20:49:11+00:00`)
- **[F12]** Primary pool 24h price change = `+28.29%` (raw: `28.29`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` (as of `2026-12-16T20:49:11+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `48.3% (10,550 buys / 11,286 sells)` (raw: `48.3`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-16T20:49:11+00:00`)
- **[F14]** Primary pool age = `229.9 days` (raw: `5516.8`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-16T20:49:11+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `0.94x` (raw: `0.94`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-16T20:49:11+00:00`)
- **[F16]** Top 10 holders combined share = `87.93%` (raw: `87.93`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-16T20:49:12+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `87.93%` (raw: `87.93`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-16T20:49:12+00:00`)
- **[F18]** 30-day high price = `$0.070849` (raw: `0.07084928366850976`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-16T20:49:12+00:00`)
- **[F19]** 30-day low price = `$0.028717` (raw: `0.028716593271236258`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-16T20:49:12+00:00`)
- **[F20]** Drawdown from 30-day high = `-3.66%` (raw: `-3.66`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-16T20:49:12+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `10.19x` (raw: `10.19`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-16T20:49:12+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jelly-my-jelly` (as of `2026-12-16T20:49:11+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jelly-my-jelly` (as of `2026-12-16T20:49:11+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:49:12+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:49:12+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:49:12+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.068220` (raw: `0.06822`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-16T20:49:12+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.05%` (raw: `-0.05`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-16T20:49:12+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-16T20:49:12+00:00`)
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
