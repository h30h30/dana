# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-14T03:19:34+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (40/40 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
Solana (SOL / WSOL) holds a risk score of zero [RISK] with a low [RISK] risk level and an execution guard status of allow [RISK]. Native SOL trades at a global spot price of $57.7000 [F01] with a global market cap of $34.30B [F02] and a fully diluted valuation of $36.88B [F03]. The asset trades at an -80.33% [F06] drawdown from its all-time high. On-chain authority checks show that the mint authority is revoked (null) [F29] and the freeze authority is revoked (null) [F30]. Jupiter routing indicates an executable price of $57.6206 [F31] for a one thousand dollar USDC buy [F31], exhibiting a -0.14% [F32] price gap compared to the CoinGecko spot price with a reported price impact of 0.0001% [F33].

## Market, Liquidity & Holder Analysis
Native SOL records a twenty-four-hour global volume across CEX and DEX venues of $1.67B [F04], paired with a circulating supply of 594.38M SOL [F05]. On the WSOL wrapper side, the on-chain spot price is $56.9797 [F07] with a twenty-four-hour DEX volume of $1.67B [F08] and single-sided token reserves across pools totaling $15.66B [F09]. GeckoTerminal awards the asset a score of 89.6/100 [F10] with verified metadata [F11]. Total wrapped token accounts stand at 3,929,824 [F12]. Combined liquidity across the top five pools is $14.61M [F14], anchored by a primary Orca pool holding $14.25M [F15] in liquidity, an age of 227.1 days [F18], a twenty-four-hour price change of +0.24% [F16], and a buy transaction share of 46.9% [F17] derived from twenty-three thousand five hundred thirty-nine buys and twenty-six thousand six-hundred forty-five sells [F17]. The twenty-four-hour volume-to-top-five-liquidity ratio is 114.63x [F19]. The top ten holders command a combined share of 59.45% [F20], matching the share held by the top ten untagged wallets [F21]. Thirty-day price behavior shows a high close of $75.1246 [F22] and a low close of $56.5745 [F23], translating to a drawdown from the thirty-day high of -23.56% [F24]. The peak-to-median daily volume ratio reflecting volume lumpiness is 3.36x [F25].

## Context & Recent Signals
Five AI insights [F26] and five news articles [F27] were captured during the period. Major signals highlight that Kyle Samani, Chairman of SOL treasury company Forward, transferred 1.159 million SOL valued at $73.47M to FalconX and Wintermute trading platforms over half a month, subsequently withdrawing $39.1M USDC [I01]. Lookonchain reported that Samani dumped an additional 175,153 SOL worth $10.12M over twenty-five days [N01] and moved 1.159 million SOL to an OTC platform [N02]. In protocol news, Solana-based Hylo suffered a flash loan exploit exploiting a rate gap, prompting the protocol to burn 9.86M hyUSD from its Earn Pool and pause indefinitely [I04], with plans to gradually resume four markets like xBTC while xSOL and eHYUSD remain paused [N05]. Consequently, Loopscale paused two Solana lending vaults, including USDC products exposed to Hylo's Earn Pool [I02]. On the institutional side, Swiss private bank EFG Bank completed its initial live trades of tokenized financial products, including structured notes and money market funds issued by SBI Digital Markets, on the Solana blockchain in collaboration with Fireblocks [I03, I05]. Macro conditions reflect broader market anxiety as Bitcoin, Ethereum, XRP, and Dogecoin edge upward amid extreme fear and heavy whale selling [N03].

## Risks and Unknowns
No warning thresholds were breached under the evaluated rules [RISK]. The top-five pool liquidity exceeds the warning threshold of $250,000 with an actual value of $14,610,020 [RISK]. The WSOL holder concentration of 59.45% is exempt as a native SOL wrapper reflecting DEX liquidity vaults rather than L1 distribution [RISK]. The primary pool age of 5,451.3 hours [RISK] easily clears the seventy-two-hour minimum [RISK]. The volume-to-liquidity ratio of 114.63x across all WSOL pools spans thousands of pairs beyond the top five pools [RISK]. The GeckoTerminal score of 89.6 [RISK] sits well above the fifty-point threshold [RISK]. Both mint and freeze authorities are revoked [RISK], and the Jupiter executable price gap of -0.14% stays safely within the 1.5% tolerance [RISK]. Logged unknowns and coverage gaps consist of the following: filtered fifteen anomalous DEX pools with anomalous reserve-to-volume ratios exceeding one hundred million dollars in spoofed TVL or under one thousand dollars in drained liquidity; and top-holders data reflecting Wrapped SOL (WSOL) DEX and protocol custody accounts rather than native L1 SOL validator or wallet supply distribution.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Filtered 15 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$57.7000** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$34.30B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$36.88B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$1.67B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **594.38M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.33%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$56.9797** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.67B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$15.66B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,929,824** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.45%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$14.61M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.25M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+0.24%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **46.9% (23,539 buys / 26,645 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **227.1 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **114.63x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.45%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.45%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$75.1246** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$56.5745** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-23.56%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.36x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$57.6206** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.14%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0001%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $14,610,020 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.45% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5451.3h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 114.63x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.14% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.25M | $44.97M | 2026-05-01 |
| R.I.P LEE / SOL | pumpswap | $154.69K | $14.55M | 2026-12-14 |
| USQR / SOL | pumpswap | $21.96K | $10.61M | 2026-12-13 |
| NBR / SOL | pumpswap | $1.78K | $9.61M | 2026-12-13 |
| CURSE / SOL | pumpswap | $182.04K | $9.37M | 2026-12-13 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (40/40 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$57.7000` (raw: `57.7`) — `GET /coins/solana` (as of `2026-12-14T03:19:34+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$34.30B` (raw: `34298877384.0`) — `GET /coins/solana` (as of `2026-12-14T03:19:34+00:00`)
- **[F03]** Native SOL FDV (USD) = `$36.88B` (raw: `36884768414.0`) — `GET /coins/solana` (as of `2026-12-14T03:19:34+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$1.67B` (raw: `1670680108.0`) — `GET /coins/solana` (as of `2026-12-14T03:19:34+00:00`)
- **[F05]** Native SOL circulating supply = `594.38M SOL` (raw: `594382276.71`) — `GET /coins/solana` (as of `2026-12-14T03:19:34+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.33%` (raw: `-80.33`) — `GET /coins/solana` (as of `2026-12-14T03:19:34+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$56.9797` (raw: `56.9796681355`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-14T03:19:34+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.67B` (raw: `1674795732.6041`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-14T03:19:34+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$15.66B` (raw: `15662223898.309278`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-14T03:19:34+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-14T03:19:34+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-14T03:19:34+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,929,824` (raw: `3929824`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-14T03:19:34+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.45%` (raw: `59.4484`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-14T03:19:34+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$14.61M` (raw: `14610020.13`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-14T03:19:34+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.25M` (raw: `14249558.23`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-14T03:19:34+00:00`)
- **[F16]** Primary pool 24h price change = `+0.24%` (raw: `0.24`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-14T03:19:34+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `46.9% (23,539 buys / 26,645 sells)` (raw: `46.9`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-14T03:19:34+00:00`)
- **[F18]** Primary pool age = `227.1 days` (raw: `5451.3`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-14T03:19:34+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `114.63x` (raw: `114.63`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-14T03:19:34+00:00`)
- **[F20]** Top 10 holders combined share = `59.45%` (raw: `59.45`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-14T03:19:35+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.45%` (raw: `59.45`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-14T03:19:35+00:00`)
- **[F22]** 30-day Native SOL high close = `$75.1246` (raw: `75.12456930553904`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-14T03:19:35+00:00`)
- **[F23]** 30-day Native SOL low close = `$56.5745` (raw: `56.5745236876818`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-14T03:19:35+00:00`)
- **[F24]** Drawdown from 30-day high = `-23.56%` (raw: `-23.56`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-14T03:19:35+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.36x` (raw: `3.36`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-14T03:19:35+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-14T03:19:34+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-14T03:19:34+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-14T03:19:35+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-14T03:19:35+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-14T03:19:35+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$57.6206` (raw: `57.6206`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-14T03:19:35+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.14%` (raw: `-0.14`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-14T03:19:35+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `0.0001%` (raw: `0.0001`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-14T03:19:35+00:00`)
- **[I01]** CoinGecko AI Insight: Forward Chairman Transferred 1.159M SOL to Trading Platforms (posted `2026-12-14T01:55:55.772337Z`)
- **[I02]** CoinGecko AI Insight: Loopscale Pauses Solana Lending Vaults After Hylo Exploit (posted `2026-12-13T21:55:46.475929Z`)
- **[I03]** CoinGecko AI Insight: EFG Bank Executes First Live Tokenized Product Trades on Solana (posted `2026-12-13T17:55:41.874494Z`)
- **[I04]** CoinGecko AI Insight: Solana Protocol Hylo Burns 9.86M hyUSD After Flash Loan Exploit (posted `2026-12-13T15:56:01.084645Z`)
- **[I05]** CoinGecko AI Insight: Swiss Bank EFG Completes First Tokenized Trades on Solana (posted `2026-12-13T08:56:14.904138Z`)
- **[N01]** News (Lookonchain): Forward Industries Chairman Kyle Samani dumps another 175,153 $SOL ($10.12M) in 25 days — https://lookonchain.com/feeds/85666
- **[N02]** News (Lookonchain): Kyle Samani recently transferred 1.159 million SOL to an over-the-counter (OTC) platform, and withdrew 39.1 million USDC. — https://lookonchain.com/feeds/85659
- **[N03]** News (Benzinga): Bitcoin, Ethereum, XRP, Dogecoin Edge Up as ‘Extreme Fear’ Persists: Analyst Highlights $2 Billion BTC Sale by Whales — https://www.benzinga.com/crypto/cryptocurrency/26/12/64106315/bitcoin-ethereum-xrp-dogecoin-crypto-market-recap-6?utm_source=coingecko&utm_campaign=partner_feed&utm_medium=referral
- **[N04]** News (PANews (EN)): Kyle Samani, Chairman of SOL Treasury Company Forward, Transferred 1.159 Million SOL to FalconX and Wintermute Within Half a Month — https://www.panewslab.com/en/articles/01a2723b-d1cf-7694-8e44-259060b0793e
- **[N05]** News (PANews (EN)): Hylo: Plans to Gradually Resume Four Markets Including xBTC Soon, xSOL and eHYUSD Still Paused — https://www.panewslab.com/en/articles/01a27227-3660-7697-920f-6779b027e25b

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
