# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-18T17:25:32+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $55.9732 [F07] with $1.81B [F08] in 24h DEX volume across $19.46M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 58.81% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$55.9732** [F07]; WSOL onchain 24h DEX volume (USD): **$1.81B** [F08]; WSOL onchain Single-sided token reserve across pools: **$4.15B** [F09].
- **Liquidity & Pools:** Top 4 pools combined liquidity: **$19.46M** [F14]; Primary pool liquidity (orca): **$14.23M** [F15]; Primary pool 24h price change: **-2.48%** [F16]; Primary pool 24h buy transaction share: **46.8% (32,534 buys / 37,022 sells)** [F17]; Primary pool age: **231.7 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **92.91x** [F19].
- **Holders:** Top 10 holders combined share: **58.81%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **58.81%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$73.5572** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-23.85%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.59x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$56.8260** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.10%** [F32]; Jupiter reported price impact ($1,000 buy): **0.0002%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** SOL Price Drops Below $55, SOL drops 3% — SOL token price has dropped below $55, currently trading at $54.98. It experienced a 3.33% decline in the past 24 hours.
- **CoinGecko AI Insight [I02]:** Solana Leads Blockchain App Revenue for 28 of 30 Months — Solana has led blockchain application revenue for 28 out of the last 30 months since June 2024, demonstrating strong ecosystem performance.
- **CoinGecko AI Insight [I03]:** Solana Tokenized Stock Holders Surge 23x to 2.35 Million — Solana reports 2.35 million tokenized stock holders, a 23-fold increase this year. This represents 36% of all tokenized stock holders.
- **News [N01] (COINTURK NEWS):** Forward Industries repays $177.5 million margin loan to Galaxy Digital, cuts risk exposure
- **News [N02] (Crypto Briefing):** Yakovenko says quantum-resistant votes would need at most 20 MB/s per Solana validator
- **News [N03] (Crypto Briefing):** Solana’s tokenized spot equity volume hits record $5.91 billion in November 2026

## Risks and Unknowns
- Filtered 16 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$56.7700** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$33.82B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$36.30B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.60B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.71M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.64%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$55.9732** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.81B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.15B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,951,817** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **58.81%** | Direct API |
| `[F14]` | liquidity | Top 4 pools combined liquidity | **$19.46M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.23M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-2.48%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **46.8% (32,534 buys / 37,022 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **231.7 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **92.91x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **58.81%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **58.81%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$73.5572** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-23.85%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.59x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$56.8260** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.10%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0002%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $19,456,318 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 58.81% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5561.4h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 92.91x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.10% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.23M | $57.26M | 2026-05-01 |
| DOOMSDAY / SOL | pumpswap | $11.54K | $16.94M | 2026-12-18 |
| SOL / USDC | raydium-clmm | $5.21M | $16.14M | 2026-05-01 |
| USQR / SOL | pumpswap | $1.19K | $9.08M | 2026-12-17 |

## 4. Agent Execution & Verifier Trace

- Provider warning: gemini:gemini-3.5-flash-lite -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Provider warning: gemini:gemini-3.6-flash -> The read operation timed out
- Provider warning: gemini:gemini-3.8-flash -> The read operation timed out
- No LLM key active or all providers failed; using deterministic grounded renderer.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$56.7700` (raw: `56.77`) — `GET /coins/solana` (as of `2026-12-18T17:25:32+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$33.82B` (raw: `33816601976.0`) — `GET /coins/solana` (as of `2026-12-18T17:25:32+00:00`)
- **[F03]** Native SOL FDV (USD) = `$36.30B` (raw: `36302346928.0`) — `GET /coins/solana` (as of `2026-12-18T17:25:32+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.60B` (raw: `2603552762.0`) — `GET /coins/solana` (as of `2026-12-18T17:25:32+00:00`)
- **[F05]** Native SOL circulating supply = `595.71M SOL` (raw: `595707333.69`) — `GET /coins/solana` (as of `2026-12-18T17:25:32+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.64%` (raw: `-80.64`) — `GET /coins/solana` (as of `2026-12-18T17:25:32+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$55.9732` (raw: `55.9732430307`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-18T17:25:32+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.81B` (raw: `1807592247.36018`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-18T17:25:32+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.15B` (raw: `4154861026.559296`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-18T17:25:32+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-18T17:25:33+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-18T17:25:33+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,951,817` (raw: `3951817`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-18T17:25:33+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `58.81%` (raw: `58.8128`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-18T17:25:33+00:00`)
- **[F14]** Top 4 pools combined liquidity = `$19.46M` (raw: `19456317.86`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 4 pools)` (as of `2026-12-18T17:25:33+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.23M` (raw: `14229362.11`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-18T17:25:33+00:00`)
- **[F16]** Primary pool 24h price change = `-2.48%` (raw: `-2.48`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-18T17:25:33+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `46.8% (32,534 buys / 37,022 sells)` (raw: `46.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-18T17:25:33+00:00`)
- **[F18]** Primary pool age = `231.7 days` (raw: `5561.4`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-18T17:25:33+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `92.91x` (raw: `92.91`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-18T17:25:32+00:00`)
- **[F20]** Top 10 holders combined share = `58.81%` (raw: `58.81`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-18T17:25:33+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `58.81%` (raw: `58.81`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-18T17:25:33+00:00`)
- **[F22]** 30-day Native SOL high close = `$73.5572` (raw: `73.55720706519735`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-18T17:25:33+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-18T17:25:33+00:00`)
- **[F24]** Drawdown from 30-day high = `-23.85%` (raw: `-23.85`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-18T17:25:33+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.59x` (raw: `3.59`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-18T17:25:33+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-18T17:25:32+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-18T17:25:32+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:25:34+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:25:34+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T17:25:34+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$56.8260` (raw: `56.825978`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-18T17:25:34+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.10%` (raw: `0.1`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-18T17:25:34+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `0.0002%` (raw: `0.0002`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-18T17:25:34+00:00`)
- **[I01]** CoinGecko AI Insight: SOL Price Drops Below $55, SOL drops 3% (posted `2026-12-18T14:56:44.088143Z`)
- **[I02]** CoinGecko AI Insight: Solana Leads Blockchain App Revenue for 28 of 30 Months (posted `2026-12-18T14:56:44.066975Z`)
- **[I03]** CoinGecko AI Insight: Solana Tokenized Stock Holders Surge 23x to 2.35 Million (posted `2026-12-18T14:56:44.045240Z`)
- **[I04]** CoinGecko AI Insight: Solana Proposes 22% Staking Reward Cut Over Three Years (posted `2026-12-18T14:56:44.023204Z`)
- **[I05]** CoinGecko AI Insight: South Korea Sentences KOL in Solana-Based Memecoin Rug Pull (posted `2026-12-18T08:56:55.213170Z`)
- **[N01]** News (COINTURK NEWS): Forward Industries repays $177.5 million margin loan to Galaxy Digital, cuts risk exposure — https://en.coin-turk.com/forward-industries-repays-177-5-million-margin-loan-to-galaxy-digital-cuts-risk-exposure/?utm_source=rss&utm_medium=rss&utm_campaign=forward-industries-repays-177-5-million-margin-loan-to-galaxy-digital-cuts-risk-exposure
- **[N02]** News (Crypto Briefing): Yakovenko says quantum-resistant votes would need at most 20 MB/s per Solana validator — https://cryptobriefing.com/yakovenko-solana-quantum-resistant-votes-aptos/
- **[N03]** News (Crypto Briefing): Solana’s tokenized spot equity volume hits record $5.91 billion in November 2026 — https://cryptobriefing.com/solanas-tokenized-spot-equity-volume-hits-record-591-billion-in-november-2026/
- **[N04]** News (BSC News): ZetaChain (ZETA) Puts Chainlink in Charge of Its Ethereum-Solana Bridge — https://bsc.news/news/zetachain-zeta-chainlink-bridge-ethereum-solana?utm_source=coingecko&utm_medium=feed
- **[N05]** News (TechFlow): Solana Co-founder: Post-Quantum Upgrade Bandwidth Requirements Are Under Control, Validators Do Not Require Additional Complex Configuration — https://www.techflowpost.com/en-US/newsletter/150422/solana-cofounder-post-quantum-upgrade-bandwidth-validators-no-complex-config

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
