# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-15T09:32:18+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $55.6899 [F07] with $1.68B [F08] in 24h DEX volume across $21.11M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.91% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$55.6899** [F07]; WSOL onchain 24h DEX volume (USD): **$1.68B** [F08]; WSOL onchain Single-sided token reserve across pools: **$15.64B** [F09].
- **Liquidity & Pools:** Top 3 pools combined liquidity: **$21.11M** [F14]; Primary pool liquidity (orca): **$13.83M** [F15]; Primary pool 24h price change: **-2.87%** [F16]; Primary pool 24h buy transaction share: **46.6% (34,181 buys / 39,180 sells)** [F17]; Primary pool age: **228.4 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **79.56x** [F19].
- **Holders:** Top 10 holders combined share: **59.91%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.91%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$75.1246** [F22]; 30-day Native SOL low close: **$55.8506** [F23]; Drawdown from 30-day high: **-25.66%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.43x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$55.7384** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.10%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0004%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Solana price drop, SOL drops 5% — On December 15, Solana (SOL) fell below $55 to $54.97, experiencing a 4.71% decrease over 24 hours, according to HTX market data.
- **CoinGecko AI Insight [I02]:** Lavarage's SOL & USDC Lending Pools Drained; Protocol Pauses Operations — Lavarage's SOL and USDC lending pools were drained by attackers on December 15. The protocol paused operations, is investigating with the Solana Incident Response Network, and promises full compensation.
- **CoinGecko AI Insight [I03]:** Solana Meme Markets Record Significant Trading Volume — Solana-based meme markets recorded $53.32 million in 24-hour trading volume as of December 15. This contributed to the overall $116 million across major meme markets.
- **News [N01] (Lookonchain):** SOL falls below $55, with a 4.85% decline in the 24-hour period.
- **News [N02] (Crypto Briefing):** Lavarage pauses protocol after exploit drains SOL and USDC pools
- **News [N03] (TechFlow):** Comprehensive Scan of 72 Privacy Projects: Market Cap Down 41%, But True Builders Are Still Entering

## Risks and Unknowns
- Filtered 17 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$55.6800** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$33.16B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$35.60B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.68B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.54M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-81.02%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$55.6899** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.68B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$15.64B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,936,860** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.91%** | Direct API |
| `[F14]` | liquidity | Top 3 pools combined liquidity | **$21.11M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$13.83M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-2.87%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **46.6% (34,181 buys / 39,180 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **228.4 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **79.56x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.91%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.91%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$75.1246** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$55.8506** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-25.66%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.43x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$55.7384** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.10%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0004%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $21,111,480 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.91% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5481.5h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 79.56x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.10% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $13.83M | $69.95M | 2026-05-01 |
| SOL / USDC | raydium-clmm | $4.91M | $15.33M | 2026-05-01 |
| SOL / USDC | meteora | $2.38M | $13.77M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> VALUE_MISMATCH: Line 12: claimed '$53.32M', does not match cited source(s): [I01]=context_item, [N01]=context_item, [N05]=context_item.
-   -> UNGROUNDED_NUMBER: Line 18: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 18: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 5 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 12: claimed '14', does not match cited source(s): [I05]=context_item.
-   -> VALUE_MISMATCH: Line 15: claimed '2.0', does not match cited source(s): [RISK]=0/100.
-   -> UNGROUNDED_NUMBER: Line 18: number '17' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 18: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 18: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$55.6800` (raw: `55.68`) — `GET /coins/solana` (as of `2026-12-15T09:32:18+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$33.16B` (raw: `33161781000.0`) — `GET /coins/solana` (as of `2026-12-15T09:32:18+00:00`)
- **[F03]** Native SOL FDV (USD) = `$35.60B` (raw: `35599226340.0`) — `GET /coins/solana` (as of `2026-12-15T09:32:18+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.68B` (raw: `2675273248.0`) — `GET /coins/solana` (as of `2026-12-15T09:32:18+00:00`)
- **[F05]** Native SOL circulating supply = `595.54M SOL` (raw: `595541595.94`) — `GET /coins/solana` (as of `2026-12-15T09:32:18+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-81.02%` (raw: `-81.02`) — `GET /coins/solana` (as of `2026-12-15T09:32:18+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$55.6899` (raw: `55.6899213294`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-15T09:32:18+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.68B` (raw: `1679690965.78477`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-15T09:32:18+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$15.64B` (raw: `15636847916.853472`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-15T09:32:18+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-15T09:32:19+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-15T09:32:19+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,936,860` (raw: `3936860`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-15T09:32:19+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.91%` (raw: `59.9122`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-15T09:32:19+00:00`)
- **[F14]** Top 3 pools combined liquidity = `$21.11M` (raw: `21111480.32`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 3 pools)` (as of `2026-12-15T09:32:19+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$13.83M` (raw: `13828830.59`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-15T09:32:19+00:00`)
- **[F16]** Primary pool 24h price change = `-2.87%` (raw: `-2.87`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-15T09:32:19+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `46.6% (34,181 buys / 39,180 sells)` (raw: `46.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-15T09:32:19+00:00`)
- **[F18]** Primary pool age = `228.4 days` (raw: `5481.5`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-15T09:32:19+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `79.56x` (raw: `79.56`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-15T09:32:18+00:00`)
- **[F20]** Top 10 holders combined share = `59.91%` (raw: `59.91`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-15T09:32:19+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.91%` (raw: `59.91`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-15T09:32:19+00:00`)
- **[F22]** 30-day Native SOL high close = `$75.1246` (raw: `75.12456930553904`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-15T09:32:19+00:00`)
- **[F23]** 30-day Native SOL low close = `$55.8506` (raw: `55.850606232505456`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-15T09:32:19+00:00`)
- **[F24]** Drawdown from 30-day high = `-25.66%` (raw: `-25.66`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-15T09:32:19+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.43x` (raw: `3.43`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-15T09:32:19+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-15T09:32:18+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-15T09:32:18+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-15T09:32:20+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-15T09:32:20+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-15T09:32:20+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$55.7384` (raw: `55.738401`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-15T09:32:20+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.10%` (raw: `0.1`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-15T09:32:20+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0004%` (raw: `-0.0004`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-15T09:32:20+00:00`)
- **[I01]** CoinGecko AI Insight: Solana price drop, SOL drops 5% (posted `2026-12-15T08:56:01.436966Z`)
- **[I02]** CoinGecko AI Insight: Lavarage's SOL & USDC Lending Pools Drained; Protocol Pauses Operations (posted `2026-12-15T07:56:23.432029Z`)
- **[I03]** CoinGecko AI Insight: Solana Meme Markets Record Significant Trading Volume (posted `2026-12-15T02:56:22.581191Z`)
- **[I04]** CoinGecko AI Insight: Solana Forms Post-Quantum Security Working Group (posted `2026-12-15T01:56:24.433063Z`)
- **[I05]** CoinGecko AI Insight: Unidentified Whale Moves Large SOL to Coinbase Institutional (posted `2026-12-14T19:56:19.831693Z`)
- **[N01]** News (Lookonchain): SOL falls below $55, with a 4.85% decline in the 24-hour period. — https://lookonchain.com/feeds/85951
- **[N02]** News (Crypto Briefing): Lavarage pauses protocol after exploit drains SOL and USDC pools — https://cryptobriefing.com/lavarage-pauses-protocol-after-exploit/
- **[N03]** News (TechFlow): Comprehensive Scan of 72 Privacy Projects: Market Cap Down 41%, But True Builders Are Still Entering — https://www.techflowpost.com/en-US/article/36208/a1-research-72-41
- **[N04]** News (PANews (EN)): Researchers analyze over 10 billion digital signatures, recovering 410,000 private keys tied to about $6.6 million in assets — https://www.panewslab.com/en/articles/01a278ce-0268-7535-b0da-6bfa3396a6e6
- **[N05]** News (TechFlow): SOL broke below $55, down 4.71% over the past 24 hours. — https://www.techflowpost.com/en-US/newsletter/149831/sol-55-24-4-71

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
