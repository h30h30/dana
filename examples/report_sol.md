# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-22T05:39:38+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $57.9691 [F07] with $1.90B [F08] in 24h DEX volume across $14.68M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.72% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$57.9691** [F07]; WSOL onchain 24h DEX volume (USD): **$1.90B** [F08]; WSOL onchain Single-sided token reserve across pools: **$4.15B** [F09].
- **Liquidity & Pools:** Top 2 pools combined liquidity: **$14.68M** [F14]; Primary pool liquidity (orca): **$14.44M** [F15]; Primary pool 24h price change: **-3.94%** [F16]; Primary pool 24h buy transaction share: **46.5% (31,861 buys / 36,602 sells)** [F17]; Primary pool age: **235.2 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **129.53x** [F19].
- **Holders:** Top 10 holders combined share: **59.72%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.72%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$72.4762** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-20.00%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.80x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$56.9346** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.20%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0003%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Solana Post-Quantum Testing Shows Performance Gains, 18,000 TPS Achieved — Solana's post-quantum testing reported performance gains, including a faster signature-verification implementation. An experimental cluster reached 18,000 TPS using post-quantum signatures.
- **CoinGecko AI Insight [I02]:** Solana-Based Morfi Platform Secures $2.5M Funding, Solana Labs Invests — Solana-based opinion market platform Morfi raised $2.5 million, with Solana Labs among investors. The platform has now released mobile apps for iOS and Android.
- **CoinGecko AI Insight [I03]:** Solana Leads Blockchains in Real-World Asset Holders — Solana reportedly leads all blockchains with 2.55 million real-world asset holders. This figure represents approximately one-third of the total RWA holders across all chains.
- **News [N01] (Lookonchain):** Solana-based lending protocol Zodial will gradually shut down by December 31.
- **News [N02] (PANews (EN)):** US Spot SOL ETFs Record $6.3903M in Single-Day Total Net Outflow
- **News [N03] (Lookonchain):** A crypto whale transferred a total of 540,000 SOL tokens to four trading platforms, valued at approximately $30.9 million.

## Risks and Unknowns
- Filtered 18 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$56.8200** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$33.86B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$36.35B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$1.86B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.97M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.63%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$57.9691** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.90B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.15B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,969,089** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.72%** | Direct API |
| `[F14]` | liquidity | Top 2 pools combined liquidity | **$14.68M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.44M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-3.94%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **46.5% (31,861 buys / 36,602 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **235.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **129.53x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.72%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.72%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-20.00%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.80x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$56.9346** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.20%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $14,681,323 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.72% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5645.7h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 129.53x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.20% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.44M | $54.89M | 2026-05-01 |
| CSM / SOL | pumpswap | $240.59K | $21.87M | 2026-12-21 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 12: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 12: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair attempt 2 still had 2 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.
-   -> VALUE_MISMATCH: Line 5: claimed '595.97', does not match cited source(s): [F04]=$1.86B, [F04]=$1.86B.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$56.8200` (raw: `56.82`) — `GET /coins/solana` (as of `2026-12-22T05:39:38+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$33.86B` (raw: `33862434740.0`) — `GET /coins/solana` (as of `2026-12-22T05:39:38+00:00`)
- **[F03]** Native SOL FDV (USD) = `$36.35B` (raw: `36345937305.0`) — `GET /coins/solana` (as of `2026-12-22T05:39:38+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$1.86B` (raw: `1860493710.0`) — `GET /coins/solana` (as of `2026-12-22T05:39:38+00:00`)
- **[F05]** Native SOL circulating supply = `595.97M SOL` (raw: `595968063.12`) — `GET /coins/solana` (as of `2026-12-22T05:39:38+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.63%` (raw: `-80.63`) — `GET /coins/solana` (as of `2026-12-22T05:39:38+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$57.9691` (raw: `57.969095119`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-22T05:39:39+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.90B` (raw: `1901678149.75334`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-22T05:39:39+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.15B` (raw: `4149111156.3461957`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-22T05:39:39+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-22T05:39:39+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-22T05:39:39+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,969,089` (raw: `3969089`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-22T05:39:39+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.72%` (raw: `59.7235`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-22T05:39:39+00:00`)
- **[F14]** Top 2 pools combined liquidity = `$14.68M` (raw: `14681323.28`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 2 pools)` (as of `2026-12-22T05:39:39+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.44M` (raw: `14440737.23`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-22T05:39:39+00:00`)
- **[F16]** Primary pool 24h price change = `-3.94%` (raw: `-3.94`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-22T05:39:39+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `46.5% (31,861 buys / 36,602 sells)` (raw: `46.5`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-22T05:39:39+00:00`)
- **[F18]** Primary pool age = `235.2 days` (raw: `5645.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-22T05:39:39+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `129.53x` (raw: `129.53`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-22T05:39:38+00:00`)
- **[F20]** Top 10 holders combined share = `59.72%` (raw: `59.72`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-22T05:39:39+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.72%` (raw: `59.72`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-22T05:39:39+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-22T05:39:39+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-22T05:39:39+00:00`)
- **[F24]** Drawdown from 30-day high = `-20.00%` (raw: `-20.0`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-22T05:39:39+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.80x` (raw: `3.8`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-22T05:39:39+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-22T05:39:38+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-22T05:39:38+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:39:39+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:39:39+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:39:39+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$56.9346` (raw: `56.934566`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-22T05:39:39+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.20%` (raw: `0.2`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-22T05:39:39+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-22T05:39:39+00:00`)
- **[I01]** CoinGecko AI Insight: Solana Post-Quantum Testing Shows Performance Gains, 18,000 TPS Achieved (posted `2026-12-22T02:56:34.972287Z`)
- **[I02]** CoinGecko AI Insight: Solana-Based Morfi Platform Secures $2.5M Funding, Solana Labs Invests (posted `2026-12-22T02:56:34.950147Z`)
- **[I03]** CoinGecko AI Insight: Solana Leads Blockchains in Real-World Asset Holders (posted `2026-12-22T01:56:16.057914Z`)
- **[I04]** CoinGecko AI Insight: BlackRock, VanEck Funds Lead Solana Tokenization Risk Assessment (posted `2026-12-21T19:56:02.284551Z`)
- **[I05]** CoinGecko AI Insight: Solana Targets Q1 2027 for Post-Quantum Backup Key Launch (posted `2026-12-21T19:56:02.243904Z`)
- **[N01]** News (Lookonchain): Solana-based lending protocol Zodial will gradually shut down by December 31. — https://lookonchain.com/feeds/87041
- **[N02]** News (PANews (EN)): US Spot SOL ETFs Record $6.3903M in Single-Day Total Net Outflow — https://www.panewslab.com/en/articles/01a29c18-a92d-7314-926c-f78292facc94
- **[N03]** News (Lookonchain): A crypto whale transferred a total of 540,000 SOL tokens to four trading platforms, valued at approximately $30.9 million. — https://lookonchain.com/feeds/87031
- **[N04]** News (Lookonchain): Whale Deposits 540K $SOL ($30.9M) to Binance, OKX, Coinbase, Bybit in 14 Hours — https://lookonchain.com/feeds/87032
- **[N05]** News (TechFlow): Over the past 14 hours, whales cumulatively deposited 540,000 SOL into four exchanges. — https://www.techflowpost.com/en-US/newsletter/150788/solana-whale-deposits-sol-to-four-exchanges

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
