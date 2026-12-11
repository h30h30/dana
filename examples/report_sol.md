# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-11T13:48:13+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $57.3798 [F07] with $2.04B [F08] in 24h DEX volume across $14.27M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.58% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$57.3798** [F07]; WSOL onchain 24h DEX volume (USD): **$2.04B** [F08]; WSOL onchain Single-sided token reserve across pools: **$15.66B** [F09].
- **Liquidity & Pools:** Top 3 pools combined liquidity: **$14.27M** [F14]; Primary pool liquidity (orca): **$14.04M** [F15]; Primary pool 24h price change: **-4.98%** [F16]; Primary pool 24h buy transaction share: **49.3% (36,229 buys / 37,224 sells)** [F17]; Primary pool age: **224.6 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **143.15x** [F19].
- **Holders:** Top 10 holders combined share: **59.58%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.58%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$83.2429** [F22]; 30-day Native SOL low close: **$56.5745** [F23]; Drawdown from 30-day high: **-30.38%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.46x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$57.1041** [F31]; Jupiter quote vs CoinGecko spot price gap: **-0.08%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0004%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Solana Foundation Adds gRPC Benchmarking to Solana Data — The Solana Foundation introduced a gRPC tab on Solana Data, enabling users to compare streaming provider speeds across regions. Helius built the benchmark code.
- **CoinGecko AI Insight [I02]:** PancakeSwap App Launches on Solana with Zero Fees — PancakeSwap's app is now live on Solana, enabling users to swap Solana tokens. The platform offers zero app fees for these swaps.
- **CoinGecko AI Insight [I03]:** EFG Bank Pilots Tokenized Products on Solana Blockchain — EFG Bank completed pilot trades of tokenized products on the Solana blockchain. This development was reported by Crypto Briefing.
- **News [N01] (Crypto Briefing):** Bitget Wallet, Frontier partnership brings Solana rewards to 100M+ users
- **News [N02] (U.Today):** Bitcoin ETFs Bleed, Ethereum, Solana, XRP Ride $40 Billion RWA Boom: Main Crypto News This Morning
- **News [N03] (The Defiant):** Jupiter Lend Plans Loans Against Tokenized Bullish Shares

## Risks and Unknowns
- Filtered 17 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$57.1500** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$33.96B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$36.53B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.36B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **594.18M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.51%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$57.3798** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$2.04B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$15.66B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,920,226** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.58%** | Direct API |
| `[F14]` | liquidity | Top 3 pools combined liquidity | **$14.27M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.04M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-4.98%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **49.3% (36,229 buys / 37,224 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **224.6 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **143.15x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.58%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.58%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$83.2429** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$56.5745** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-30.38%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.46x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$57.1041** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.08%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0004%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $14,271,362 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.58% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5389.8h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 143.15x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.08% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.04M | $55.96M | 2026-05-01 |
| SOL / USDC | humidifi | $95.48K | $35.75M | 2026-05-01 |
| PUMPCHAN / SOL | pumpswap | $133.25K | $15.37M | 2026-12-10 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 14: number '17' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 14: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 14: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 3 issue(s); activating deterministic fallback:
-   -> UNGROUNDED_NUMBER: Line 14: number '17' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 14: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 14: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$57.1500` (raw: `57.15`) — `GET /coins/solana` (as of `2026-12-11T13:48:13+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$33.96B` (raw: `33959878879.0`) — `GET /coins/solana` (as of `2026-12-11T13:48:13+00:00`)
- **[F03]** Native SOL FDV (USD) = `$36.53B` (raw: `36525690449.0`) — `GET /coins/solana` (as of `2026-12-11T13:48:13+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.36B` (raw: `2356588853.0`) — `GET /coins/solana` (as of `2026-12-11T13:48:13+00:00`)
- **[F05]** Native SOL circulating supply = `594.18M SOL` (raw: `594180720.66`) — `GET /coins/solana` (as of `2026-12-11T13:48:13+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.51%` (raw: `-80.51`) — `GET /coins/solana` (as of `2026-12-11T13:48:13+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$57.3798` (raw: `57.3798260666`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-11T13:48:13+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$2.04B` (raw: `2042957178.43419`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-11T13:48:13+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$15.66B` (raw: `15660465833.401619`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-11T13:48:13+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-11T13:48:13+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-11T13:48:13+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,920,226` (raw: `3920226`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-11T13:48:13+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.58%` (raw: `59.5754`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-11T13:48:13+00:00`)
- **[F14]** Top 3 pools combined liquidity = `$14.27M` (raw: `14271361.77`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 3 pools)` (as of `2026-12-11T13:48:14+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.04M` (raw: `14042636.29`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-11T13:48:14+00:00`)
- **[F16]** Primary pool 24h price change = `-4.98%` (raw: `-4.98`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-11T13:48:14+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `49.3% (36,229 buys / 37,224 sells)` (raw: `49.3`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-11T13:48:14+00:00`)
- **[F18]** Primary pool age = `224.6 days` (raw: `5389.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-11T13:48:14+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `143.15x` (raw: `143.15`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-11T13:48:13+00:00`)
- **[F20]** Top 10 holders combined share = `59.58%` (raw: `59.58`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-11T13:48:14+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.58%` (raw: `59.58`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-11T13:48:14+00:00`)
- **[F22]** 30-day Native SOL high close = `$83.2429` (raw: `83.24287362653438`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-11T13:48:14+00:00`)
- **[F23]** 30-day Native SOL low close = `$56.5745` (raw: `56.5745236876818`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-11T13:48:14+00:00`)
- **[F24]** Drawdown from 30-day high = `-30.38%` (raw: `-30.38`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-11T13:48:14+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.46x` (raw: `3.46`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-11T13:48:14+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-11T13:48:13+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-11T13:48:13+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-11T13:48:14+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-11T13:48:14+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-11T13:48:14+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$57.1041` (raw: `57.104067`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-11T13:48:15+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.08%` (raw: `-0.08`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-11T13:48:15+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0004%` (raw: `-0.0004`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-11T13:48:15+00:00`)
- **[I01]** CoinGecko AI Insight: Solana Foundation Adds gRPC Benchmarking to Solana Data (posted `2026-12-11T11:56:02.569663Z`)
- **[I02]** CoinGecko AI Insight: PancakeSwap App Launches on Solana with Zero Fees (posted `2026-12-11T11:56:02.516572Z`)
- **[I03]** CoinGecko AI Insight: EFG Bank Pilots Tokenized Products on Solana Blockchain (posted `2026-12-11T09:55:53.772401Z`)
- **[I04]** CoinGecko AI Insight: Solana Spot ETFs Record $6.8 Million in Net Inflows (posted `2026-12-11T05:55:46.008369Z`)
- **[I05]** CoinGecko AI Insight: ZETA Token Launches on Solana for Private AI (posted `2026-12-11T03:56:15.076379Z`)
- **[N01]** News (Crypto Briefing): Bitget Wallet, Frontier partnership brings Solana rewards to 100M+ users — https://cryptobriefing.com/bitget-wallet-frontier-partnership-brings-solana-rewards-to-100m-users/
- **[N02]** News (U.Today): Bitcoin ETFs Bleed, Ethereum, Solana, XRP Ride $40 Billion RWA Boom: Main Crypto News This Morning — https://u.today/bitcoin-etfs-bleed-ethereum-solana-xrp-ride-40-billion-rwa-boom-main-crypto-news-this-morning
- **[N03]** News (The Defiant): Jupiter Lend Plans Loans Against Tokenized Bullish Shares — https://thedefiant.io/news/defi/jupiter-lend-plans-loans-against-tokenized-bullish-shares
- **[N04]** News (Crypto Briefing): PhoenixTrade overtakes GMTrade as Solana’s largest perp DEX by open interest — https://cryptobriefing.com/phoenixtrade-overtakes-gmtrade-solana-perp-dex/
- **[N05]** News (COINTURK NEWS): S&P Dow Jones Indices to adopt Kaiko Benchmark Reference Rates for crypto indices in 2026 — https://en.coin-turk.com/sp-dow-jones-indices-to-adopt-kaiko-benchmark-reference-rates-for-crypto-indices-in-2026/?utm_source=rss&utm_medium=rss&utm_campaign=sp-dow-jones-indices-to-adopt-kaiko-benchmark-reference-rates-for-crypto-indices-in-2026

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
