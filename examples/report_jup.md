# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-11T13:49:09+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (24/24 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) [meta] trades at a spot price of $0.191003 [F01] with a verified market cap of $634.01M [F03] and a fully diluted valuation of $1.31B [F02]. The asset registers an overall risk score of 25/100 [RISK] (LOW level [RISK]) with an execution guard status of ALLOW [RISK]. While fundamental metrics and liquidity depth are robust, high holder concentration represents the primary structural vulnerability.

## Market, Liquidity & Holder Analysis
Top-five pools combined liquidity stands at $2.25M [F10], with the primary Meteora pool holding $1.32M [F11] in depth and operating for 997.4 days [F14]. Twenty-four-hour DEX volume is $2.46M [F04], yielding a volume-to-liquidity ratio of 1.10x [F15] that signals clean, unmanipulated trading activity without abnormal spike risks [RISK]. Over the past twenty-four hours, the primary pool recorded a -5.14% [F12] price move on a buy transaction share of 46.6% [F13] (four hundred seventy-two buys versus five hundred forty-one sells [F13]). Thirty-day trading bounds span a high of $0.274930 [F18] and a low of $0.169370 [F19], placing the token at a -30.53% [F20] drawdown from its peak alongside a lumpiness ratio of 3.03x [F21]. On-chain distribution spans eight hundred twenty-four thousand five hundred thirty-two total holders [F08], but the top ten wallets control 64.71% [F09] of the supply, triggering the critical holder concentration rule [RISK]. Single-sided token reserves across pools total $3.09M [F05].

## Context & Recent Signals
Ecosystem development remains highly active, backed by five matched CoinGecko AI insights [F22] and five news articles [F23]. Jupiter recently captured seventy-four percent weekly volume share within the Solana DEX ecosystem [I04], recording $2.68 billion in spot volume and $3.09 billion in perp volume between November thirty and December six [I02]. Product expansions include the integration of native SOL staking inside the Jupiter Mobile Earn tab [I03], a new TON-to-Solana cross-chain bridge supporting GRAM and USDT [I05], and Jupiter Vaults incorporating a Re7-curated USDC strategy backed by card receivables [I01]. Additional developments feature plans for Jupiter Lend to offer loans against tokenized bullish shares [N01], alongside broader market pressures where Solana perps absorbed $306 million in weekly liquidations amid a market downturn [N05]. Executable router testing for a one-thousand-dollar USDC buy yields a quote of $0.191141 [F27] with a negligible price impact of 0.0000% [F29] and a price gap of +0.07% [F28] relative to spot.

## Risks and Unknowns
On-chain authority settings are secure, with both mint authority [F25] and freeze authority [F26] successfully revoked. The GeckoTerminal score is strong at 89.6/100 [F06] with verified metadata [F07]. However, the top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top ten wallets, meaning the untagged share equals the total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.191003** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.31B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$634.01M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.46M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.09M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,532** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.71%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.25M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.32M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-5.14%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **46.6% (472 buys / 541 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **997.4 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.10x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.71%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.71%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-30.53%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.03x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.191141** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.07%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0000%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,246,166 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.71% | > 50.0% | +25 |
| young_top_pool | **PASS** | 23938.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.10x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.07% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.32M | $699.85K | 2024-03-19 |
| JUP / SOL | orca | $405.00K | $1.10M | 2026-05-01 |
| JUP / USDC | meteora | $173.10K | $90.22K | 2024-05-27 |
| JUP / USDC | zerofi | $56.29K | $246.23K | 2026-06-16 |
| JUP / JitoSOL | meteora | $286.92K | $30.66K | 2024-03-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (24/24 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.191003` (raw: `0.1910028424`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-11T13:49:09+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.31B` (raw: `1310563200.73413`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-11T13:49:09+00:00`)
- **[F03]** Verified market cap (USD) = `$634.01M` (raw: `634008953.109601`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-11T13:49:09+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.46M` (raw: `2462198.53566326`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-11T13:49:09+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.09M` (raw: `3088492.7225367557`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-11T13:49:09+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-11T13:49:09+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-11T13:49:09+00:00`)
- **[F08]** Total onchain holders = `824,532` (raw: `824532`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-11T13:49:09+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.71%` (raw: `64.7067`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-11T13:49:09+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.25M` (raw: `2246166.15`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-11T13:49:09+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.32M` (raw: `1324863.58`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-11T13:49:09+00:00`)
- **[F12]** Primary pool 24h price change = `-5.14%` (raw: `-5.14`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-11T13:49:09+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `46.6% (472 buys / 541 sells)` (raw: `46.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-11T13:49:09+00:00`)
- **[F14]** Primary pool age = `997.4 days` (raw: `23938.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-11T13:49:09+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.10x` (raw: `1.1`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-11T13:49:09+00:00`)
- **[F16]** Top 10 holders combined share = `64.71%` (raw: `64.71`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-11T13:49:10+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.71%` (raw: `64.71`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-11T13:49:10+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-11T13:49:10+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-11T13:49:10+00:00`)
- **[F20]** Drawdown from 30-day high = `-30.53%` (raw: `-30.53`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-11T13:49:10+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.03x` (raw: `3.03`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-11T13:49:10+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-11T13:49:09+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-11T13:49:09+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-11T13:49:10+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-11T13:49:10+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-11T13:49:10+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.191141` (raw: `0.191141`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-11T13:49:11+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.07%` (raw: `0.07`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-11T13:49:11+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `0.0000%` (raw: `0.0`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-11T13:49:11+00:00`)
- **[I01]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Leads Solana DEXs in Spot Volume with Billions in Weekly Trades (posted `2026-12-08T11:56:14.098232Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Mobile App Introduces Native SOL Staking (posted `2026-12-07T17:57:15.576693Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Achieves 74% Weekly Volume Share in Solana DEX Market (posted `2026-12-07T12:56:19.531745Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Bridge Launches for TON and Solana Transfers (posted `2026-12-07T11:56:07.752861Z`)
- **[N01]** News (The Defiant): Jupiter Lend Plans Loans Against Tokenized Bullish Shares — https://thedefiant.io/news/defi/jupiter-lend-plans-loans-against-tokenized-bullish-shares
- **[N02]** News (Crypto Briefing): Project Jupiter campus in New Mexico tops out two more buildings — https://cryptobriefing.com/project-jupiter-new-mexico-tops-out-buildings/
- **[N03]** News (Lookonchain): Chainlink rolls out prediction market solution, adopted by platforms including Polymarket — https://lookonchain.com/feeds/85233
- **[N04]** News (Crypto Briefing): Jupiter Vaults adds Re7-curated USDC strategy backed by card receivables — https://cryptobriefing.com/jupiter-vaults-plume-nopal-usdc-strategy/
- **[N05]** News (SolanaFloor): Solana Perps Faced $306M in Weekly Liquidations as Lending Withdrawals Accelerate During Market Crash — https://solanafloor.com/news/solana-perps-faced-306-m-in-weekly-liquidations

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
