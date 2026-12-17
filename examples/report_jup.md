# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-17T17:40:36+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (9/9 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) [meta] trades at a spot price of $0.201624 [F01] with a verified market cap of $669.27M [F03] and a fully diluted valuation of $1.38B [F02]. The asset earns an overall risk score of twenty-five [RISK] out of one hundred [RISK] and an execution guard status of ALLOW [RISK], backed by a low-risk profile with revoked mint [F25] and freeze authorities [F26]. However, heavy holder concentration warrants close supervision.

## Market, Liquidity & Holder Analysis
The token exhibits a thirty-day high of $0.274930 [F18] and a thirty-day low of $0.169370 [F19], presenting a drawdown of twenty-six point sixty-six percent [F20] from its peak. Twenty-four-hour DEX volume rests at $3.42M [F04], paired against a top-five pool combined liquidity of $2.17M [F10]. The volume-to-liquidity ratio sits at a healthy one point fifty-eight times [F15], while peak-to-median daily volume lumpiness reaches three point fifty-three times [F21]. Single-sided token reserves across pools amount to $3.00M [F05]. Primary liquidity resides on Meteora [F11], featuring $1.37M [F11] in depth, a primary pool age of one thousand three point six days [F14], a twenty-four-hour price change of plus thirteen point twelve percent [F12], and a buy transaction share of forty-eight point four percent [F13] spanning five hundred ninety-two buys and six hundred thirty sells [F13]. On-chain metrics track eight hundred twenty-four thousand two hundred fifteen total holders [F08]. Conversely, holder concentration is elevated: the top ten holders control sixty-four point seventy-three percent [F09] of the supply, triggering a risk warning for holder concentration [RISK]. Executable quotes via Jupiter align cleanly with CoinGecko spot pricing, showing a negligible price gap of minus zero point zero five percent [F28] and minimal price impact of minus zero point zero zero zero nine percent [F29] on a one thousand dollar buy [F27].

## Context & Recent Signals
GeckoTerminal assigns the asset a score of eighty-nine point six out of one hundred [F06] alongside verified metadata status [F07]. Ecosystem context reflects five matched CoinGecko AI insights [F22] and five matched news articles [F23]. Noteworthy protocol developments include Phoenix surpassing Jupiter in Solana perpetual futures open interest—reaching eighty-eight point six million dollars compared to Jupiter's forty-two million five hundred thousand dollars on December eleventh [I01]. Jupiter has introduced an Adaptive Swap beta feature designed to split large trades for improved execution efficiency without extra fees [I02, I03]. Additional product expansions feature Jupiter Lend planning a restricted-access market to borrow against tokenized Bullish Shares [I04], and Jupiter Vaults integrating an Re7-curated USDC strategy backed by card receivables [I05]. Broader market notes highlight macro and sector dynamics, including stablecoin card spending reaching a record one point four eight billion dollars in November [N02, N03] and various on-chain governance and market closure actions across competing venues [N01, N05].

## Risks and Unknowns
The risk evaluation engine registered zero block reasons and zero caution reasons [RISK], clearing execution with an ALLOW directive [RISK]. Rules evaluated successfully include liquidity depth [RISK], young top pool check [RISK], abnormal volume-to-liquidity ratio [RISK], GeckoTerminal score [RISK], revoked mint authority [RISK], revoked freeze authority [RISK], and Jupiter price gap consistency [RISK]. The singular rule triggered was holder concentration critical, noting that the top ten untagged holders own sixty-four point seventy-three percent [RISK] of the supply against a threshold of greater than fifty percent [RISK]. 

The following coverage gap was explicitly logged in unknowns:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.201624** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.38B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$669.27M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.42M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.00M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,215** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.73%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.17M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.37M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+13.12%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **48.4% (592 buys / 630 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1003.6 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.58x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.73%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.73%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-26.66%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.53x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.201525** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.05%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0009%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,172,563 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.73% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24086.5h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.58x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.05% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.37M | $998.58K | 2024-03-19 |
| JUP / SOL | orca | $412.93K | $1.29M | 2026-05-01 |
| JUP / USDC | zerofi | $57.24K | $468.66K | 2026-06-16 |
| JUP / USDC | meteora | $175.46K | $120.00K | 2024-05-27 |
| JUP / SOL | meteora | $159.14K | $95.20K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (9/9 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.201624` (raw: `0.2016243186`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T17:40:36+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.38B` (raw: `1383442302.23293`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T17:40:36+00:00`)
- **[F03]** Verified market cap (USD) = `$669.27M` (raw: `669265554.165401`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T17:40:36+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.42M` (raw: `3424849.5663762`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T17:40:36+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.00M` (raw: `2999731.918782822`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-17T17:40:36+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-17T17:40:36+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-17T17:40:36+00:00`)
- **[F08]** Total onchain holders = `824,215` (raw: `824215`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-17T17:40:36+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.73%` (raw: `64.7328`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-17T17:40:36+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.17M` (raw: `2172563.12`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-17T17:40:36+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.37M` (raw: `1367793.3`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-17T17:40:36+00:00`)
- **[F12]** Primary pool 24h price change = `+13.12%` (raw: `13.12`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-17T17:40:36+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `48.4% (592 buys / 630 sells)` (raw: `48.4`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-17T17:40:36+00:00`)
- **[F14]** Primary pool age = `1003.6 days` (raw: `24086.5`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-17T17:40:36+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.58x` (raw: `1.58`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-17T17:40:36+00:00`)
- **[F16]** Top 10 holders combined share = `64.73%` (raw: `64.73`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-17T17:40:36+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.73%` (raw: `64.73`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-17T17:40:36+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-17T17:40:36+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-17T17:40:36+00:00`)
- **[F20]** Drawdown from 30-day high = `-26.66%` (raw: `-26.66`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-17T17:40:36+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.53x` (raw: `3.53`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-17T17:40:36+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-17T17:40:36+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-17T17:40:36+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T17:40:37+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T17:40:37+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T17:40:37+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.201525` (raw: `0.201525`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-17T17:40:37+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.05%` (raw: `-0.05`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-17T17:40:37+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0009%` (raw: `-0.0009`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-17T17:40:37+00:00`)
- **[I01]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[N01]** News (TechFlow): dYdX launches on-chain vote to close 27 token markets — https://www.techflowpost.com/en-US/newsletter/150014/dydx-on-chain-vote-to-close-27-token-markets
- **[N02]** News (Lookonchain): Stablecoin card spending hit a record $1.48 billion in November, up 157% from January. — https://lookonchain.com/feeds/86100
- **[N03]** News (Blockonomi): Stablecoin Card Spending Hits Record $1.48B, Surges 157% — https://blockonomi.com/stablecoin-card-spending-hits-record-1-48b-surges-157/
- **[N04]** News (TechFlow): Behind Oracle's Glowing Financial Report: 200 Billion in Highly Leveraged AI Data Centers, Equity Has Shrunk by 40% — https://www.techflowpost.com/en-US/article/36212/oracle-earnings-ai-datacenter-leverage-equity
- **[N05]** News (TechFlow): Velocity Shut Down: No Matter How Fast Solana Runs, It Can't Save Perpetual Contracts on General-Purpose Chains — https://www.techflowpost.com/en-US/article/36210/velocity-shutdown-solana-perps-general-purpose-chains

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
