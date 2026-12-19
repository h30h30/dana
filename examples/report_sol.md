# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-19T03:57:18+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $59.5938 [F07] with $1.80B [F08] in 24h DEX volume across $20.61M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.47% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$59.5938** [F07]; WSOL onchain 24h DEX volume (USD): **$1.80B** [F08]; WSOL onchain Single-sided token reserve across pools: **$4.16B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$20.61M** [F14]; Primary pool liquidity (orca): **$14.84M** [F15]; Primary pool 24h price change: **+7.70%** [F16]; Primary pool 24h buy transaction share: **43.3% (33,441 buys / 43,727 sells)** [F17]; Primary pool age: **232.2 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **87.18x** [F19].
- **Holders:** Top 10 holders combined share: **59.47%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.47%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$73.0684** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-21.05%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.47x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$59.8504** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.20%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0001%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** StakePoint Expands Solana Features and Publishes Security Audit — StakePoint released a full security audit and expanded Solana token locking, LP locking, and staking pool features, enhancing its offerings within the Solana ecosystem.
- **CoinGecko AI Insight [I02]:** Solana Treasury Firm Forward Industries Reports $548M Loss — Forward Industries, the largest Solana treasury firm, reported a $548 million Solana treasury loss for fiscal 2026. The firm retains approximately 8.48 million SOL.
- **CoinGecko AI Insight [I03]:** SOL Price Drops Below $55, SOL drops 3% — SOL token price has dropped below $55, currently trading at $54.98. It experienced a 3.33% decline in the past 24 hours.
- **News [N01] (Lookonchain):** The crypto market continues its recovery, with Bitcoin rebounding to break through $47,000, Ethereum surpassing $1,550, and the total crypto market capitalization rising 2.3% over the past 24 hours.
- **News [N02] (COINTURK NEWS):** Bitcoin holds $44,000, Dogecoin and Solana lag as altcoin rebound stalls
- **News [N03] (BSC News):** Solana Exec Tells Aptos (APT) to Shut Down Over 27K Daily Users

## Risks and Unknowns
- Filtered 15 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$59.7300** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$35.58B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$38.20B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$3.27B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.70M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.64%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$59.5938** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.80B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.16B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,954,388** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.47%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$20.61M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.84M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+7.70%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **43.3% (33,441 buys / 43,727 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **232.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **87.18x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.47%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.47%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$73.0684** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-21.05%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.47x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$59.8504** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.20%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0001%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $20,612,246 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.47% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5572.0h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 87.18x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.20% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.84M | $73.49M | 2026-05-01 |
| USFF / SOL | pumpswap | $249.81K | $46.07M | 2026-12-19 |
| SOL / USDC | raydium-clmm | $5.37M | $19.43M | 2026-05-01 |
| DOOMSDAY / SOL | pumpswap | $12.01K | $15.99M | 2026-12-18 |
| Google / SOL | pumpswap | $139.80K | $11.40M | 2026-12-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> VALUE_MISMATCH: Line 5: claimed '441', does not match cited source(s): [F01]=$59.7300, [F02]=$35.58B, [F03]=$38.20B.
-   -> VALUE_MISMATCH: Line 5: claimed '727', does not match cited source(s): [F01]=$59.7300, [F02]=$35.58B, [F03]=$38.20B.
-   -> INSUFFICIENT_GROUNDING: Draft verified only 1 numeric fact(s); at least 5 required.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> INSUFFICIENT_GROUNDING: Draft verified only 1 numeric fact(s); at least 5 required.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$59.7300` (raw: `59.73`) — `GET /coins/solana` (as of `2026-12-19T03:57:18+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$35.58B` (raw: `35579651558.0`) — `GET /coins/solana` (as of `2026-12-19T03:57:18+00:00`)
- **[F03]** Native SOL FDV (USD) = `$38.20B` (raw: `38195235765.0`) — `GET /coins/solana` (as of `2026-12-19T03:57:18+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$3.27B` (raw: `3266666422.0`) — `GET /coins/solana` (as of `2026-12-19T03:57:18+00:00`)
- **[F05]** Native SOL circulating supply = `595.70M SOL` (raw: `595703326.87`) — `GET /coins/solana` (as of `2026-12-19T03:57:18+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.64%` (raw: `-79.64`) — `GET /coins/solana` (as of `2026-12-19T03:57:18+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$59.5938` (raw: `59.593820347`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-19T03:57:18+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.80B` (raw: `1797042591.79141`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-19T03:57:18+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.16B` (raw: `4162190267.4820504`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-19T03:57:18+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-19T03:57:18+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-19T03:57:18+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,954,388` (raw: `3954388`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-19T03:57:18+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.47%` (raw: `59.4686`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-19T03:57:18+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$20.61M` (raw: `20612245.76`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-19T03:57:18+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.84M` (raw: `14843438.35`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-19T03:57:18+00:00`)
- **[F16]** Primary pool 24h price change = `+7.70%` (raw: `7.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-19T03:57:18+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `43.3% (33,441 buys / 43,727 sells)` (raw: `43.3`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-19T03:57:18+00:00`)
- **[F18]** Primary pool age = `232.2 days` (raw: `5572.0`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-19T03:57:18+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `87.18x` (raw: `87.18`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-19T03:57:18+00:00`)
- **[F20]** Top 10 holders combined share = `59.47%` (raw: `59.47`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-19T03:57:18+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.47%` (raw: `59.47`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-19T03:57:18+00:00`)
- **[F22]** 30-day Native SOL high close = `$73.0684` (raw: `73.06839267860859`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-19T03:57:19+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-19T03:57:19+00:00`)
- **[F24]** Drawdown from 30-day high = `-21.05%` (raw: `-21.05`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-19T03:57:19+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.47x` (raw: `3.47`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-19T03:57:19+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-19T03:57:18+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-19T03:57:18+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:57:19+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:57:19+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:57:19+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$59.8504` (raw: `59.850442`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-19T03:57:19+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.20%` (raw: `0.2`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-19T03:57:19+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0001%` (raw: `-0.0001`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-19T03:57:19+00:00`)
- **[I01]** CoinGecko AI Insight: StakePoint Expands Solana Features and Publishes Security Audit (posted `2026-12-18T23:55:53.147448Z`)
- **[I02]** CoinGecko AI Insight: Solana Treasury Firm Forward Industries Reports $548M Loss (posted `2026-12-18T21:55:55.062293Z`)
- **[I03]** CoinGecko AI Insight: SOL Price Drops Below $55, SOL drops 3% (posted `2026-12-18T14:56:44.088143Z`)
- **[I04]** CoinGecko AI Insight: Solana Leads Blockchain App Revenue for 28 of 30 Months (posted `2026-12-18T14:56:44.066975Z`)
- **[I05]** CoinGecko AI Insight: Solana Tokenized Stock Holders Surge 23x to 2.35 Million (posted `2026-12-18T14:56:44.045240Z`)
- **[N01]** News (Lookonchain): The crypto market continues its recovery, with Bitcoin rebounding to break through $47,000, Ethereum surpassing $1,550, and the total crypto market capitalization rising 2.3% over the past 24 hours. — https://lookonchain.com/feeds/86671
- **[N02]** News (COINTURK NEWS): Bitcoin holds $44,000, Dogecoin and Solana lag as altcoin rebound stalls — https://en.coin-turk.com/bitcoin-holds-44000-dogecoin-and-solana-lag-as-altcoin-rebound-stalls/?utm_source=rss&utm_medium=rss&utm_campaign=bitcoin-holds-44000-dogecoin-and-solana-lag-as-altcoin-rebound-stalls
- **[N03]** News (BSC News): Solana Exec Tells Aptos (APT) to Shut Down Over 27K Daily Users — https://bsc.news/news/aptos-apt-shut-down-solana-vibhu?utm_source=coingecko&utm_medium=feed
- **[N04]** News (TechFlow): Hylo has initiated the unstaking of hyloSOL in the multi-sig wallet, and the xSOL market will reopen following the completion of redemptions. — https://www.techflowpost.com/en-US/newsletter/150469/hylo-unstaking-hylosol-reopens-xsol-market
- **[N05]** News (COINTURK NEWS): Bitcoin holds $44,000 support as Dogecoin and Solana struggle for recovery — https://en.coin-turk.com/bitcoin-holds-44000-support-as-dogecoin-and-solana-struggle-for-recovery/?utm_source=rss&utm_medium=rss&utm_campaign=bitcoin-holds-44000-support-as-dogecoin-and-solana-struggle-for-recovery

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
