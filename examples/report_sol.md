# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-24T18:20:26+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (39/39 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
The risk score for Solana (SOL / WSOL) is zero [RISK] out of one hundred [RISK] with a low [RISK] risk level and an execution guard of allow [RISK]. The native spot price is $60.7400 [F01] with a market cap of $36.23B [F02], a fully diluted valuation of $38.85B [F03], and a twenty-four-hour global volume across centralized and decentralized exchanges of $2.97B [F04]. The circulating supply is 596.53M SOL [F05], reflecting a drawdown of -79.29% [F06] from its all-time high. On-chain program standard is SPL Token [F28] with mint authority revoked (null) [F29] and freeze authority revoked (null) [F30]. The executable Jupiter price for a one-thousand-dollar USDC buy is $60.7667 [F31] with a price gap of +0.04% [F32] versus CoinGecko and a reported price impact of 0.0000% [F33].

## Market, Liquidity & Holder Analysis
The wrapped SOL on-chain spot price is $60.8823 [F07] with twenty-four-hour decentralized exchange volume reaching $2.46B [F08] and a single-sided token reserve across pools of $4.17B [F09]. The GeckoTerminal score is 89.6/100 [F10] with verified metadata [F11]. Wrapped SOL token accounts total 3,985,317 [F12]. The top ten holders hold a combined share of 59.24% [F13] across all wallet types, which equals the top ten untagged wallets share of 59.24% [F21]. Combined liquidity for the top five pools stands at $20.68M [F14]. The primary Orca liquidity pool holds $15.40M [F15] in liquidity, a twenty-four-hour price change of +2.68% [F16], a twenty-four-hour buy transaction share of 45.5% (comprising 39,706 buys and 47,653 sells) [F17], and an age of 237.8 days [F18]. The twenty-four-hour volume to top-five liquidity ratio is 118.93x [F19]. Over a thirty-day window, the high close reached $72.4762 [F22] and the low close was $54.1654 [F23], resulting in a drawdown of -18.39% [F24] from the thirty-day high and a peak-to-median daily volume lumpiness ratio of 3.69x [F25].

## Context & Recent Signals
Infrastructure developments include upgraded block limits, shortened target slot times, and the activation of Alpenglow, which improved average slot times to 214 milliseconds in early December [I01]. Solana led one hundred sixty-seven chains with $1.229 billion in daily DEX volume, though stablecoin capitalization declined 2.73% to $12.42 billion and perpetual futures volume dropped 19.5% [I02]. GetStake launched a fractional real-estate platform featuring tokenized U.S. healthcare assets [I03], and Hylo filed an FBI complaint regarding a December 11 flash-loan exploit that burned 9.86 million HYUSD with an estimated $5.19 million netted by the attacker [I04]. Solana's DeFi TVL stands at $4.09 billion, trailing Base's $4.13 billion while maintaining higher stablecoin supply, DEX volume, and chain fees [I05]. News coverage highlights Solana leading DEX volume at $1.23 billion alongside falling stablecoin and derivative metrics [N01], dominance in altcoin ETF capital flows [N02] [N03], price analysis concerning secondary DeFi indicators [N04], and inclusion in end-of-year tokenization research [N05]. Five matched AI insights [F26] and five news articles [F27] are logged.

## Risks and Unknowns
No coverage gaps were logged beyond the explicitly stated system unknowns: filtered fifteen anomalous DEX pool(s) with anomalous reserve and volume ratios exceeding one hundred million dollars in spoofed total value locked or under one thousand dollars in drained liquidity, and top-holders data reflecting wrapped SOL DEX and protocol custody accounts rather than native layer-one validator or wallet supply distribution.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Filtered 15 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$60.7400** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$36.23B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$38.85B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.97B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **596.53M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.29%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$60.8823** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$2.46B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.17B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,985,317** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.24%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$20.68M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$15.40M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+2.68%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **45.5% (39,706 buys / 47,653 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **237.8 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **118.93x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.24%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.24%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-18.39%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.69x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$60.7667** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.04%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0000%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $20,679,516 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.24% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5706.3h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 118.93x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.04% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $15.40M | $64.03M | 2026-05-01 |
| USFF / SOL | pumpswap | $203.34K | $31.39M | 2026-12-24 |
| USQR / SOL | pumpswap | $2.59K | $27.50M | 2026-12-24 |
| FCR / SOL | pumpswap | $1.33K | $16.19M | 2026-12-24 |
| ZEC / SOL | orca | $5.07M | $14.58M | 2026-05-09 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (39/39 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$60.7400` (raw: `60.74`) — `GET /coins/solana` (as of `2026-12-24T18:20:26+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$36.23B` (raw: `36225579409.0`) — `GET /coins/solana` (as of `2026-12-24T18:20:26+00:00`)
- **[F03]** Native SOL FDV (USD) = `$38.85B` (raw: `38853248789.0`) — `GET /coins/solana` (as of `2026-12-24T18:20:26+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.97B` (raw: `2974581647.0`) — `GET /coins/solana` (as of `2026-12-24T18:20:26+00:00`)
- **[F05]** Native SOL circulating supply = `596.53M SOL` (raw: `596527445.71`) — `GET /coins/solana` (as of `2026-12-24T18:20:26+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.29%` (raw: `-79.29`) — `GET /coins/solana` (as of `2026-12-24T18:20:26+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$60.8823` (raw: `60.8822931832`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-24T18:20:26+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$2.46B` (raw: `2459338525.24953`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-24T18:20:26+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.17B` (raw: `4173110908.829973`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-24T18:20:26+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-24T18:20:26+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-24T18:20:26+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,985,317` (raw: `3985317`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-24T18:20:26+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.24%` (raw: `59.2355`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-24T18:20:26+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$20.68M` (raw: `20679516.45`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-24T18:20:26+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$15.40M` (raw: `15402223.57`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-24T18:20:26+00:00`)
- **[F16]** Primary pool 24h price change = `+2.68%` (raw: `2.68`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-24T18:20:26+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `45.5% (39,706 buys / 47,653 sells)` (raw: `45.5`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-24T18:20:26+00:00`)
- **[F18]** Primary pool age = `237.8 days` (raw: `5706.3`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-24T18:20:26+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `118.93x` (raw: `118.93`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-24T18:20:26+00:00`)
- **[F20]** Top 10 holders combined share = `59.24%` (raw: `59.24`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-24T18:20:26+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.24%` (raw: `59.24`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-24T18:20:26+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-24T18:20:27+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-24T18:20:27+00:00`)
- **[F24]** Drawdown from 30-day high = `-18.39%` (raw: `-18.39`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-24T18:20:27+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.69x` (raw: `3.69`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-24T18:20:27+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-24T18:20:26+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-24T18:20:26+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T18:20:27+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T18:20:27+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T18:20:27+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$60.7667` (raw: `60.766711`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-24T18:20:27+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.04%` (raw: `0.04`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-24T18:20:27+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `0.0000%` (raw: `0.0`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-24T18:20:27+00:00`)
- **[I01]** CoinGecko AI Insight: Solana Reports Major Infrastructure Upgrades and Faster Slots (posted `2026-12-24T16:55:49.462447Z`)
- **[I02]** CoinGecko AI Insight: Solana Dominates Daily DEX Volume Amidst DeFi Concerns (posted `2026-12-24T16:55:49.432183Z`)
- **[I03]** CoinGecko AI Insight: Tokenized Real Estate Investing Platform Launches on Solana Network (posted `2026-12-24T12:56:04.854509Z`)
- **[I04]** CoinGecko AI Insight: Hylo Files FBI Complaint Over Solana Flash-Loan Exploit (posted `2026-12-24T12:56:04.829001Z`)
- **[I05]** CoinGecko AI Insight: Solana's DeFi TVL Slightly Below Base, Higher Activity Noted (posted `2026-12-24T12:56:04.804187Z`)
- **[N01]** News (COINTURK NEWS): Solana leads DEX volume at $1.23 billion as stablecoin and derivatives metrics fall — https://en.coin-turk.com/solana-leads-dex-volume-at-1-23-billion-as-stablecoin-and-derivatives-metrics-fall/?utm_source=rss&utm_medium=rss&utm_campaign=solana-leads-dex-volume-at-1-23-billion-as-stablecoin-and-derivatives-metrics-fall
- **[N02]** News (TechFlow): XRP and SOL Dominate 2026 Altcoin ETF Capital Flows — https://www.techflowpost.com/en-US/newsletter/151139/xrp-and-sol-lead-altcoin-etf-flows
- **[N03]** News (Tree News): THE BLOCK: XRP and SOL dominate altcoin ETF flows in 2026 as ZEC, HYPE emerge as new contenders — https://www.theblock.co/news/markets/2026-12-24-xrp-sol-dominate-altcoin-etf-flows-2026-zec-hype-emerge-new-contenders-448117
- **[N04]** News (Blockonomi): Solana Dominates DEX Volume, but Three DeFi Metrics Raise Concerns: SOL Price Analysis — https://blockonomi.com/solana-dominates-dex-volume-but-three-defi-metrics-raise-concerns-sol-price-analysis/
- **[N05]** News (Tree News): ACCESSWIRE: Infiniti Markets Releases 2026 End-of-Year "InTokenization" Research Series Covering Canton, Cardano, Casper, Monad and Solana — https://www.accessnewswire.com/newsroom/en/blockchain-and-cryptocurrency/infiniti-markets-releases-2026-end-of-year-%22intokenization%22-resea-1564842

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
