# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-14T03:19:39+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (12/12 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) carries a low risk score of twenty-five out of one hundred [RISK] and an execution guard rating of allow [RISK]. The spot price is $0.201677 [F01], with a verified market cap of $669.44M [F03] and a fully diluted valuation of $1.38B [F02]. On-chain parameters show that both mint and freeze authorities are revoked [F25, F26]. However, holder concentration is elevated, and competitive pressures in perpetual futures are mounting [I01].

## Market, Liquidity & Holder Analysis
The token is trading at a thirty-day high of $0.274930 [F18] and a thirty-day low of $0.169370 [F19], representing a drawdown of twenty-six point sixty-four percent from its peak [F20]. Daily volume over twenty-four hours stands at $1.96M [F04], paired against a top-five pool combined liquidity of $2.18M [F10], yielding a volume-to-liquidity ratio of zero point ninety times [F15]. The primary pool on Meteora holds $1.37M [F11] in liquidity, a primary pool age of one thousand days [F14], and a twenty-four-hour buy transaction share of fifty-six point seven percent across five hundred thirty-six buys and four hundred ten sells [F13]. Single-sided token reserves across pools total $2.94M [F05], while volume lumpiness measured by the peak-to-median daily volume ratio is three point seventeen times [F21]. Total on-chain holders reach eight hundred twenty-four thousand four hundred eleven [F08]. The top ten holders control sixty-four point seventy-two percent of the supply [F09]. 

## Context & Recent Signals
Protocol development features several updates, including the rollout of Adaptive Swap beta to split large Solana trades for better execution efficiency without added fees [I02, I03, N04, N05]. Additionally, Jupiter Lend announced a restricted-access market to borrow against tokenized Bullish Shares [I04], and Jupiter Vaults integrated an Re7-curated USDC strategy backed by card receivables [I05]. In derivatives, Phoenix surpassed Jupiter in Solana perpetual futures open interest, reaching $88.6 million compared to Jupiter's $42.5 million [I01, N03]. Broader altcoin market movements showed gains in assets like Quant and Ethereum Classic alongside Bitcoin [N01, N02]. GeckoTerminal records a score of eighty-nine point six out of one hundred with verified metadata [F06, F07], and Jupiter execution quotes for a one-thousand-dollar USDC buy show a price of $0.201433 [F27] with a negligible price gap of minus zero point twelve percent [F28] and zero point zero zero two percent price impact [F29].

## Risks and Unknowns
The primary risk triggered on the risk card is holder concentration, where the top ten untagged holders own sixty-four point seventy-two percent of the supply, exceeding the fifty percent threshold [RISK]. The top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top ten wallets, meaning the untagged share equals the total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.201677** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.38B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$669.44M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.96M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$2.94M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,411** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.72%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.18M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.37M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+0.01%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **56.7% (536 buys / 410 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1000.0 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **0.90x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.72%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.72%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-26.64%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.17x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.201433** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.12%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0020%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,177,909 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.72% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24000.1h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 0.90x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.12% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.37M | $649.34K | 2024-03-19 |
| JUP / SOL | orca | $413.56K | $476.65K | 2026-05-01 |
| JUP / USDC | zerofi | $57.28K | $366.72K | 2026-06-16 |
| JUP / USDC | meteora | $173.81K | $88.63K | 2024-05-27 |
| JUP / SOL | meteora | $160.14K | $62.41K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (12/12 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.201677` (raw: `0.2016771875`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-14T03:19:39+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.38B` (raw: `1383805062.95235`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-14T03:19:39+00:00`)
- **[F03]** Verified market cap (USD) = `$669.44M` (raw: `669441045.572649`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-14T03:19:39+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.96M` (raw: `1962723.06445018`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-14T03:19:39+00:00`)
- **[F05]** Single-sided token reserve across pools = `$2.94M` (raw: `2935164.5468414333`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-14T03:19:39+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-14T03:19:40+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-14T03:19:40+00:00`)
- **[F08]** Total onchain holders = `824,411` (raw: `824411`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-14T03:19:40+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.72%` (raw: `64.7154`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-14T03:19:40+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.18M` (raw: `2177909.31`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-14T03:19:40+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.37M` (raw: `1373112.74`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-14T03:19:40+00:00`)
- **[F12]** Primary pool 24h price change = `+0.01%` (raw: `0.01`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-14T03:19:40+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `56.7% (536 buys / 410 sells)` (raw: `56.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-14T03:19:40+00:00`)
- **[F14]** Primary pool age = `1000.0 days` (raw: `24000.1`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-14T03:19:40+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `0.90x` (raw: `0.9`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-14T03:19:39+00:00`)
- **[F16]** Top 10 holders combined share = `64.72%` (raw: `64.72`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-14T03:19:40+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.72%` (raw: `64.72`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-14T03:19:40+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-14T03:19:40+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-14T03:19:40+00:00`)
- **[F20]** Drawdown from 30-day high = `-26.64%` (raw: `-26.64`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-14T03:19:40+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.17x` (raw: `3.17`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-14T03:19:40+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-14T03:19:39+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-14T03:19:39+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-14T03:19:41+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-14T03:19:41+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-14T03:19:41+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.201433` (raw: `0.201433`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-14T03:19:41+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.12%` (raw: `-0.12`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-14T03:19:41+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `0.0020%` (raw: `0.002`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-14T03:19:41+00:00`)
- **[I01]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[N01]** News (CryptoPotato): Pi Network’s PI Continues to Defy Market Sluggishness, BTC Taps $48K: Weekend Watch — https://cryptopotato.com/pi-networks-pi-continues-to-defy-market-sluggishness-btc-taps-48k-weekend-watch/
- **[N02]** News (BSC News): Quant (QNT) Up 6.5%, Ethereum Classic (ETC) Up 5.8% as Altcoins Rebound — https://bsc.news/news/quant-qnt-ethereum-classic-etc-gains?utm_source=coingecko&utm_medium=feed
- **[N03]** News (The Defiant): Phoenix Overtakes Jupiter in Solana Perps Open Interest — https://thedefiant.io/news/defi/phoenix-overtakes-jupiter-in-solana-perps-open-interest
- **[N04]** News (Lookonchain): Jupiter launches the Adaptive Swap beta, automatically splitting large swaps only when order splitting is more favorable. — https://lookonchain.com/feeds/85453
- **[N05]** News (Crypto Briefing): Jupiter launches Adaptive Swap in beta to split large Solana trades — https://cryptobriefing.com/jupiter-launches-adaptive-swap-beta/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
