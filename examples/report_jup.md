# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-15T09:33:12+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (14/14 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) is assigned a risk score of twenty-five [RISK] out of one hundred [RISK] alongside an execution guard status of ALLOW [RISK]. The asset trades at a spot price of $0.183118 [F01], backed by a verified market cap of $607.84M [F03] and a fully diluted valuation of $1.26B [F02]. On-chain parameters show that both mint and freeze authorities are successfully revoked [RISK], and the primary trading pool has a multi-year operating history exceeding twenty-four thousand hours [RISK]. However, analytical checks flag elevated supply centralization, with the top ten wallets holding over fifty percent of the total supply [RISK].

## Market, Liquidity & Holder Analysis
Market valuation metrics place the verified market capitalization at $607.84M [F03] relative to an FDV of $1.26B [F02]. Over the trailing thirty-day window, the token achieved a peak price of $0.274930 [F18] and a trough of $0.169370 [F19], creating a drawdown of thirty-three point thirty-nine percent [F20] from its high. Volume lumpiness is limited, indicated by a peak-to-median daily volume ratio of three point thirty-seven times [F21]. 

Liquidity parameters demonstrate sound depth, with twenty-four-hour DEX volume reaching $2.91M [F04] and a single-sided token reserve across pools of $3.07M [F05]. Combined liquidity across the top five pools stands at $2.25M [F10], comfortably clearing the two hundred fifty thousand dollar minimum threshold [RISK]. The primary Meteora pool contributes $1.27M [F11] in liquidity and has an age of one thousand point three days [F14], which equates to twenty-four thousand thirty point four hours [RISK]. Over the past twenty-four hours, this primary pool declined by eight point seventy percent [F12] and processed five hundred fourteen buys against six hundred ninety-three sells, yielding a buy transaction share of forty-two point six percent [F13]. The ratio of twenty-four-hour volume to top-five liquidity rests at one point twenty-nine times [F15], remaining well below the fifteen times ceiling for wash-trading risk [RISK]. Execution testing via Jupiter for a one thousand dollar USDC purchase yields an effective quote of $0.183821 [F27], showing a negligible price gap of plus zero point thirty-eight percent [F28] and an estimated price impact of minus zero point zero zero zero five percent [F29].

Holder metrics indicate a broad base of eight hundred twenty-four thousand three hundred sixty-three on-chain holders [F08] and a GeckoTerminal score of eighty-nine point six out of one hundred [F06], supported by verified metadata [F07]. Concentration metrics reveal that the top ten wallets command sixty-four point seventy-two percent [F09] of the supply, which triggers the critical holder concentration rule [RISK] based on an actual concentration above fifty percent [RISK].

## Context & Recent Signals
Recent ecosystem developments highlight shifting market positions. Phoenix surpassed Jupiter in Solana perpetual futures open interest, expanding over sixfold within twenty-six days to reach $88.6 million compared to Jupiter's $42.5 million [I01]. To optimize routing efficiency, Jupiter rolled out an Adaptive Swap beta utility engineered to split large trades into smaller tranches with no added fees [I02, I03]. Additional platform updates include Jupiter Lend announcing plans for a restricted-access market enabling eligible users to borrow against tokenized Bullish Shares [I04], and Jupiter Vaults incorporating an Re7-curated USDC strategy anchored by card receivables [I05]. Macro and contextual market feeds reflect broader altcoin movements, spanning from general downside trends in select tokens [N02] to isolated altcoin recoveries [N05].

## Risks and Unknowns
The automated risk evaluation logged zero block reasons and zero caution reasons, maintaining an ALLOW execution stance [RISK]. The primary structural vulnerability centers on holder concentration, where the top ten untagged wallets control sixty-four point seventy-two percent [RISK] of the supply. On-chain security features remain uncompromised, as both mint and freeze authorities are successfully revoked [RISK]. 

The following coverage gap was explicitly logged in unknowns:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.183118** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.26B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$607.84M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.91M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.07M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,363** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.72%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.25M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.27M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-8.70%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **42.6% (514 buys / 693 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1001.3 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.29x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.72%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.72%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-33.39%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.37x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.183821** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.38%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0005%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,253,322 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.72% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24030.4h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.29x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.38% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.27M | $902.08K | 2024-03-19 |
| JUP / SOL | orca | $387.83K | $1.33M | 2026-05-01 |
| JUP / USDC | meteora | $161.95K | $111.85K | 2024-05-27 |
| JUP / JitoSOL | meteora | $278.04K | $63.12K | 2024-03-19 |
| JUP / SOL | meteora | $151.22K | $77.09K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 9: claimed '363', does not match cited source(s): [F08]=824,363, [F06]=89.6/100, [F07]=Yes.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (14/14 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.183118` (raw: `0.183118164`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-15T09:33:12+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.26B` (raw: `1256462595.36772`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-15T09:33:12+00:00`)
- **[F03]** Verified market cap (USD) = `$607.84M` (raw: `607836794.445834`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-15T09:33:12+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.91M` (raw: `2914242.83195105`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-15T09:33:12+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.07M` (raw: `3067786.766675762`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-15T09:33:12+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-15T09:33:12+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-15T09:33:12+00:00`)
- **[F08]** Total onchain holders = `824,363` (raw: `824363`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-15T09:33:12+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.72%` (raw: `64.7205`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-15T09:33:12+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.25M` (raw: `2253321.94`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-15T09:33:13+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.27M` (raw: `1274267.99`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-15T09:33:13+00:00`)
- **[F12]** Primary pool 24h price change = `-8.70%` (raw: `-8.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-15T09:33:13+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `42.6% (514 buys / 693 sells)` (raw: `42.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-15T09:33:13+00:00`)
- **[F14]** Primary pool age = `1001.3 days` (raw: `24030.4`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-15T09:33:13+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.29x` (raw: `1.29`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-15T09:33:12+00:00`)
- **[F16]** Top 10 holders combined share = `64.72%` (raw: `64.72`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-15T09:33:13+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.72%` (raw: `64.72`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-15T09:33:13+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-15T09:33:13+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-15T09:33:13+00:00`)
- **[F20]** Drawdown from 30-day high = `-33.39%` (raw: `-33.39`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-15T09:33:13+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.37x` (raw: `3.37`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-15T09:33:13+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-15T09:33:12+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-15T09:33:12+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-15T09:33:14+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-15T09:33:14+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-15T09:33:14+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.183821` (raw: `0.183821`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-15T09:33:14+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.38%` (raw: `0.38`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-15T09:33:14+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0005%` (raw: `-0.0005`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-15T09:33:14+00:00`)
- **[I01]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[N01]** News (TechFlow): USDD Centers on Core Security to Build Trust in the New Era of Digital Finance — https://www.techflowpost.com/en-US/article/36195/usdd-focus-on-security-building-trust-in-digital-finance
- **[N02]** News (Lookonchain): Altcoins continue their downtrend, with ZEC falling more than 13% in 24 hours. — https://lookonchain.com/feeds/85849
- **[N03]** News (BeInCrypto): Quantum Tokens Beat the Fed Hike. Now Their Gains Are Slipping Away  — https://beincrypto.com/quantum-leaders-give-back-price-gains/?utm_source=coingecko&utm_medium=syndication
- **[N04]** News (CryptoPotato): Pi Network’s PI Continues to Defy Market Sluggishness, BTC Taps $48K: Weekend Watch — https://cryptopotato.com/pi-networks-pi-continues-to-defy-market-sluggishness-btc-taps-48k-weekend-watch/
- **[N05]** News (BSC News): Quant (QNT) Up 6.5%, Ethereum Classic (ETC) Up 5.8% as Altcoins Rebound — https://bsc.news/news/quant-qnt-ethereum-classic-etc-gains?utm_source=coingecko&utm_medium=feed

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
