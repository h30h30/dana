# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-18T04:00:18+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (41/41 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
Solana (SOL / WSOL) [meta] is trading at a native global spot price of $55.5200 [F01] with a market cap of $33.06B [F02] and fully diluted valuation of $35.49B [F03]. The asset earns an overall risk score of zero out of one hundred [RISK] and an execution guard status of ALLOW [RISK], backed by a GeckoTerminal score of 89.6/100 [F10] and verified metadata [F11]. On-chain mint and freeze authorities are revoked [RISK], and executable routing via Jupiter aligns closely with spot prices [RISK].

## Market, Liquidity & Holder Analysis
Native SOL records a twenty-four-hour global volume (CEX+DEX) of $2.30B [F04] against a circulating supply of 595.65M SOL [F05] and a drawdown of -81.07% [F06] from its all-time high. On-chain WSOL trades at an on-chain spot price of $55.4341 [F07] with twenty-four-hour DEX volume of $1.59B [F08] and single-sided token reserves across pools totaling $4.08B [F09]. Combined liquidity across the top five pools stands at $22.45M [F14], anchored by an Orca primary pool holding $13.80M [F15] in liquidity, a primary pool age of 231.2 days [F18], and a volume-to-liquidity ratio of 70.72x [F19]. Primary pool transaction activity over twenty-four hours shows a price change of +0.06% [F16] and a buy transaction share of 44.9% across 32,701 buys and 40,118 sells [F17]. WSOL features 3,949,616 wrapped token accounts [F12], with the top ten holders controlling 60.12% [F20] of supply, matching the untagged wallet share of 60.12% [F21]. Thirty-day price movement indicates a high close of $73.5572 [F22], a low close of $54.1654 [F23], a drawdown from the thirty-day high of -23.85% [F24], and a peak-to-median daily volume lumpiness ratio of 3.69x [F25]. A one-thousand-dollar USDC buy yields an executable Jupiter price of $55.4649 [F31], representing a price gap of -0.10% [F32] and a negligible price impact of -0.0003% [F33].

## Context & Recent Signals
Ecosystem developments include BlackRock considering Solana ETFs subject to high client demand and market maturity [I01], alongside the USDC Treasury minting 250 million tokens on Solana [I02]. Forward Industries expanded its Solana treasury to nearly 8.48 million SOL alongside quarterly profits of $389.7 million [I03]. Tokenized stock trading is expanding via Sunrise API integrations with RAVN and NoahAI [I04], and Morfi Markets launched following a $2.5 million raise, lifting SOL by seven percent [I05]. News coverage highlights a post-quantum migration review and AI encryption-cracking panic sparking a broader market review [N01] [N02], Drift protocol's v1 refund vault suffering a 540,000 USDC exploit from unclaimed user refunds [N03], broader market sentiment tracking extreme fear [N04], and xStocks adding eighty-eight Hong Kong stocks including Tencent and Xiaomi to Solana [N05].

## Risks and Unknowns
The risk evaluation yielded zero caution or block reasons [RISK], passing checks for liquidity depth ($22,445,290 actual vs $250,000 threshold) [RISK], WSOL holder concentration, pool age (5548.0 hours actual vs 72.0 hour threshold) [RISK], volume-to-liquidity ratios, GeckoTerminal scores (89.6 actual vs 50.0 threshold) [RISK], revoked mint and freeze authorities [RISK], and Jupiter price gaps (-0.10% actual vs 1.5% threshold) [RISK]. Logged unknowns and data gaps: Filtered fourteen anomalous DEX pool(s) with anomalous reserve/volume ratios (greater than one hundred million spoofed TVL or less than one thousand dollars drained liquidity). Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Filtered 14 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$55.5200** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$33.06B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$35.49B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.30B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.65M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-81.07%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$55.4341** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.59B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.08B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,949,616** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **60.12%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$22.45M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$13.80M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+0.06%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **44.9% (32,701 buys / 40,118 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **231.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **70.72x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **60.12%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **60.12%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$73.5572** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-23.85%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.69x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$55.4649** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.10%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $22,445,290 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 60.12% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5548.0h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 70.72x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.10% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $13.80M | $60.97M | 2026-05-01 |
| SOL / USDC | raydium-clmm | $5.10M | $15.89M | 2026-05-01 |
| BITCAT / SOL | pumpswap | $182.57K | $14.20M | 2026-12-18 |
| USQR / SOL | pumpswap | $1.32M | $9.13M | 2026-12-17 |
| SOL / USDC | meteora | $2.05M | $8.15M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (41/41 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$55.5200` (raw: `55.52`) — `GET /coins/solana` (as of `2026-12-18T04:00:18+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$33.06B` (raw: `33063758709.0`) — `GET /coins/solana` (as of `2026-12-18T04:00:18+00:00`)
- **[F03]** Native SOL FDV (USD) = `$35.49B` (raw: `35494084724.0`) — `GET /coins/solana` (as of `2026-12-18T04:00:18+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.30B` (raw: `2303900284.0`) — `GET /coins/solana` (as of `2026-12-18T04:00:18+00:00`)
- **[F05]** Native SOL circulating supply = `595.65M SOL` (raw: `595652255.6`) — `GET /coins/solana` (as of `2026-12-18T04:00:18+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-81.07%` (raw: `-81.07`) — `GET /coins/solana` (as of `2026-12-18T04:00:18+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$55.4341` (raw: `55.434051655`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-18T04:00:18+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.59B` (raw: `1587399836.89785`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-18T04:00:18+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.08B` (raw: `4080973231.939612`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-18T04:00:18+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-18T04:00:18+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-18T04:00:18+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,949,616` (raw: `3949616`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-18T04:00:18+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `60.12%` (raw: `60.1164`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-18T04:00:18+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$22.45M` (raw: `22445289.94`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-18T04:00:18+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$13.80M` (raw: `13801835.82`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-18T04:00:18+00:00`)
- **[F16]** Primary pool 24h price change = `+0.06%` (raw: `0.06`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-18T04:00:18+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `44.9% (32,701 buys / 40,118 sells)` (raw: `44.9`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-18T04:00:18+00:00`)
- **[F18]** Primary pool age = `231.2 days` (raw: `5548.0`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-18T04:00:18+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `70.72x` (raw: `70.72`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-18T04:00:18+00:00`)
- **[F20]** Top 10 holders combined share = `60.12%` (raw: `60.12`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-18T04:00:18+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `60.12%` (raw: `60.12`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-18T04:00:18+00:00`)
- **[F22]** 30-day Native SOL high close = `$73.5572` (raw: `73.55720706519735`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-18T04:00:19+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-18T04:00:19+00:00`)
- **[F24]** Drawdown from 30-day high = `-23.85%` (raw: `-23.85`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-18T04:00:19+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.69x` (raw: `3.69`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-18T04:00:19+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-18T04:00:18+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-18T04:00:18+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:00:19+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:00:19+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:00:19+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$55.4649` (raw: `55.464902`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-18T04:00:19+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.10%` (raw: `-0.1`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-18T04:00:19+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-18T04:00:19+00:00`)
- **[I01]** CoinGecko AI Insight: BlackRock Considers Solana ETF Amidst High Bar (posted `2026-12-17T22:55:57.283240Z`)
- **[I02]** CoinGecko AI Insight: USDC Treasury Mints 250 Million on Solana (posted `2026-12-17T22:55:57.251885Z`)
- **[I03]** CoinGecko AI Insight: Forward Industries Solana Treasury Reaches 8.48 Million SOL (posted `2026-12-17T22:55:57.221239Z`)
- **[I04]** CoinGecko AI Insight: Tokenized Stock Trading Expands on Solana with Sunrise API (posted `2026-12-17T22:55:57.190095Z`)
- **[I05]** CoinGecko AI Insight: Solana-Incubated Morfi Markets Launches, SOL rises 7% (posted `2026-12-17T19:56:16.931154Z`)
- **[N01]** News (TechFlow): BigTime | $30 Billion Post-Quantum Migration Review: AI Encryption-Cracking Panic Triggers Sharp Drop, Is On-Chain Capital Actually Fleeing or Rotating? — https://www.techflowpost.com/en-US/article/36261/bigtime-bitcoin-quantum-migration-review
- **[N02]** News (TechFlow): BigTime｜Recap: The $30B "Post-Quantum Migration": AI Decryption Panic Sparks Sharp Sell-Off – Are On-Chain Funds Actually Fleeing or Rotating Positions? — https://www.techflowpost.com/en-US/article/36261/bigtime-bitcoin-quantum-migration-review
- **[N03]** News (Lookonchain): Drift v1’s refund vault on Solana was hacked, leading to the theft of approximately 540,000 USDC. The funds involved were unclaimed user refunds from that year. — https://lookonchain.com/feeds/86511
- **[N04]** News (Benzinga): Bitcoin, Ethereum, XRP, Dogecoin Climb Even as ‘Extreme Fear’ Lingers: Analyst Says Optimism ‘Surging’ Around This Major Coin — https://www.benzinga.com/crypto/cryptocurrency/26/12/64280909/bitcoin-ethereum-xrp-dogecoin-crypto-market-recap-7?utm_source=coingecko&utm_campaign=partner_feed&utm_medium=referral
- **[N05]** News (BSC News): Solana (SOL) Gets 88 Hong Kong Stocks as xStocks Adds Tencent, Xiaomi — https://bsc.news/news/xstocks-88-hong-kong-stocks-solana?utm_source=coingecko&utm_medium=feed

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
