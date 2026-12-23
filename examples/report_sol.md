# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-23T04:53:02+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $58.6649 [F07] with $1.84B [F08] in 24h DEX volume across $25.12M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.60% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$58.6649** [F07]; WSOL onchain 24h DEX volume (USD): **$1.84B** [F08]; WSOL onchain Single-sided token reserve across pools: **$4.16B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$25.12M** [F14]; Primary pool liquidity (orca): **$14.89M** [F15]; Primary pool 24h price change: **+1.19%** [F16]; Primary pool 24h buy transaction share: **45.1% (46,088 buys / 56,045 sells)** [F17]; Primary pool age: **236.2 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **73.23x** [F19].
- **Holders:** Top 10 holders combined share: **59.60%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.60%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$72.4762** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-16.70%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.69x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$58.6667** [F31]; Jupiter quote vs CoinGecko spot price gap: **-0.16%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0002%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** FTX/Alameda Transfers 250,000 SOL to Wintermute — FTX/Alameda Research, under liquidation, transferred approximately 250,000 SOL, valued at $14.84 million, to Wintermute on December 23.
- **CoinGecko AI Insight [I02]:** Blackrock, Vaneck, Wellington Solana Funds Earn AAA Ratings — Blackrock, Vaneck, and Wellington Management's tokenized Solana investment funds received AAA ratings after independent risk assessments of eleven products.
- **CoinGecko AI Insight [I03]:** Solana Breaks $60 Mark, SOL surges 5% — Solana (SOL) surpassed $60, reaching $60.00, and recorded a 4.84% increase over 24 hours, based on HTX market data reported by TechFlow.
- **News [N01] (Lookonchain):** FTX/Alameda Research deposits 250,000 $SOL ($14.84M) to Wintermute
- **News [N02] (Lookonchain):** FTX and Alameda Research deposited 250,000 SOL tokens into Wintermute two hours ago.
- **News [N03] (PANews (EN)):** Kamino Co-founder: Protocol Endured 168 Hours of Continuous AI Agent Swarm Attacks, Blocking 74 Million Requests

## Risks and Unknowns
- Filtered 14 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$58.7600** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$35.05B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$37.59B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$3.44B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **596.47M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.97%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$58.6649** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.84B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.16B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,973,615** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.60%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$25.12M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.89M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+1.19%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **45.1% (46,088 buys / 56,045 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **236.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **73.23x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.60%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.60%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-16.70%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.69x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$58.6667** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.16%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0002%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $25,123,745 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.60% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5668.9h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 73.23x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.16% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.89M | $97.71M | 2026-05-01 |
| ZEC / SOL | orca | $4.69M | $39.30M | 2026-05-09 |
| SOL / USDC | raydium-clmm | $5.21M | $22.91M | 2026-05-01 |
| QUANTAPAWS / SOL | pumpswap | $179.98K | $22.75M | 2026-12-22 |
| USQR / SOL | pumpswap | $146.51K | $18.60M | 2026-12-22 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 16: number '14' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 16: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 16: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 8 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 10: claimed '$14.84M', does not match cited source(s): [I01]=context_item.
-   -> VALUE_MISMATCH: Line 10: claimed '2.38M', does not match cited source(s): [I04]=context_item.
-   -> VALUE_MISMATCH: Line 10: claimed '$50.00B', does not match cited source(s): [I05]=context_item.
-   -> VALUE_MISMATCH: Line 10: claimed '$25.00B', does not match cited source(s): [I05]=context_item.
-   -> VALUE_MISMATCH: Line 10: claimed '74.00M', does not match cited source(s): [N03]=context_item.
-   -> ... and 3 more issue(s) omitted for brevity.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$58.7600` (raw: `58.76`) — `GET /coins/solana` (as of `2026-12-23T04:53:02+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$35.05B` (raw: `35049218439.0`) — `GET /coins/solana` (as of `2026-12-23T04:53:02+00:00`)
- **[F03]** Native SOL FDV (USD) = `$37.59B` (raw: `37591473462.0`) — `GET /coins/solana` (as of `2026-12-23T04:53:02+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$3.44B` (raw: `3441670185.0`) — `GET /coins/solana` (as of `2026-12-23T04:53:02+00:00`)
- **[F05]** Native SOL circulating supply = `596.47M SOL` (raw: `596472773.95`) — `GET /coins/solana` (as of `2026-12-23T04:53:02+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.97%` (raw: `-79.97`) — `GET /coins/solana` (as of `2026-12-23T04:53:02+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$58.6649` (raw: `58.6649475956`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-23T04:53:02+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.84B` (raw: `1839743496.86015`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-23T04:53:02+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.16B` (raw: `4158088268.6850495`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-23T04:53:02+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-23T04:53:02+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-23T04:53:02+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,973,615` (raw: `3973615`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-23T04:53:02+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.60%` (raw: `59.6001`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-23T04:53:02+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$25.12M` (raw: `25123744.88`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-23T04:53:02+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.89M` (raw: `14888936.58`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-23T04:53:02+00:00`)
- **[F16]** Primary pool 24h price change = `+1.19%` (raw: `1.19`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-23T04:53:02+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `45.1% (46,088 buys / 56,045 sells)` (raw: `45.1`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-23T04:53:02+00:00`)
- **[F18]** Primary pool age = `236.2 days` (raw: `5668.9`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-23T04:53:02+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `73.23x` (raw: `73.23`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-23T04:53:02+00:00`)
- **[F20]** Top 10 holders combined share = `59.60%` (raw: `59.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-23T04:53:03+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.60%` (raw: `59.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-23T04:53:03+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-23T04:53:03+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-23T04:53:03+00:00`)
- **[F24]** Drawdown from 30-day high = `-16.70%` (raw: `-16.7`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-23T04:53:03+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.69x` (raw: `3.69`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-23T04:53:03+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-23T04:53:02+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-23T04:53:02+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:53:03+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:53:03+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T04:53:03+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$58.6667` (raw: `58.666743`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-23T04:53:03+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.16%` (raw: `-0.16`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-23T04:53:03+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0002%` (raw: `-0.0002`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-23T04:53:03+00:00`)
- **[I01]** CoinGecko AI Insight: FTX/Alameda Transfers 250,000 SOL to Wintermute (posted `2026-12-23T01:56:20.994931Z`)
- **[I02]** CoinGecko AI Insight: Blackrock, Vaneck, Wellington Solana Funds Earn AAA Ratings (posted `2026-12-23T01:56:20.957988Z`)
- **[I03]** CoinGecko AI Insight: Solana Breaks $60 Mark, SOL surges 5% (posted `2026-12-22T21:55:53.406626Z`)
- **[I04]** CoinGecko AI Insight: Solana Tokenized-Stock Holders Reach All-Time High (posted `2026-12-22T20:56:03.441674Z`)
- **[I05]** CoinGecko AI Insight: Solana Foundation Sets Ambitious 2027 RWA and Stablecoin Targets (posted `2026-12-22T20:56:03.410457Z`)
- **[N01]** News (Lookonchain): FTX/Alameda Research deposits 250,000 $SOL ($14.84M) to Wintermute — https://lookonchain.com/feeds/87226
- **[N02]** News (Lookonchain): FTX and Alameda Research deposited 250,000 SOL tokens into Wintermute two hours ago. — https://lookonchain.com/feeds/87228
- **[N03]** News (PANews (EN)): Kamino Co-founder: Protocol Endured 168 Hours of Continuous AI Agent Swarm Attacks, Blocking 74 Million Requests — https://www.panewslab.com/en/articles/01a2a0e7-8aa1-710c-b61a-3e617e689fb1
- **[N04]** News (TechFlow): Amid Wild Fluctuations in On-Chain Lending Rates, How Has Flowdesk Built Itself Into the "Fixed-Rate Bank" for Institutions? — https://www.techflowpost.com/en-US/article/36348/lighters-perp-share-doubled-in-six
- **[N05]** News (TechFlow): When on-chain lending rates surge from 3.4% to 15% within two days, how does Flowdesk lock in financing costs for institutions? — https://www.techflowpost.com/en-US/article/36346/flowdesk-fixed-rate-four-markets

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
