# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-19T16:33:56+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $60.3311 [F07] with $1.59B [F08] in 24h DEX volume across $26.25M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 60.21% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$60.3311** [F07]; WSOL onchain 24h DEX volume (USD): **$1.59B** [F08]; WSOL onchain Single-sided token reserve across pools: **$4.17B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$26.25M** [F14]; Primary pool liquidity (orca): **$15.10M** [F15]; Primary pool 24h price change: **+6.19%** [F16]; Primary pool 24h buy transaction share: **45.2% (32,919 buys / 39,840 sells)** [F17]; Primary pool age: **232.7 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **60.39x** [F19].
- **Holders:** Top 10 holders combined share: **60.21%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **60.21%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$73.0684** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-21.05%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.47x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$60.2383** [F31]; Jupiter quote vs CoinGecko spot price gap: **-0.00%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0003%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Solana Addresses Post-Quantum Migration Challenges and Progress — Aptos CEO raised concerns about Solana's post-quantum migration. Solana co-founder countered, stating testing is underway, with a key registry planned for March 2027.
- **CoinGecko AI Insight [I02]:** SOL surpasses $60, SOL surges 9% — Solana's native token, SOL, broke through the $60 mark, currently trading at $60.00. It experienced a 9.09% increase in the last 24 hours.
- **CoinGecko AI Insight [I03]:** Corda connects, SOL surges 8% — The Corda Foundation announced its connection with Solana for internet capital markets, citing Solana's technology and agility as key reasons for the collaboration.
- **News [N01] (CoinDesk):** Auditor downgraded pricing flaw 5 months before it cost Hylo depositors $9.9 million
- **News [N02] (Lookonchain):** Analysis: Gala Bridge loses around $5.8 million in a hack, suspected to involve the same hacker behind the Fusionist cross-chain bridge attack.
- **News [N03] (TechFlow):** Solana Labs co-founder proposes AI Agent task scheduling rules, requiring complex tasks to be broken down and submitted in phases.

## Risks and Unknowns
- Filtered 15 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$60.2400** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$35.90B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$38.54B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$3.16B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.76M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.46%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$60.3311** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.59B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.17B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,956,811** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **60.21%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$26.25M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$15.10M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+6.19%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **45.2% (32,919 buys / 39,840 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **232.7 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **60.39x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **60.21%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **60.21%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$73.0684** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-21.05%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.47x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$60.2383** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.00%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $26,252,402 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 60.21% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5584.6h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 60.39x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.00% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $15.10M | $74.92M | 2026-05-01 |
| SOL / USDC | raydium-clmm | $5.17M | $16.81M | 2026-05-01 |
| SOL / USDC | meteora | $2.28M | $11.74M | 2026-05-01 |
| USWR / SOL | pumpswap | $406.81K | $11.47M | 2026-12-19 |
| WETH / SOL | orca | $3.29M | $10.78M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> VALUE_MISMATCH: Line 8: claimed '$3.91B', does not match cited source(s): [I02]=context_item, [I02]=context_item, [I05]=context_item.
-   -> UNGROUNDED_NUMBER: Line 14: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 14: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 3 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 8: claimed '$3.91B', does not match cited source(s): [I04]=context_item.
-   -> VALUE_MISMATCH: Line 14: claimed '$100M', does not match cited source(s): [RISK]=0/100.
-   -> VALUE_MISMATCH: Line 14: claimed '$1k', does not match cited source(s): [RISK]=0/100.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$60.2400` (raw: `60.24`) — `GET /coins/solana` (as of `2026-12-19T16:33:56+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$35.90B` (raw: `35896926380.0`) — `GET /coins/solana` (as of `2026-12-19T16:33:56+00:00`)
- **[F03]** Native SOL FDV (USD) = `$38.54B` (raw: `38535925584.0`) — `GET /coins/solana` (as of `2026-12-19T16:33:56+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$3.16B` (raw: `3158137123.0`) — `GET /coins/solana` (as of `2026-12-19T16:33:56+00:00`)
- **[F05]** Native SOL circulating supply = `595.76M SOL` (raw: `595758436.51`) — `GET /coins/solana` (as of `2026-12-19T16:33:56+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.46%` (raw: `-79.46`) — `GET /coins/solana` (as of `2026-12-19T16:33:56+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$60.3311` (raw: `60.3311364006`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-19T16:33:56+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.59B` (raw: `1585376492.89711`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-19T16:33:56+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.17B` (raw: `4165337591.0457144`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-19T16:33:56+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-19T16:33:56+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-19T16:33:56+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,956,811` (raw: `3956811`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-19T16:33:56+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `60.21%` (raw: `60.2055`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-19T16:33:56+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$26.25M` (raw: `26252402.13`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-19T16:33:56+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$15.10M` (raw: `15096670.46`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-19T16:33:56+00:00`)
- **[F16]** Primary pool 24h price change = `+6.19%` (raw: `6.19`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-19T16:33:56+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `45.2% (32,919 buys / 39,840 sells)` (raw: `45.2`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-19T16:33:56+00:00`)
- **[F18]** Primary pool age = `232.7 days` (raw: `5584.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-19T16:33:56+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `60.39x` (raw: `60.39`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-19T16:33:56+00:00`)
- **[F20]** Top 10 holders combined share = `60.21%` (raw: `60.21`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-19T16:33:56+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `60.21%` (raw: `60.21`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-19T16:33:56+00:00`)
- **[F22]** 30-day Native SOL high close = `$73.0684` (raw: `73.06839267860859`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-19T16:33:56+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-19T16:33:56+00:00`)
- **[F24]** Drawdown from 30-day high = `-21.05%` (raw: `-21.05`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-19T16:33:56+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.47x` (raw: `3.47`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-19T16:33:56+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-19T16:33:56+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-19T16:33:56+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:33:57+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:33:57+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:33:57+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$60.2383` (raw: `60.238316`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-19T16:33:57+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.00%` (raw: `-0.0`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-19T16:33:57+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-19T16:33:57+00:00`)
- **[I01]** CoinGecko AI Insight: Solana Addresses Post-Quantum Migration Challenges and Progress (posted `2026-12-19T10:56:03.962528Z`)
- **[I02]** CoinGecko AI Insight: SOL surpasses $60, SOL surges 9% (posted `2026-12-19T10:56:03.934481Z`)
- **[I03]** CoinGecko AI Insight: Corda connects, SOL surges 8% (posted `2026-12-19T10:56:03.910047Z`)
- **[I04]** CoinGecko AI Insight: Solana's TVL Highly Concentrated in Jupiter and Kamino Apps (posted `2026-12-19T06:55:57.675947Z`)
- **[I05]** CoinGecko AI Insight: Solana breaches $60, SOL rises 8% (posted `2026-12-19T04:55:41.499678Z`)
- **[N01]** News (CoinDesk): Auditor downgraded pricing flaw 5 months before it cost Hylo depositors $9.9 million — https://www.coindesk.com/business/2026/12/19/auditor-downgraded-pricing-flaw-5-months-before-it-cost-hylo-depositors-usd9-9-million
- **[N02]** News (Lookonchain): Analysis: Gala Bridge loses around $5.8 million in a hack, suspected to involve the same hacker behind the Fusionist cross-chain bridge attack. — https://lookonchain.com/feeds/86726
- **[N03]** News (TechFlow): Solana Labs co-founder proposes AI Agent task scheduling rules, requiring complex tasks to be broken down and submitted in phases. — https://www.techflowpost.com/en-US/newsletter/150517/solanalabs-co-founder-ai-agent-task-scheduling-rules-split-phased
- **[N04]** News (PANews (EN)): Solana Co-founder Proposes AI Agent Task Scheduling Rules, Requiring Task Splitting and Staged Checkpoints — https://www.panewslab.com/en/articles/01a28e78-7c3e-75b0-8865-9d9a8fb2decf
- **[N05]** News (TechFlow): On-chain Detective Specter: Some fund flows in the Gala attack case overlap with the Fusionist incident, suspected to be the work of the same attacker. — https://www.techflowpost.com/en-US/newsletter/150516/specter-gala-attack-funds-overlap-fusionist-same-attacker

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
