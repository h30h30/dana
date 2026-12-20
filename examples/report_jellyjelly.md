# Dana Research Memo: jelly-my-jelly (jellyjelly) on Solana

> **As of:** `2026-12-20T03:45:46+00:00` | **Mint:** `FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (40/40 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump)

## Bottom line
The token jelly-my-jelly (jellyjelly) [meta] trades at a spot price of $0.027819 [F01] with a verified market cap of $27.82M [F03] and a fully diluted valuation of $27.82M [F02]. The asset carries a risk score of 25/100 [RISK] and a LOW [RISK] risk level with an execution guard of ALLOW [RISK]. On-chain authority checks confirm that both the mintAuthority [RISK] and freezeAuthority [RISK] are revoked (null) [F25, F26]. However, extreme wallet concentration—where the top ten holders control 89.78% [F09] of the supply—triggers the critical holder concentration rule [RISK], warranting cautious execution despite deep liquidity.

## Market, Liquidity & Holder Analysis
Volume-to-liquidity metrics reflect a twenty-four-hour DEX volume of $12.22M [F04] across a top-five combined liquidity pool of $2.82M [F10], resulting in a Volume-to-Top-5-Liquidity ratio of 4.34x [F15]. The primary Raydium pool holds $2.75M [F11] in liquidity, spans an age of 233.2 days [F14], and exhibits a twenty-four-hour price decline of -62.37% [F12] with a buy transaction share of 47.2% across twenty-nine thousand five hundred and four buys versus thirty-three thousand eleven sells [F13]. Single-sided token reserves across pools sit at $1.71M [F05]. Across the broader price range, the asset reached a thirty-day high price of $0.078682 [F18] and a thirty-day low price of $0.019733 [F19], creating a drawdown from the thirty-day high of -64.60% [F20] alongside a lumpiness peak-to-median daily volume ratio of 23.74x [F21]. Total on-chain holders stand at 34,304 [F08], though the top ten wallets account for 89.78% [F09, F16, F17] of the supply. Executable routing via Jupiter for a one thousand USDC buy yields a price of $0.028010 [F27] with a minor price impact of -0.0016% [F29] and a price gap of +0.69% [F28] relative to the CoinGecko spot price.

## Context & Recent Signals
The asset has accumulated five matched CoinGecko AI insights [F22] and five news articles [F23]. Historical context highlights significant volatility and past regulatory or platform scrutiny: in November 2025, the token peaked at an all-time high of $0.50 and a $500 million market cap [I05, N04] before shedding 87.6% of its value down to $87.5 million within two days [I02], accompanied by Bubblemaps flags regarding whale manipulation where seven wallets withdrew twenty percent of supply from exchanges prior to a six hundred percent price surge [I04]. Furthermore, past manipulation on HyperLiquid DEX led to a delisting and trader refunds [I03]. More recent developments include Hotcoin listing the token as a daily top gainer in June 2026 [I01], and Lookonchain reporting in December 2026 that trader 0x9236 gained $103.6K on a four-times long position [N01, N02].

## Risks and Unknowns
The risk evaluation engine registered one warning trigger [RISK]: the holder concentration critical rule was triggered [RISK] because the top ten untagged holders own 89.78% [RISK], exceeding the fifty percent threshold [RISK]. All other evaluated rules passed, including liquidity depth ($2,818,016 [RISK] versus the $250,000 threshold [RISK]), pool age (5595.7h [RISK] against the 72-hour maximum [RISK]), volume-to-liquidity ratio (4.34x [RISK] versus the 15.0x limit [RISK]), GeckoTerminal score (89.6 [RISK] above the 50.0 floor [RISK]), revoked mint and freeze authorities [RISK], and a Jupiter price gap of +0.69% [RISK] which respects the 1.5% ceiling [RISK]. 

Coverage gaps logged: Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals the total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.027819** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$27.82M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$27.82M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$12.22M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$1.71M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **34,304** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **89.78%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.82M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$2.75M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-62.37%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **47.2% (29,504 buys / 33,011 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **233.2 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **4.34x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **89.78%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **89.78%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.078682** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.019733** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-64.60%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **23.74x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.028010** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.69%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0016%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,818,016 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 89.78% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5595.7h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 4.34x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.69% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| jellyjelly / SOL | raydium | $2.75M | $12.13M | 2026-05-01 |
| jellyjelly / SOL | meteora | $45.53K | $41.17K | 2025-01-30 |
| jellyjelly / SOL | orca | $10.08K | $22.99K | 2025-01-30 |
| Coinomi / jellyjelly | orca | $10.49K | $7.62K | 2026-04-08 |
| jellyjelly / SOL | meteora | $3.76K | $14.00K | 2025-01-30 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (40/40 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.027819` (raw: `0.02781853318`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T03:45:46+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$27.82M` (raw: `27817586.4427008`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T03:45:46+00:00`)
- **[F03]** Verified market cap (USD) = `$27.82M` (raw: `27818508.1219373`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T03:45:46+00:00`)
- **[F04]** 24h DEX volume (USD) = `$12.22M` (raw: `12216802.2150916`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T03:45:46+00:00`)
- **[F05]** Single-sided token reserve across pools = `$1.71M` (raw: `1706361.4330023914`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-20T03:45:46+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-20T03:45:46+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-20T03:45:46+00:00`)
- **[F08]** Total onchain holders = `34,304` (raw: `34304`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-20T03:45:46+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `89.78%` (raw: `89.7828`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-20T03:45:46+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.82M` (raw: `2818016.11`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-20T03:46:20+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$2.75M` (raw: `2748150.55`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` (as of `2026-12-20T03:46:20+00:00`)
- **[F12]** Primary pool 24h price change = `-62.37%` (raw: `-62.37`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` (as of `2026-12-20T03:46:20+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `47.2% (29,504 buys / 33,011 sells)` (raw: `47.2`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-20T03:46:20+00:00`)
- **[F14]** Primary pool age = `233.2 days` (raw: `5595.7`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-20T03:46:20+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `4.34x` (raw: `4.34`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-20T03:45:46+00:00`)
- **[F16]** Top 10 holders combined share = `89.78%` (raw: `89.78`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-20T03:46:20+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `89.78%` (raw: `89.78`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-20T03:46:20+00:00`)
- **[F18]** 30-day high price = `$0.078682` (raw: `0.0786824603020951`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-20T03:46:20+00:00`)
- **[F19]** 30-day low price = `$0.019733` (raw: `0.0197326538466938`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-20T03:46:20+00:00`)
- **[F20]** Drawdown from 30-day high = `-64.60%` (raw: `-64.6`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-20T03:46:20+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `23.74x` (raw: `23.74`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-20T03:46:20+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jelly-my-jelly` (as of `2026-12-20T03:45:46+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jelly-my-jelly` (as of `2026-12-20T03:45:46+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:46:21+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:46:21+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:46:21+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.028010` (raw: `0.02801`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-20T03:46:22+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.69%` (raw: `0.69`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-20T03:46:22+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0016%` (raw: `-0.0016`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-20T03:46:22+00:00`)
- **[I01]** CoinGecko AI Insight: JELLYJELLY Listed as Hotcoin Daily Top Gainer (posted `2026-06-15T08:56:11.185623Z`)
- **[I02]** CoinGecko AI Insight: JELLY Market Cap Drops 87.6% (posted `2025-11-07T06:55:55.103164Z`)
- **[I03]** CoinGecko AI Insight: JELLYJELLY Past Manipulation Led to Delisting (posted `2025-11-05T07:56:08.422131Z`)
- **[I04]** CoinGecko AI Insight: Bubblemaps Flags JELLYJELLY Manipulation Concerns (posted `2025-11-05T07:56:08.401400Z`)
- **[I05]** CoinGecko AI Insight: JELLYJELLY Soars Amidst Crypto Downturn (posted `2025-11-05T07:56:08.377787Z`)
- **[N01]** News (Lookonchain): Trader 0x9236 Gains $103.6K on 4x $JELLYJELLY Long in 1 Day, 73.67% Return — https://lookonchain.com/feeds/84748
- **[N02]** News (Lookonchain): Trader 0x9236 opened a 4x long on 13.04M $JELLYJELLY ($563K) on Aster yesterday and is already up $103.6K in just 1 day, a 73.67% return! — https://lookonchain.com/feeds/84742
- **[N03]** News (Lookonchain): JELLY Market Cap Sees 87% Evaporation from All-Time High, AIA Skyrockets 800% Before Slight Pullback — https://lookonchain.com/feeds/36096
- **[N04]** News (BeInCrypto): JELLYJELLY Hits $500 Million Market Cap Amid Crypto Crash, Attracts Manipulation Scrutiny — https://beincrypto.com/jellyjelly-crypto-surge-manipulation-claims/
- **[N05]** News (Lookonchain): JELLY Surges 130% in 24 Hours, Market Cap Hits Above $220 Million — https://lookonchain.com/feeds/35632

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
