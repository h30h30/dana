# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-20T03:45:20+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $59.6727 [F07] with $1.52B [F08] in 24h DEX volume across $20.19M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 60.34% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$59.6727** [F07]; WSOL onchain 24h DEX volume (USD): **$1.52B** [F08]; WSOL onchain Single-sided token reserve across pools: **$4.16B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$20.19M** [F14]; Primary pool liquidity (orca): **$14.91M** [F15]; Primary pool 24h price change: **-0.37%** [F16]; Primary pool 24h buy transaction share: **47.7% (28,589 buys / 31,408 sells)** [F17]; Primary pool age: **233.2 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **75.27x** [F19].
- **Holders:** Top 10 holders combined share: **60.34%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **60.34%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$72.4762** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-16.86%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.47x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$59.2778** [F31]; Jupiter quote vs CoinGecko spot price gap: **-0.00%** [F32]; Jupiter reported price impact ($1,000 buy): **0.0000%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Solana Launches Public Testnet for Post-Quantum Signing — Solana has opened a public testnet for developers to test mixed signatures and 8 KB transactions on Edgenet. Native post-quantum signing on mainnet is targeted for February 2027.
- **CoinGecko AI Insight [I02]:** SOL surpasses $60, SOL rises 3.6% — Solana (SOL) broke through $60 on December 20, trading at $60.01. This represents a 3.62% gain over the past 24 hours, according to HTX market data.
- **CoinGecko AI Insight [I03]:** Solana Successfully Tests Post-Quantum Transaction Signing on Edgenet — Solana developers successfully tested Transaction v2 with ML-DSA-44 post-quantum signatures on edgenet. Tests included wallet operations and a 30-transaction burst, identifying transaction-size and RPC constraints.
- **News [N01] (The Defiant):** Solana Opens Public Testnet for Post-Quantum Signing
- **News [N02] (TechFlow):** SOL breaks through $60, up 3.62% over the past 24 hours
- **News [N03] (COINTURK NEWS):** SEC and major firms accelerate tokenized stocks, $4.2 billion Bullish deal advances

## Risks and Unknowns
- Filtered 15 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$59.2800** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$35.32B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$37.92B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$1.97B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.86M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.79%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$59.6727** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.52B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.16B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,959,061** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **60.34%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$20.19M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.91M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-0.37%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **47.7% (28,589 buys / 31,408 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **233.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **75.27x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **60.34%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **60.34%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-16.86%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.47x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$59.2778** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.00%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0000%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $20,193,811 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 60.34% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5595.8h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 75.27x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.00% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.91M | $50.11M | 2026-05-01 |
| GEMINI HEL / SOL | pumpswap | $194.03K | $19.70M | 2026-12-19 |
| jellyjelly / SOL | raydium | $2.73M | $12.13M | 2026-05-01 |
| SOL / USDC | meteora | $2.15M | $11.41M | 2026-05-01 |
| GUNGUN / SOL | pumpswap | $205.15K | $10.06M | 2026-12-20 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 16: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 16: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Repair attempt 2 still had 2 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> INSUFFICIENT_GROUNDING: Draft verified only 3 numeric fact(s); at least 5 required.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$59.2800` (raw: `59.28`) — `GET /coins/solana` (as of `2026-12-20T03:45:20+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$35.32B` (raw: `35324480957.0`) — `GET /coins/solana` (as of `2026-12-20T03:45:20+00:00`)
- **[F03]** Native SOL FDV (USD) = `$37.92B` (raw: `37915032656.0`) — `GET /coins/solana` (as of `2026-12-20T03:45:20+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$1.97B` (raw: `1965162664.0`) — `GET /coins/solana` (as of `2026-12-20T03:45:20+00:00`)
- **[F05]** Native SOL circulating supply = `595.86M SOL` (raw: `595858251.59`) — `GET /coins/solana` (as of `2026-12-20T03:45:20+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.79%` (raw: `-79.79`) — `GET /coins/solana` (as of `2026-12-20T03:45:20+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$59.6727` (raw: `59.6726819322`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-20T03:45:20+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.52B` (raw: `1519972773.19005`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-20T03:45:20+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.16B` (raw: `4159886411.4994597`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-20T03:45:20+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-20T03:45:20+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-20T03:45:20+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,959,061` (raw: `3959061`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-20T03:45:20+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `60.34%` (raw: `60.343`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-20T03:45:20+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$20.19M` (raw: `20193810.54`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-20T03:45:20+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.91M` (raw: `14912358.95`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-20T03:45:20+00:00`)
- **[F16]** Primary pool 24h price change = `-0.37%` (raw: `-0.37`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-20T03:45:20+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `47.7% (28,589 buys / 31,408 sells)` (raw: `47.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-20T03:45:20+00:00`)
- **[F18]** Primary pool age = `233.2 days` (raw: `5595.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-20T03:45:20+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `75.27x` (raw: `75.27`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-20T03:45:20+00:00`)
- **[F20]** Top 10 holders combined share = `60.34%` (raw: `60.34`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-20T03:45:21+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `60.34%` (raw: `60.34`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-20T03:45:21+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-20T03:45:21+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-20T03:45:21+00:00`)
- **[F24]** Drawdown from 30-day high = `-16.86%` (raw: `-16.86`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-20T03:45:21+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.47x` (raw: `3.47`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-20T03:45:21+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-20T03:45:20+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-20T03:45:20+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:45:21+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:45:21+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:45:21+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$59.2778` (raw: `59.277847`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-20T03:45:21+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.00%` (raw: `-0.0`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-20T03:45:21+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `0.0000%` (raw: `0.0`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-20T03:45:21+00:00`)
- **[I01]** CoinGecko AI Insight: Solana Launches Public Testnet for Post-Quantum Signing (posted `2026-12-20T00:55:50.774951Z`)
- **[I02]** CoinGecko AI Insight: SOL surpasses $60, SOL rises 3.6% (posted `2026-12-20T00:55:50.748715Z`)
- **[I03]** CoinGecko AI Insight: Solana Successfully Tests Post-Quantum Transaction Signing on Edgenet (posted `2026-12-19T16:55:37.950737Z`)
- **[I04]** CoinGecko AI Insight: Solana Futures Open Interest Rises, SOL surges 6% (posted `2026-12-19T16:55:37.926177Z`)
- **[I05]** CoinGecko AI Insight: Solana Addresses Post-Quantum Migration Challenges and Progress (posted `2026-12-19T10:56:03.962528Z`)
- **[N01]** News (The Defiant): Solana Opens Public Testnet for Post-Quantum Signing — https://thedefiant.io/news/blockchains/solana-opens-public-testnet-for-post-quantum-signing
- **[N02]** News (TechFlow): SOL breaks through $60, up 3.62% over the past 24 hours — https://www.techflowpost.com/en-US/newsletter/150531/sol-60-24-3-62
- **[N03]** News (COINTURK NEWS): SEC and major firms accelerate tokenized stocks, $4.2 billion Bullish deal advances — https://en.coin-turk.com/sec-and-major-firms-accelerate-tokenized-stocks-4-2-billion-bullish-deal-advances/?utm_source=rss&utm_medium=rss&utm_campaign=sec-and-major-firms-accelerate-tokenized-stocks-4-2-billion-bullish-deal-advances
- **[N04]** News (CoinGape): Solana Price Outlook as Cup and Handle Breakout Gains Momentum: Is $80 Next? — https://coingape.com/markets/solana-price-outlook-as-cup-and-handle-breakout-gains-momentum-is-80-next/
- **[N05]** News (COINTURK NEWS): Solana sets February 2027 for early post-quantum upgrade, Liu highlights blockchain-AI synergy — https://en.coin-turk.com/solana-sets-february-2027-for-early-post-quantum-upgrade-liu-highlights-blockchain-ai-synergy/?utm_source=rss&utm_medium=rss&utm_campaign=solana-sets-february-2027-for-early-post-quantum-upgrade-liu-highlights-blockchain-ai-synergy

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
