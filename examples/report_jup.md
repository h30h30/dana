# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-22T05:40:11+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (38/38 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter trades at a spot price of $0.186858 [F01] with a verified market cap of $635.66M [F03] and a fully diluted valuation of $1.28B [F02]. The asset receives an overall risk score of 25/100 [RISK] with a low classification [RISK] and an execution guard of ALLOW [RISK], passing seven out of eight rules [RISK]. The sole triggered rule relates to holder concentration [RISK], while on-chain mint and freeze authorities are both revoked [RISK]. Executable routing via Jupiter aligns closely with spot pricing [RISK] at a price gap of -0.28% [F28].

## Market, Liquidity & Holder Analysis
Twenty-four-hour DEX volume is $1.35M [F04] against a top-five pool combined liquidity of $2.20M [F10], resulting in a volume-to-liquidity ratio of 0.61x [F15] that safely avoids abnormal spiking [RISK]. Single-sided token reserves across pools total $3.13M [F05]. The primary Meteora pool holds $1.31M [F11] in liquidity with an age of 1008.1 days [F14], a twenty-four-hour price change of -4.30% [F12], and a buy transaction share of 16.8% from 238 buys versus 1,175 sells [F13]. Across a thirty-day window, the token reached a high of $0.254181 [F18] and a low of $0.169370 [F19], showing a drawdown of -26.49% [F20] and a peak-to-median daily volume ratio of 4.42x [F21]. The asset spans 824,171 on-chain holders [F08], with the top ten wallets holding a combined share of 64.75% [F09].

## Context & Recent Signals
GeckoTerminal assigns a score of 89.6/100 [F06] with verified metadata [F07]. Ecosystem context shows five matched insights [F22] and five news articles [F23]. DefiLlama data highlights that Jupiter and Kamino jointly held $2.28 billion, representing 58% of Solana's $3.91 billion total value locked [I01], a finding supported by recent news [N02]. In derivatives, Phoenix surpassed Jupiter in Solana perpetual futures open interest at $88.6 million compared to Jupiter's $42.5 million as of December 11th [I02]. Protocol developments include the beta launch of Adaptive Swap to optimize large trade execution [I03, I04] and plans for Jupiter Lend to enable borrowing against tokenized Bullish Shares [I05]. External signals also cover Oracle's Project Jupiter AI site updates [N03], dYdX market closures [N04], and stablecoin card spending milestones [N05].

## Risks and Unknowns
The core structural risk is high holder concentration, where the top ten untagged holders own 64.75% of the supply, exceeding the 50.0% threshold and adding 25 points to the risk score [RISK]. Conversely, mitigants include a healthy top-five liquidity depth of $2,197,095 [RISK] against a threshold of $250,000 [RISK], an established primary pool age of 24194.5 hours [RISK] surpassing the 72.0-hour requirement [RISK], a modest 0.61x volume-to-liquidity ratio [RISK] well below the 15.0x limit [RISK], a strong GeckoTerminal score of 89.6 [RISK] above the 50.0 threshold [RISK], and revoked mint and freeze authorities [RISK]. 

The following coverage gaps and unknowns were logged in the ledger:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.186858** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.28B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$635.66M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.35M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.13M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,171** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.75%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.20M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.31M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-4.30%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **16.8% (238 buys / 1,175 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1008.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **0.61x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.75%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.75%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.254181** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-26.49%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **4.42x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.186330** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.28%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0008%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,197,095 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.75% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24194.5h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 0.61x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.28% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.31M | $426.10K | 2024-03-19 |
| JUP / SOL | orca | $380.39K | $428.74K | 2026-05-01 |
| JUP / USDC | zerofi | $54.86K | $308.69K | 2026-06-16 |
| JUP / USDC | meteora | $170.67K | $60.82K | 2024-05-27 |
| JUP / JitoSOL | meteora | $285.98K | $17.98K | 2024-03-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 11: claimed '$2.50K', does not match cited source(s): [RISK]=25/100.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (38/38 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.186858` (raw: `0.1868577285`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-22T05:40:11+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.28B` (raw: `1282121559.31591`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-22T05:40:11+00:00`)
- **[F03]** Verified market cap (USD) = `$635.66M` (raw: `635655855.818643`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-22T05:40:11+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.35M` (raw: `1348203.077134`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-22T05:40:11+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.13M` (raw: `3133986.35524134`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-22T05:40:11+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-22T05:40:11+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-22T05:40:11+00:00`)
- **[F08]** Total onchain holders = `824,171` (raw: `824171`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-22T05:40:11+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.75%` (raw: `64.7494`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-22T05:40:11+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.20M` (raw: `2197095.06`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-22T05:40:11+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.31M` (raw: `1305195.03`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-22T05:40:11+00:00`)
- **[F12]** Primary pool 24h price change = `-4.30%` (raw: `-4.3`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-22T05:40:11+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `16.8% (238 buys / 1,175 sells)` (raw: `16.8`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-22T05:40:11+00:00`)
- **[F14]** Primary pool age = `1008.1 days` (raw: `24194.5`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-22T05:40:11+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `0.61x` (raw: `0.61`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-22T05:40:11+00:00`)
- **[F16]** Top 10 holders combined share = `64.75%` (raw: `64.75`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-22T05:40:12+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.75%` (raw: `64.75`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-22T05:40:12+00:00`)
- **[F18]** 30-day high price = `$0.254181` (raw: `0.2541809188929491`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-22T05:40:12+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-22T05:40:12+00:00`)
- **[F20]** Drawdown from 30-day high = `-26.49%` (raw: `-26.49`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-22T05:40:12+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `4.42x` (raw: `4.42`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-22T05:40:12+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-22T05:40:11+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-22T05:40:11+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:40:12+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:40:12+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:40:12+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.186330` (raw: `0.18633`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-22T05:40:12+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.28%` (raw: `-0.28`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-22T05:40:12+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0008%` (raw: `-0.0008`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-22T05:40:12+00:00`)
- **[I01]** CoinGecko AI Insight: Jupiter Holds Significant Share of Solana's DeFi Total Value Locked (posted `2026-12-19T06:55:57.645409Z`)
- **[I02]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[N01]** News (TechFlow): DeFi 2027 Outlook: TVL Halved, Over 80 Projects Shut Down — Where Is the Next Growth Driver? — https://www.techflowpost.com/en-US/article/36319/castle-labs-defi-2027-protocols-to-businesses
- **[N02]** News (BSC News): 58% of Solana (SOL) TVL Sits in Just Two Apps: Jupiter and Kamino — https://bsc.news/news/solana-tvl-jupiter-kamino-58-percent?utm_source=coingecko&utm_medium=feed
- **[N03]** News (Crypto Briefing): UBS reports positive signs at Oracle’s Project Jupiter AI site in New Mexico — https://cryptobriefing.com/ubs-oracle-project-jupiter-site-visit/
- **[N04]** News (TechFlow): dYdX launches on-chain vote to close 27 token markets — https://www.techflowpost.com/en-US/newsletter/150014/dydx-on-chain-vote-to-close-27-token-markets
- **[N05]** News (Lookonchain): Stablecoin card spending hit a record $1.48 billion in November, up 157% from January. — https://lookonchain.com/feeds/86100

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
