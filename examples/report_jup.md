# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-12T13:46:32+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (18/18 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) trades at a spot price of $0.194937 [F01] with a verified market cap of $647.07M [F03] and a fully diluted valuation of $1.34B [F02]. The asset receives a risk score of twenty-five out of one hundred [RISK] and an execution guard status of allow [RISK], backed by a GeckoTerminal score of 89.6 out of 100 [F06] and verified metadata [F07]. On-chain security checks confirm that both the mint authority [F25] and freeze authority [F26] have been revoked. However, heavy holder concentration presents the primary risk factor, triggering a caution rule [RISK].

## Market, Liquidity & Holder Analysis
The token's twenty-four-hour DEX volume registers at $2.82M [F04], paired against a top-five pool combined liquidity of $2.27M [F10]. Single-sided token reserves across pools stand at $3.12M [F05]. The primary Meteora liquidity pool holds $1.35M [F11] in liquidity, exhibits a twenty-four-hour price change of plus two point thirty-four percent [F12], and records a twenty-four-hour buy transaction share of forty-five point four percent across five hundred twenty-three buys and six hundred twenty-nine sells [F13]. The primary pool has an age of nine hundred ninety-eight point four days [F14], and the twenty-four-hour volume to top-five liquidity ratio is one point twenty-four times [F15]. Over a thirty-day window, JUP reached a high of $0.274930 [F18] and a low of $0.169370 [F19], creating a drawdown of twenty-nine point ten percent [F20] from its peak. Peak-to-median daily volume lumpy behavior is logged at three point zero four times [F21]. Total on-chain holders reach eight hundred twenty-four thousand four hundred eighty-seven [F08]. The top ten holders control sixty-four point seventy-one percent [F16] of the supply, which matches the untagged wallet share of sixty-four point seventy-one percent [F17] due to zero labeled exchange or liquidity pool wallets being detected in that cohort [RISK].

## Context & Recent Signals
Jupiter recently launched an Adaptive Swap beta feature designed to split large Solana trades into smaller components to improve execution efficiency without adding extra fees, returning any unfilled amounts to users [I01], [I02], [N01], [N02]. Additional developments include Jupiter Lend's plans for a restricted-access market allowing eligible users to borrow against tokenized bullish shares [I03], [N03], and Jupiter Vaults integrating an Re7-curated USDC strategy backed by card receivables [I04]. Performance-wise, Jupiter led Solana decentralized exchanges in spot volume with $2.68 billion and perpetual volume with $3.09 billion between November 30 and December 6 [I05]. Executable routing via Jupiter for a one thousand dollar USDC trade yields a price of $0.193384 [F27], showing a minor price gap of minus zero point eighty percent [F28] against the CoinGecko spot price with a negligible price impact of minus zero point zero zero zero two percent [F29].

## Risks and Unknowns
The risk model flagged a single rule regarding holder concentration, noting that the top ten untagged holders control sixty-four point seventy-one percent of supply, exceeding the fifty percent threshold [RISK]. All other evaluated rules passed, including liquidity depth ($2,270,721 actual vs $250,000 threshold), primary pool age (twenty-three thousand nine hundred sixty-two point six hours), volume-to-liquidity ratio (one point twenty-four times), GeckoTerminal score (eighty-nine point six), and active mint and freeze authorities which remain revoked [RISK]. The Jupiter price gap versus spot remains well within tolerance at minus zero point eighty percent [RISK]. 

The following coverage gaps and unknowns were logged: Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.194937** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.34B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$647.07M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.82M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.12M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,487** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.71%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.27M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.35M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+2.34%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **45.4% (523 buys / 629 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **998.4 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.24x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.71%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.71%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-29.10%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.04x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.193384** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.80%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0002%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,270,721 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.71% | > 50.0% | +25 |
| young_top_pool | **PASS** | 23962.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.24x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.80% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.35M | $800.85K | 2024-03-19 |
| JUP / SOL | orca | $413.16K | $1.04M | 2026-05-01 |
| JUP / USDC | zerofi | $56.75K | $546.18K | 2026-06-16 |
| JUP / JitoSOL | meteora | $291.60K | $70.60K | 2024-03-19 |
| JUP / USDC | meteora | $154.22K | $87.75K | 2024-05-27 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (18/18 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.194937` (raw: `0.1949374101`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-12T13:46:32+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.34B` (raw: `1337560178.79404`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-12T13:46:32+00:00`)
- **[F03]** Verified market cap (USD) = `$647.07M` (raw: `647069235.771598`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-12T13:46:32+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.82M` (raw: `2816617.72444786`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-12T13:46:32+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.12M` (raw: `3124633.6372176833`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-12T13:46:32+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-12T13:46:33+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-12T13:46:33+00:00`)
- **[F08]** Total onchain holders = `824,487` (raw: `824487`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-12T13:46:33+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.71%` (raw: `64.7105`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-12T13:46:33+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.27M` (raw: `2270720.81`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-12T13:46:33+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.35M` (raw: `1354989.82`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-12T13:46:33+00:00`)
- **[F12]** Primary pool 24h price change = `+2.34%` (raw: `2.34`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-12T13:46:33+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `45.4% (523 buys / 629 sells)` (raw: `45.4`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-12T13:46:33+00:00`)
- **[F14]** Primary pool age = `998.4 days` (raw: `23962.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-12T13:46:33+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.24x` (raw: `1.24`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-12T13:46:32+00:00`)
- **[F16]** Top 10 holders combined share = `64.71%` (raw: `64.71`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-12T13:46:33+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.71%` (raw: `64.71`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-12T13:46:33+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-12T13:46:33+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-12T13:46:33+00:00`)
- **[F20]** Drawdown from 30-day high = `-29.10%` (raw: `-29.1`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-12T13:46:33+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.04x` (raw: `3.04`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-12T13:46:33+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-12T13:46:32+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-12T13:46:32+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-12T13:46:33+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-12T13:46:33+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-12T13:46:33+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.193384` (raw: `0.193384`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-12T13:46:34+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.80%` (raw: `-0.8`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-12T13:46:34+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0002%` (raw: `-0.0002`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-12T13:46:34+00:00`)
- **[I01]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Leads Solana DEXs in Spot Volume with Billions in Weekly Trades (posted `2026-12-08T11:56:14.098232Z`)
- **[N01]** News (Lookonchain): Jupiter launches the Adaptive Swap beta, automatically splitting large swaps only when order splitting is more favorable. — https://lookonchain.com/feeds/85453
- **[N02]** News (Crypto Briefing): Jupiter launches Adaptive Swap in beta to split large Solana trades — https://cryptobriefing.com/jupiter-launches-adaptive-swap-beta/
- **[N03]** News (The Defiant): Jupiter Lend Plans Loans Against Tokenized Bullish Shares — https://thedefiant.io/news/defi/jupiter-lend-plans-loans-against-tokenized-bullish-shares
- **[N04]** News (Crypto Briefing): Project Jupiter campus in New Mexico tops out two more buildings — https://cryptobriefing.com/project-jupiter-new-mexico-tops-out-buildings/
- **[N05]** News (Lookonchain): Chainlink rolls out prediction market solution, adopted by platforms including Polymarket — https://lookonchain.com/feeds/85233

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
