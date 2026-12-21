# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-21T04:04:01+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $59.1660 [F07] with $1.63B [F08] in 24h DEX volume across $21.18M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 60.11% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$59.1660** [F07]; WSOL onchain 24h DEX volume (USD): **$1.63B** [F08]; WSOL onchain Single-sided token reserve across pools: **$4.16B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$21.18M** [F14]; Primary pool liquidity (orca): **$14.87M** [F15]; Primary pool 24h price change: **-0.69%** [F16]; Primary pool 24h buy transaction share: **46.7% (34,766 buys / 39,738 sells)** [F17]; Primary pool age: **234.2 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **77.20x** [F19].
- **Holders:** Top 10 holders combined share: **60.11%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **60.11%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$72.4762** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-17.95%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.69x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$58.9305** [F31]; Jupiter quote vs CoinGecko spot price gap: **-0.10%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0002%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Solana to Integrate Espresso Systems' Post-Quantum Secure Accounts — Espresso Systems launched PQAI Accounts, providing post-quantum and AI-resistant security. Solana will be supported after the Q1 2027 Ethereum debut. These accounts use a second key.
- **CoinGecko AI Insight [I02]:** Solana (SOL) Price Surpasses $60 Mark — Solana (SOL) broke through $60, trading at $60.01, with a 0.17% 24-hour gain on December 21, according to HTX market data.
- **CoinGecko AI Insight [I03]:** DWF Labs: 2026 Solana Memecoins Did Not Reach $1 Billion — DWF Labs data reveals that no new memecoin launches on Solana in 2026 reached a $1 billion market capitalization. This indicates a demand gap.
- **News [N01] (TechFlow):** When banks struggle to complete their post-quantum upgrades, do public chains instead welcome new opportunities for financial institutions to go on-chain?
- **News [N02] (PANews (EN)):** Espresso Systems Launches Post-Quantum Secure "PQAI Accounts", to Go Live on Ethereum in Q1 2027
- **News [N03] (TechFlow):** Espresso Systems Launches Cross-Chain Post-Quantum Accounts, Plans to Launch on Ethereum in Q1 2027

## Risks and Unknowns
- Filtered 12 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$58.9900** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$35.17B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$37.74B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$1.92B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.91M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.89%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$59.1660** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.63B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.16B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,961,351** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **60.11%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$21.18M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.87M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-0.69%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **46.7% (34,766 buys / 39,738 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **234.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **77.20x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **60.11%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **60.11%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-17.95%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.69x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$58.9305** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.10%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0002%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $21,177,889 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 60.11% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5620.1h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 77.20x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.10% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.87M | $74.71M | 2026-05-01 |
| USFF / SOL | pumpswap | $417.44K | $57.94M | 2026-12-20 |
| USFF / SOL | pumpswap | $468.72K | $17.91M | 2026-12-20 |
| FatBird / SOL | pumpswap | $192.05K | $16.79M | 2026-12-21 |
| SOL / USDC | raydium-clmm | $5.23M | $16.45M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (4 issue(s)):
-   -> VALUE_MISMATCH: Line 8: claimed '$1B', does not match cited source(s): [F26]=5, [F27]=5, [I02]=context_item.
-   -> VALUE_MISMATCH: Line 8: claimed '$949M', does not match cited source(s): [F26]=5, [F27]=5, [I02]=context_item.
-   -> UNGROUNDED_NUMBER: Line 14: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 14: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$58.9900` (raw: `58.99`) — `GET /coins/solana` (as of `2026-12-21T04:04:01+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$35.17B` (raw: `35165203130.0`) — `GET /coins/solana` (as of `2026-12-21T04:04:01+00:00`)
- **[F03]** Native SOL FDV (USD) = `$37.74B` (raw: `37744164058.0`) — `GET /coins/solana` (as of `2026-12-21T04:04:01+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$1.92B` (raw: `1919829478.0`) — `GET /coins/solana` (as of `2026-12-21T04:04:01+00:00`)
- **[F05]** Native SOL circulating supply = `595.91M SOL` (raw: `595913208.04`) — `GET /coins/solana` (as of `2026-12-21T04:04:01+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.89%` (raw: `-79.89`) — `GET /coins/solana` (as of `2026-12-21T04:04:01+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$59.1660` (raw: `59.1660433772`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-21T04:04:02+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.63B` (raw: `1634967458.97698`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-21T04:04:02+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.16B` (raw: `4160883214.8150053`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-21T04:04:02+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-21T04:04:02+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-21T04:04:02+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,961,351` (raw: `3961351`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-21T04:04:02+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `60.11%` (raw: `60.1099`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-21T04:04:02+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$21.18M` (raw: `21177888.64`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-21T04:04:02+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.87M` (raw: `14868264.03`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-21T04:04:02+00:00`)
- **[F16]** Primary pool 24h price change = `-0.69%` (raw: `-0.69`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-21T04:04:02+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `46.7% (34,766 buys / 39,738 sells)` (raw: `46.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-21T04:04:02+00:00`)
- **[F18]** Primary pool age = `234.2 days` (raw: `5620.1`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-21T04:04:02+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `77.20x` (raw: `77.2`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-21T04:04:01+00:00`)
- **[F20]** Top 10 holders combined share = `60.11%` (raw: `60.11`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-21T04:04:02+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `60.11%` (raw: `60.11`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-21T04:04:02+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-21T04:04:02+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-21T04:04:02+00:00`)
- **[F24]** Drawdown from 30-day high = `-17.95%` (raw: `-17.95`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-21T04:04:02+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.69x` (raw: `3.69`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-21T04:04:02+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-21T04:04:01+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-21T04:04:01+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:04:03+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:04:03+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:04:03+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$58.9305` (raw: `58.930515`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-21T04:04:03+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.10%` (raw: `-0.1`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-21T04:04:03+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0002%` (raw: `-0.0002`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-21T04:04:03+00:00`)
- **[I01]** CoinGecko AI Insight: Solana to Integrate Espresso Systems' Post-Quantum Secure Accounts (posted `2026-12-21T02:56:19.248614Z`)
- **[I02]** CoinGecko AI Insight: Solana (SOL) Price Surpasses $60 Mark (posted `2026-12-20T21:55:38.670098Z`)
- **[I03]** CoinGecko AI Insight: DWF Labs: 2026 Solana Memecoins Did Not Reach $1 Billion (posted `2026-12-20T18:55:44.695953Z`)
- **[I04]** CoinGecko AI Insight: Solana (SOL) Price Surpasses $60 Mark (posted `2026-12-20T12:56:03.696358Z`)
- **[I05]** CoinGecko AI Insight: Solana's Tokenized Stock Market Share Plunges (posted `2026-12-20T08:56:02.001244Z`)
- **[N01]** News (TechFlow): When banks struggle to complete their post-quantum upgrades, do public chains instead welcome new opportunities for financial institutions to go on-chain? — https://www.techflowpost.com/en-US/article/36282/banks-late-post-quantum-upgrade-public-chains-financial-onchain-opportunity
- **[N02]** News (PANews (EN)): Espresso Systems Launches Post-Quantum Secure "PQAI Accounts", to Go Live on Ethereum in Q1 2027 — https://www.panewslab.com/en/articles/01a2966c-054d-76e2-816e-409327087806
- **[N03]** News (TechFlow): Espresso Systems Launches Cross-Chain Post-Quantum Accounts, Plans to Launch on Ethereum in Q1 2027 — https://www.techflowpost.com/en-US/newsletter/150639/espresso-systems-launches-cross-chain-post-quantum-accounts-q1-2027-ethereum
- **[N04]** News (Lookonchain): Espresso will launch quantum-resistant accounts, expected to go live in Q1 2027. — https://lookonchain.com/feeds/86824
- **[N05]** News (TechFlow): Base's DEX trading volume reached $949 million over the past 24 hours, ranking first across all chains. — https://www.techflowpost.com/en-US/newsletter/150635/base-ranks-first-24h-dex-volume-949m-defillama

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
