# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-10T13:07:34+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $60.0379 [F07] with $2.17B [F08] in 24h DEX volume across $17.37M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.38% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$60.0379** [F07]; WSOL onchain 24h DEX volume (USD): **$2.17B** [F08]; WSOL onchain Single-sided token reserve across pools: **$16.06B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$17.37M** [F14]; Primary pool liquidity (orca): **$14.49M** [F15]; Primary pool 24h price change: **-2.67%** [F16]; Primary pool 24h buy transaction share: **47.9% (33,944 buys / 36,889 sells)** [F17]; Primary pool age: **223.5 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **125.02x** [F19].
- **Holders:** Top 10 holders combined share: **59.38%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.38%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$83.2723** [F22]; 30-day Native SOL low close: **$56.5745** [F23]; Drawdown from 30-day high: **-25.11%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.31x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$60.0927** [F31]; Jupiter quote vs CoinGecko spot price gap: **-0.23%** [F32]; Jupiter reported price impact ($1,000 buy): **0.0000%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Significant SOL Long Positions Liquidated Near $60 — Multiple Solana long positions were liquidated as SOL traded near $60. Liquidations included $205,000 at $60.09 and $117,000 at $59.72.
- **CoinGecko AI Insight [I02]:** Solana Anticipates Major Post-Quantum Security Upgrades by 2027 — Solana is preparing for significant post-quantum security upgrades scheduled for 2027. This development aims to enhance the network's long-term resilience and security.
- **CoinGecko AI Insight [I03]:** Core3 Portfolio Reduces Solana Weighting by 9.4% — On December 9, the Core3 model portfolio decreased Solana's weighting by 9.4 percentage points, bringing its allocation to 22.9%. This indicates a shift in portfolio strategy.
- **News [N01] (Lookonchain):** BitGo to launch AI security service to help crypto institutions identify vulnerabilities and prevent cyber attacks.
- **News [N02] (Coin Muhendisi):** Critical Warning on Solana: The Risk of Dropping to $50 Is on the Horizon!
- **News [N03] (Crypto Briefing):** Global stablecoin supply rebounds $2.71 billion from Dec. 6 low, Solana adds $1.25 billion

## Risks and Unknowns
- Filtered 10 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$60.2300** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$35.77B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$38.49B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$3.64B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **593.92M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.47%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$60.0379** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$2.17B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$16.06B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,914,724** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.38%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$17.37M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.49M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-2.67%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **47.9% (33,944 buys / 36,889 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **223.5 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **125.02x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.38%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.38%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$83.2723** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$56.5745** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-25.11%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.31x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$60.0927** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.23%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0000%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $17,371,535 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.38% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5365.1h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 125.02x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.23% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.49M | $79.51M | 2026-05-01 |
| GTA 7 VII / SOL | pumpswap | $187.65K | $50.94M | 2026-12-10 |
| GTA 7 VII / SOL | pumpswap | $72.67K | $20.96M | 2026-12-09 |
| SOL / USDC | humidifi | $98.97K | $19.17M | 2026-05-01 |
| SOL / USDC | meteora | $2.52M | $18.47M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 12: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 12: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Repair attempt 2 still had 2 issue(s); activating deterministic fallback:
-   -> UNGROUNDED_NUMBER: Line 12: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 12: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$60.2300` (raw: `60.23`) — `GET /coins/solana` (as of `2026-12-10T13:07:34+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$35.77B` (raw: `35771109481.0`) — `GET /coins/solana` (as of `2026-12-10T13:07:34+00:00`)
- **[F03]** Native SOL FDV (USD) = `$38.49B` (raw: `38486956625.0`) — `GET /coins/solana` (as of `2026-12-10T13:07:34+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$3.64B` (raw: `3641938864.0`) — `GET /coins/solana` (as of `2026-12-10T13:07:34+00:00`)
- **[F05]** Native SOL circulating supply = `593.92M SOL` (raw: `593920839.01`) — `GET /coins/solana` (as of `2026-12-10T13:07:34+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.47%` (raw: `-79.47`) — `GET /coins/solana` (as of `2026-12-10T13:07:34+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$60.0379` (raw: `60.037917733`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-10T13:07:34+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$2.17B` (raw: `2171717975.80473`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-10T13:07:34+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$16.06B` (raw: `16055411368.819149`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-10T13:07:34+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-10T13:07:35+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-10T13:07:35+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,914,724` (raw: `3914724`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-10T13:07:35+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.38%` (raw: `59.3809`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-10T13:07:35+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$17.37M` (raw: `17371534.88`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-10T13:07:35+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.49M` (raw: `14493185.72`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-10T13:07:35+00:00`)
- **[F16]** Primary pool 24h price change = `-2.67%` (raw: `-2.67`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-10T13:07:35+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `47.9% (33,944 buys / 36,889 sells)` (raw: `47.9`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-10T13:07:35+00:00`)
- **[F18]** Primary pool age = `223.5 days` (raw: `5365.1`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-10T13:07:35+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `125.02x` (raw: `125.02`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-10T13:07:34+00:00`)
- **[F20]** Top 10 holders combined share = `59.38%` (raw: `59.38`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-10T13:07:35+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.38%` (raw: `59.38`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-10T13:07:35+00:00`)
- **[F22]** 30-day Native SOL high close = `$83.2723` (raw: `83.2723261776519`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-10T13:07:35+00:00`)
- **[F23]** 30-day Native SOL low close = `$56.5745` (raw: `56.5745236876818`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-10T13:07:35+00:00`)
- **[F24]** Drawdown from 30-day high = `-25.11%` (raw: `-25.11`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-10T13:07:35+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.31x` (raw: `3.31`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-10T13:07:35+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-10T13:07:34+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-10T13:07:34+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:07:35+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:07:35+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:07:35+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$60.0927` (raw: `60.092728`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-10T13:07:36+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.23%` (raw: `-0.23`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-10T13:07:36+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `0.0000%` (raw: `0.0`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-10T13:07:36+00:00`)
- **[I01]** CoinGecko AI Insight: Significant SOL Long Positions Liquidated Near $60 (posted `2026-12-10T08:56:07.465539Z`)
- **[I02]** CoinGecko AI Insight: Solana Anticipates Major Post-Quantum Security Upgrades by 2027 (posted `2026-12-10T08:56:07.442915Z`)
- **[I03]** CoinGecko AI Insight: Core3 Portfolio Reduces Solana Weighting by 9.4% (posted `2026-12-10T08:56:07.419560Z`)
- **[I04]** CoinGecko AI Insight: ZetaLabs Launches on Solana, Initiates ZETA Token Migration (posted `2026-12-10T02:56:05.567903Z`)
- **[I05]** CoinGecko AI Insight: Solana Mainnet to Require sBPFv3 for New Program Deployments (posted `2026-12-10T02:56:05.536576Z`)
- **[N01]** News (Lookonchain): BitGo to launch AI security service to help crypto institutions identify vulnerabilities and prevent cyber attacks. — https://lookonchain.com/feeds/85214
- **[N02]** News (Coin Muhendisi): Critical Warning on Solana: The Risk of Dropping to $50 Is on the Horizon! — https://coinmuhendisi.com/blog/solanada-kritik-uyari-50-dolar-riski-gundemde/
- **[N03]** News (Crypto Briefing): Global stablecoin supply rebounds $2.71 billion from Dec. 6 low, Solana adds $1.25 billion — https://cryptobriefing.com/stablecoin-supply-rebounds-solana-gains/
- **[N04]** News (PANews (EN)): Forward Industries Borrows $141.4M in Zero-Interest Loans Against ~2.89M SOL to Repay Existing Debt — https://www.panewslab.com/en/articles/01a25fe2-784e-7111-a6ec-2c00e7079d09
- **[N05]** News (Crypto Briefing): Bitcoin and Ether spot ETFs log inflows while Solana funds see outflows — https://cryptobriefing.com/bitcoin-ether-etf-inflows-solana-outflows/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
