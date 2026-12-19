# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-19T03:58:10+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (9/9 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) is trading at a spot price of $0.205470 [F01] with a fully diluted valuation of $1.41B [F02] and a verified market cap of $682.03M [F03]. The asset logs an overall risk score of twenty-five out of one hundred [RISK] with a low risk level and an allow execution guard [RISK]. On-chain authorities for both minting and freezing are securely revoked [RISK], [F25], [F26], and executable quotes align closely with spot pricing [RISK]. However, heavy holder concentration warrants caution [RISK].

## Market, Liquidity & Holder Analysis
The token exhibits a thirty-day high of $0.254181 [F18] and a thirty-day low of $0.169370 [F19], presenting a current drawdown from its thirty-day high of nineteen point sixteen percent [F20]. Twenty-four-hour DEX volume stands at $2.57M [F04], paired against a top-five pool combined liquidity of $2.40M [F10], resulting in a volume-to-liquidity ratio of one point zero seven times [F15]. The primary Meteora liquidity pool holds $1.41M [F11] in liquidity, a primary pool age of one thousand and five days [F14], and a twenty-four-hour buy transaction share of forty-six point nine percent spanning five hundred and one buys versus five hundred and sixty-seven sells [F13]. Single-sided token reserves across pools equal $3.07M [F05]. On the holder distribution side, total on-chain holders reach eight hundred and twenty-four thousand one hundred and fifty-six [F08], while the top ten holders control sixty-four point seventy-four percent [F09], [F16] of the supply.

## Context & Recent Signals
Recent ecosystem developments highlight shifting competitive dynamics and product launches. Phoenix surpassed Jupiter in Solana perpetual futures open interest, reaching eighty-eight point six million dollars compared to Jupiter's forty-two point five million dollars [I01]. Concurrently, Jupiter introduced an Adaptive Swap beta feature designed to split large Solana trades into smaller components to enhance execution efficiency [I02], [I03]. Additional protocol updates include plans for Jupiter Lend to offer restricted-access borrowing against tokenized Bullish Shares [I04], and Jupiter Vaults integrating a Re7-curated USDC strategy backed by card receivables [I05]. External market news notes Oracle's Project Jupiter AI site updates [N01], dYdX governance proposals [N02], rising stablecoin card spending records reaching one point forty-eight billion dollars [N03], [N04], and corporate data center leverage reports [N05].

## Risks and Unknowns
The primary structural risk stems from holder concentration, where the top ten untagged wallets control sixty-four point seventy-four percent of the supply, triggering a rule violation threshold set above fifty percent [RISK], [F17]. Peak-to-median daily volume lumpiness is measured at three point seventy-five times [F21], and the GeckoTerminal score reads eighty-nine point six out of one hundred [F06], [RISK]. 

Coverage gaps logged:
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.205470** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.41B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$682.03M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.57M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.07M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,156** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.74%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.40M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.41M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+5.85%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **46.9% (501 buys / 567 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **1005.0 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.07x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.74%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.74%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.254181** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-19.16%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.75x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.205128** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.17%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,395,535 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.74% | > 50.0% | +25 |
| young_top_pool | **PASS** | 24120.8h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.07x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.17% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.41M | $772.09K | 2024-03-19 |
| JUP / SOL | orca | $413.33K | $828.78K | 2026-05-01 |
| JUP / USDC | zerofi | $57.57K | $485.67K | 2026-06-16 |
| JUP / USDC | meteora | $215.10K | $113.45K | 2024-05-27 |
| JUP / JitoSOL | meteora | $304.19K | $39.52K | 2024-03-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (9/9 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.205470` (raw: `0.2054696885`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T03:58:10+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.41B` (raw: `1409827250.72974`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T03:58:10+00:00`)
- **[F03]** Verified market cap (USD) = `$682.03M` (raw: `682029756.332999`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T03:58:10+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.57M` (raw: `2571786.39799872`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T03:58:10+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.07M` (raw: `3067570.5612032665`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-19T03:58:10+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-19T03:58:11+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-19T03:58:11+00:00`)
- **[F08]** Total onchain holders = `824,156` (raw: `824156`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-19T03:58:11+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.74%` (raw: `64.7354`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-19T03:58:11+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.40M` (raw: `2395534.51`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-19T03:58:11+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.41M` (raw: `1405335.95`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-19T03:58:11+00:00`)
- **[F12]** Primary pool 24h price change = `+5.85%` (raw: `5.85`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-19T03:58:11+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `46.9% (501 buys / 567 sells)` (raw: `46.9`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-19T03:58:11+00:00`)
- **[F14]** Primary pool age = `1005.0 days` (raw: `24120.8`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-19T03:58:11+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.07x` (raw: `1.07`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-19T03:58:10+00:00`)
- **[F16]** Top 10 holders combined share = `64.74%` (raw: `64.74`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-19T03:58:11+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.74%` (raw: `64.74`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-19T03:58:11+00:00`)
- **[F18]** 30-day high price = `$0.254181` (raw: `0.2541809188929491`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-19T03:58:11+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-19T03:58:11+00:00`)
- **[F20]** Drawdown from 30-day high = `-19.16%` (raw: `-19.16`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-19T03:58:11+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.75x` (raw: `3.75`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-19T03:58:11+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-19T03:58:10+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-19T03:58:10+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:58:12+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:58:12+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:58:12+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.205128` (raw: `0.205128`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-19T03:58:12+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.17%` (raw: `-0.17`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-19T03:58:12+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-19T03:58:12+00:00`)
- **[I01]** CoinGecko AI Insight: Phoenix Overtakes Jupiter in Solana Perpetual Futures Open Interest (posted `2026-12-12T15:56:03.075285Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Large Solana Trades (posted `2026-12-11T22:56:26.300590Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Launches Adaptive Swap Beta for Solana Trades (posted `2026-12-11T16:55:56.897651Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Lend to Offer Loans Against Tokenized Bullish Shares (posted `2026-12-11T13:56:26.564454Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[N01]** News (Crypto Briefing): UBS reports positive signs at Oracle’s Project Jupiter AI site in New Mexico — https://cryptobriefing.com/ubs-oracle-project-jupiter-site-visit/
- **[N02]** News (TechFlow): dYdX launches on-chain vote to close 27 token markets — https://www.techflowpost.com/en-US/newsletter/150014/dydx-on-chain-vote-to-close-27-token-markets
- **[N03]** News (Lookonchain): Stablecoin card spending hit a record $1.48 billion in November, up 157% from January. — https://lookonchain.com/feeds/86100
- **[N04]** News (Blockonomi): Stablecoin Card Spending Hits Record $1.48B, Surges 157% — https://blockonomi.com/stablecoin-card-spending-hits-record-1-48b-surges-157/
- **[N05]** News (TechFlow): Behind Oracle's Glowing Financial Report: 200 Billion in Highly Leveraged AI Data Centers, Equity Has Shrunk by 40% — https://www.techflowpost.com/en-US/article/36212/oracle-earnings-ai-datacenter-leverage-equity

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
