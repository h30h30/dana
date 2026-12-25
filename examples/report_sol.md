# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-25T04:45:23+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $61.3771 [F07] with $2.54B [F08] in 24h DEX volume across $16.14M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.00% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$61.3771** [F07]; WSOL onchain 24h DEX volume (USD): **$2.54B** [F08]; WSOL onchain Single-sided token reserve across pools: **$4.18B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$16.14M** [F14]; Primary pool liquidity (orca): **$15.55M** [F15]; Primary pool 24h price change: **+3.82%** [F16]; Primary pool 24h buy transaction share: **45.2% (38,744 buys / 47,011 sells)** [F17]; Primary pool age: **238.2 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **157.48x** [F19].
- **Holders:** Top 10 holders combined share: **59.00%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.00%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$72.4762** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-15.55%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.47x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$61.4470** [F31]; Jupiter quote vs CoinGecko spot price gap: **-0.02%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0003%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Major Solana Holder Unwinds Leverage and Repays Kamino Loan — Kyle Samani, a large SOL holder, repaid a Kamino loan with 6.15M USDC, retrieving 284,000 SOL. He has sent 1.559M SOL to exchanges since November 28.
- **CoinGecko AI Insight [I02]:** Solana Treasury Company Reduces Holdings to Repay Debt — Nasdaq-listed SOL Strategies sold approximately 35% of its SOL holdings since September to repay debt, now holding around 302,000 SOL.
- **CoinGecko AI Insight [I03]:** Kyle Samani Unstakes SOL, Sends Millions to FalconX — Kyle Samani unstaked 220,457 SOL, valued at $13.59 million, from Drift and Helius staking pools. Subsequently, 50,062 SOL, worth $3.09 million, was sent to FalconX for sale.
- **News [N01] (BSC News):** Kyle Samani Wallets Send 1.56M Solana (SOL) to Trading Desks
- **News [N02] (TechFlow):** Arthur Hayes’ Latest Interview: Bullish on ZEC, HYPE, ENA, and UNI, Not Buying AI Stocks
- **News [N03] (Lookonchain):** Umbra’s underlying privacy protocol Nimbus completes post-quantum upgrade.

## Risks and Unknowns
- Filtered 13 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$61.4600** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$36.67B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$39.33B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$3.02B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **596.58M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.05%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$61.3771** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$2.54B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.18B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,987,527** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.00%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$16.14M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$15.55M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+3.82%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **45.2% (38,744 buys / 47,011 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **238.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **157.48x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.00%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.00%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-15.55%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.47x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$61.4470** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.02%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $16,141,156 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.00% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5716.8h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 157.48x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.02% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $15.55M | $64.58M | 2026-05-01 |
| FCR / SOL | pumpswap | $3.72K | $61.34M | 2026-12-25 |
| FCR / SOL | pumpswap | $383.59K | $49.48M | 2026-12-25 |
| USFF / SOL | pumpswap | $206.05K | $31.39M | 2026-12-24 |
| USQR / SOL | pumpswap | $2.61K | $27.50M | 2026-12-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 11: number '13' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 11: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 11: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 4 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 8: claimed '$13.59M', does not match cited source(s): [I03]=context_item.
-   -> VALUE_MISMATCH: Line 8: claimed '$3.09M', does not match cited source(s): [I03]=context_item.
-   -> VALUE_MISMATCH: Line 8: claimed '$1.229B', does not match cited source(s): [I05]=context_item.
-   -> VALUE_MISMATCH: Line 8: claimed '$12.42B', does not match cited source(s): [I05]=context_item.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$61.4600` (raw: `61.46`) — `GET /coins/solana` (as of `2026-12-25T04:45:23+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$36.67B` (raw: `36666491074.0`) — `GET /coins/solana` (as of `2026-12-25T04:45:23+00:00`)
- **[F03]** Native SOL FDV (USD) = `$39.33B` (raw: `39326231772.0`) — `GET /coins/solana` (as of `2026-12-25T04:45:23+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$3.02B` (raw: `3017449527.0`) — `GET /coins/solana` (as of `2026-12-25T04:45:23+00:00`)
- **[F05]** Native SOL circulating supply = `596.58M SOL` (raw: `596582409.52`) — `GET /coins/solana` (as of `2026-12-25T04:45:23+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.05%` (raw: `-79.05`) — `GET /coins/solana` (as of `2026-12-25T04:45:23+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$61.3771` (raw: `61.3771205458`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-25T04:45:24+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$2.54B` (raw: `2541860295.47751`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-25T04:45:24+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.18B` (raw: `4176242439.2180614`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-25T04:45:24+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-25T04:45:24+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-25T04:45:24+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,987,527` (raw: `3987527`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-25T04:45:24+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.00%` (raw: `59.0025`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-25T04:45:24+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$16.14M` (raw: `16141155.97`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-25T04:45:24+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$15.55M` (raw: `15545192.24`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-25T04:45:24+00:00`)
- **[F16]** Primary pool 24h price change = `+3.82%` (raw: `3.82`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-25T04:45:24+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `45.2% (38,744 buys / 47,011 sells)` (raw: `45.2`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-25T04:45:24+00:00`)
- **[F18]** Primary pool age = `238.2 days` (raw: `5716.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-25T04:45:24+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `157.48x` (raw: `157.48`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-25T04:45:23+00:00`)
- **[F20]** Top 10 holders combined share = `59.00%` (raw: `59.0`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-25T04:45:24+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.00%` (raw: `59.0`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-25T04:45:24+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-25T04:45:24+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-25T04:45:24+00:00`)
- **[F24]** Drawdown from 30-day high = `-15.55%` (raw: `-15.55`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-25T04:45:24+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.47x` (raw: `3.47`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-25T04:45:24+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-25T04:45:23+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-25T04:45:23+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-25T04:45:25+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-25T04:45:25+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-25T04:45:25+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$61.4470` (raw: `61.446992`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-25T04:45:25+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.02%` (raw: `-0.02`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-25T04:45:25+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-25T04:45:25+00:00`)
- **[I01]** CoinGecko AI Insight: Major Solana Holder Unwinds Leverage and Repays Kamino Loan (posted `2026-12-25T01:56:38.465761Z`)
- **[I02]** CoinGecko AI Insight: Solana Treasury Company Reduces Holdings to Repay Debt (posted `2026-12-25T01:56:38.440962Z`)
- **[I03]** CoinGecko AI Insight: Kyle Samani Unstakes SOL, Sends Millions to FalconX (posted `2026-12-24T21:55:43.027999Z`)
- **[I04]** CoinGecko AI Insight: Solana Reports Major Infrastructure Upgrades and Faster Slots (posted `2026-12-24T16:55:49.462447Z`)
- **[I05]** CoinGecko AI Insight: Solana Dominates Daily DEX Volume Amidst DeFi Concerns (posted `2026-12-24T16:55:49.432183Z`)
- **[N01]** News (BSC News): Kyle Samani Wallets Send 1.56M Solana (SOL) to Trading Desks — https://bsc.news/news/kyle-samani-sol-1-46-million-falconx?utm_source=coingecko&utm_medium=feed
- **[N02]** News (TechFlow): Arthur Hayes’ Latest Interview: Bullish on ZEC, HYPE, ENA, and UNI, Not Buying AI Stocks — https://www.techflowpost.com/en-US/article/36403/watch-v-oh9pv8spcci
- **[N03]** News (Lookonchain): Umbra’s underlying privacy protocol Nimbus completes post-quantum upgrade. — https://lookonchain.com/feeds/87594
- **[N04]** News (TechFlow): Bitget UEX Daily | BTC Once Nears $50,000, US-China Trade Truce Extended for Six Months, Trump Says He Will Sign Chip Restriction Bill (December 25, 2026) — https://www.techflowpost.com/en-US/article/36402/bitget-uex-daily-2026-12-25-btc-50k-trade-truce
- **[N05]** News (Lookonchain): Kyle Samani Dumps Another 100K $SOL; 1.57M $SOL Sold Since Nov 18 — https://lookonchain.com/feeds/87583

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
