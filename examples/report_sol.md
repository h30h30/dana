# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-23T18:41:11+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $59.5687 [F07] with $1.89B [F08] in 24h DEX volume across $25.74M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.76% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$59.5687** [F07]; WSOL onchain 24h DEX volume (USD): **$1.89B** [F08]; WSOL onchain Single-sided token reserve across pools: **$4.16B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$25.74M** [F14]; Primary pool liquidity (orca): **$15.15M** [F15]; Primary pool 24h price change: **+4.05%** [F16]; Primary pool 24h buy transaction share: **45.1% (48,232 buys / 58,667 sells)** [F17]; Primary pool age: **236.8 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **73.42x** [F19].
- **Holders:** Top 10 holders combined share: **59.76%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.76%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$72.4762** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-16.70%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.69x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$59.6746** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.18%** [F32]; Jupiter reported price impact ($1,000 buy): **0.0000%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Solana Drops to Fourth in Global RWA Market as Stellar Rises — Stellar (XLM) achieved $5 billion in tokenized assets, claiming 12% of the global RWA market. Solana (SOL) subsequently moved to fourth place.
- **CoinGecko AI Insight [I02]:** SOL Strategies Reports C$102.1M Net Loss, Waived Convertible Note Default — Solana treasury company SOL Strategies reported a C$102.1 million net loss for FY2026. A convertible note default was waived, with a C$32.7 million working capital shortfall.
- **CoinGecko AI Insight [I03]:** Solana Foundation Partners with Stage Five for Telecom and Web3 Services — Solana Foundation partnered with South Korea's Stage Five. They will explore stablecoin payments, Web3 mobile plans, and blockchain-based telecommunications services in South Korea.
- **News [N01] (PANews (EN)):** Sei: Sei Labs' New Rust Client Completes Post-Quantum Benchmark With ~80K TPS Without Batching
- **News [N02] (Bitcoin Magazine):** Morgan Stanley Strategist Says Bitcoin Is ‘Somewhat Behind’ on Quantum Prep, but AI and Quantum Risks Don’t Invalidate Digital Assets
- **News [N03] (Bitcoin Sistemi (EN)):** Justin Sun’s TRON Outperforms Bitcoin, Ethereum, and Solana Combined!

## Risks and Unknowns
- Filtered 13 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$59.5700** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$35.53B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$38.11B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$3.73B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **596.47M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.69%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$59.5687** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.89B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.16B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,977,542** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.76%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$25.74M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$15.15M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+4.05%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **45.1% (48,232 buys / 58,667 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **236.8 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **73.42x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.76%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.76%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-16.70%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.69x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$59.6746** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.18%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0000%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $25,744,040 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.76% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5682.7h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 73.42x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.18% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $15.15M | $96.91M | 2026-05-01 |
| ZEC / SOL | orca | $4.68M | $46.84M | 2026-05-09 |
| USOV / SOL | pumpswap | $454.82K | $32.19M | 2026-12-23 |
| SOL / USDC | raydium-clmm | $5.28M | $23.12M | 2026-05-01 |
| Wifmas / SOL | pumpswap | $177.12K | $15.22M | 2026-12-23 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## risks and unknowns.
- Repair attempt 2 still had 2 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.
-   -> UNGROUNDED_NUMBER: Line 7: number '$59.5687' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$59.5700` (raw: `59.57`) — `GET /coins/solana` (as of `2026-12-23T18:41:11+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$35.53B` (raw: `35532437070.0`) — `GET /coins/solana` (as of `2026-12-23T18:41:11+00:00`)
- **[F03]** Native SOL FDV (USD) = `$38.11B` (raw: `38109742221.0`) — `GET /coins/solana` (as of `2026-12-23T18:41:11+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$3.73B` (raw: `3732069743.0`) — `GET /coins/solana` (as of `2026-12-23T18:41:11+00:00`)
- **[F05]** Native SOL circulating supply = `596.47M SOL` (raw: `596472545.69`) — `GET /coins/solana` (as of `2026-12-23T18:41:11+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.69%` (raw: `-79.69`) — `GET /coins/solana` (as of `2026-12-23T18:41:11+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$59.5687` (raw: `59.5687198948`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-23T18:41:11+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.89B` (raw: `1890038183.37872`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-23T18:41:11+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.16B` (raw: `4157705686.9292097`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-23T18:41:11+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-23T18:41:11+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-23T18:41:11+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,977,542` (raw: `3977542`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-23T18:41:11+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.76%` (raw: `59.7611`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-23T18:41:11+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$25.74M` (raw: `25744039.99`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-23T18:41:11+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$15.15M` (raw: `15149214.48`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-23T18:41:11+00:00`)
- **[F16]** Primary pool 24h price change = `+4.05%` (raw: `4.05`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-23T18:41:11+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `45.1% (48,232 buys / 58,667 sells)` (raw: `45.1`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-23T18:41:11+00:00`)
- **[F18]** Primary pool age = `236.8 days` (raw: `5682.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-23T18:41:11+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `73.42x` (raw: `73.42`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-23T18:41:11+00:00`)
- **[F20]** Top 10 holders combined share = `59.76%` (raw: `59.76`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-23T18:41:11+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.76%` (raw: `59.76`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-23T18:41:11+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-23T18:41:11+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-23T18:41:11+00:00`)
- **[F24]** Drawdown from 30-day high = `-16.70%` (raw: `-16.7`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-23T18:41:11+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.69x` (raw: `3.69`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-23T18:41:11+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-23T18:41:11+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-23T18:41:11+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T18:41:12+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T18:41:12+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T18:41:12+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$59.6746` (raw: `59.674558`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-23T18:41:12+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.18%` (raw: `0.18`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-23T18:41:12+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `0.0000%` (raw: `0.0`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-23T18:41:12+00:00`)
- **[I01]** CoinGecko AI Insight: Solana Drops to Fourth in Global RWA Market as Stellar Rises (posted `2026-12-23T12:58:05.981785Z`)
- **[I02]** CoinGecko AI Insight: SOL Strategies Reports C$102.1M Net Loss, Waived Convertible Note Default (posted `2026-12-23T12:58:05.914055Z`)
- **[I03]** CoinGecko AI Insight: Solana Foundation Partners with Stage Five for Telecom and Web3 Services (posted `2026-12-23T12:58:05.852286Z`)
- **[I04]** CoinGecko AI Insight: Solana Draft Proposal SIMD-0674 for Validator Location Registration (posted `2026-12-23T09:56:05.572524Z`)
- **[I05]** CoinGecko AI Insight: Anthropic Cites Solana's Quantumglow Post-Quantum Consensus Design (posted `2026-12-23T06:56:03.150511Z`)
- **[N01]** News (PANews (EN)): Sei: Sei Labs' New Rust Client Completes Post-Quantum Benchmark With ~80K TPS Without Batching — https://www.panewslab.com/en/articles/01a2a41c-5141-7274-998b-7ed4d3f1eb61
- **[N02]** News (Bitcoin Magazine): Morgan Stanley Strategist Says Bitcoin Is ‘Somewhat Behind’ on Quantum Prep, but AI and Quantum Risks Don’t Invalidate Digital Assets — https://bitcoinmagazine.com/news/morgan-stanley-strategist-says-bitcoin
- **[N03]** News (Bitcoin Sistemi (EN)): Justin Sun’s TRON Outperforms Bitcoin, Ethereum, and Solana Combined! — https://en.bitcoinsistemi.com/justin-sun-s-tron-outperforms-bitcoin-ethereum-and-solana-combined/
- **[N04]** News (Benzinga): Charles Schwab Sees 2027 Bitcoin Rebound but Flags Two Risks — https://www.benzinga.com/crypto/cryptocurrency/26/12/64406632/charles-schwab-sees-2027-bitcoin-rebound-but-flags-two-risks?utm_source=coingecko&utm_campaign=partner_feed&utm_medium=referral
- **[N05]** News (TechFlow): Over the past 24 hours, global liquidations totaled $617 million, primarily consisting of short positions. — https://www.techflowpost.com/en-US/newsletter/151018/24h-global-liquidations-617m-usd-short-positions

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
