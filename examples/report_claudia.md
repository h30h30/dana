# Dana Research Memo: Claudia (CLAUDIA) on Solana

> **As of:** `2026-12-10T13:08:04+00:00` | **Mint:** `2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (17/17 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM)

## Bottom line
Claudia (CLAUDIA) [N01] trades at a spot price of $0.012451 [F01] with a fully diluted valuation and verified market cap of $11.78M [F02] [F03]. The asset carries a risk score of zero [RISK] and a LOW [RISK] risk level with an ALLOW [RISK] execution guard, backed by a GeckoTerminal score of 93.2 out of one hundred [F06] and verified metadata [F07]. No coverage gaps were logged [unknowns].

## Market, Liquidity & Holder Analysis
The token exhibits a twenty-four-hour DEX volume of $1.77M [F04] and single-sided token reserves of $374.63K [F05]. Top-five pools hold a combined liquidity of $867.29K [F10], led by a primary pump-swap pool with $520.10K [F11] in liquidity that is sixty-four point five days old [F14]. The primary pool recorded a twenty-four-hour price change of -17.84% [F12] and a buy transaction share of fifty point eight percent spanning five thousand two hundred sixty-three buys and five thousand one hundred four sells [F13]. The ratio of twenty-four-hour volume to top-five liquidity sits at 2.04x [F15]. On-chain distribution spans nineteen thousand four hundred seventy-six holders [F08], where the top ten wallets control twenty point eight percent [F09] [F16] [F17]. Over a thirty-day window, CLAUDIA reached a high of $0.023934 [F18] and a low of $0.003671 [F19], representing a drawdown of -48.05% [F20] alongside a peak-to-median daily volume lumpiness ratio of 10.69x [F21].

## Context & Recent Signals
Zero matching CoinGecko AI insights were recorded [F22], while five news articles were retrieved [F23]. Key headlines include coverage of CLAUDIA surpassing a twelve million dollar market capitalization at an all-time high [N01], alongside macroeconomic commentary regarding Federal Reserve rate debates [N02] [N03] [N04] and personnel updates from PANews [N05]. On-chain execution via Jupiter yields a price of $0.012380 for a one thousand dollar USDC buy [F27] with a minor price gap of -0.57% [F28] relative to spot and a reported price impact of -0.0049% [F29].

## Risks and Unknowns
On-chain parameters show the token operates under the SPL Token-2022 standard [F24] with both mintAuthority [F25] and freezeAuthority [F26] successfully revoked. Identified unknowns include the token featuring bonding-curve launchpad metadata indicating graduation [unknowns], the top-holders beta endpoint returning zero labeled CEX, LP, or vault tags among the top ten wallets so untagged concentration may include unlabeled protocol or exchange custody wallets [unknowns], the absence of CoinGecko AI insights for coin ID claudia-2 [unknowns], and Token-2022 extensions detected on-chain including metadataPointer and tokenMetadata [unknowns].

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'claudia-2'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.012451** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$11.78M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$11.78M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.77M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$374.63K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **93.2/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **19,476** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **20.28%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$867.29K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$520.10K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-17.84%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **50.8% (5,263 buys / 5,104 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **64.5 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.04x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **20.28%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **20.28%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.023934** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.003671** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-48.05%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **10.69x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.012380** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.57%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0049%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $867,292 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 20.28% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 1547.4h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.04x | > 15.0x | +0 |
| low_gt_score | **PASS** | 93.2 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.57% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| CLAUDIA / SOL | pumpswap | $520.10K | $1.19M | 2026-10-07 |
| CLAUDIA / SOL | meteora | $230.52K | $329.90K | 2026-10-15 |
| CLAUDIA / SOL | meteora | $45.57K | $69.81K | 2026-12-01 |
| CLAUDIA / USDC | meteora | $29.87K | $85.26K | 2026-10-10 |
| CLAUDIA / SOL | meteora | $41.23K | $60.21K | 2026-12-08 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (17/17 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.012451` (raw: `0.01245068605`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-10T13:08:04+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$11.78M` (raw: `11780979.9736083`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-10T13:08:04+00:00`)
- **[F03]** Verified market cap (USD) = `$11.78M` (raw: `11780979.976069`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-10T13:08:04+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.77M` (raw: `1772071.74674447`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-10T13:08:04+00:00`)
- **[F05]** Single-sided token reserve across pools = `$374.63K` (raw: `374625.96210422774`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM` (as of `2026-12-10T13:08:04+00:00`)
- **[F06]** GeckoTerminal (GT) score = `93.2/100` (raw: `93.2`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-10T13:08:04+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-10T13:08:04+00:00`)
- **[F08]** Total onchain holders = `19,476` (raw: `19476`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-10T13:08:04+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `20.28%` (raw: `20.2846`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/info` (as of `2026-12-10T13:08:04+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$867.29K` (raw: `867292.3`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-10T13:08:34+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$520.10K` (raw: `520104.66`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` (as of `2026-12-10T13:08:34+00:00`)
- **[F12]** Primary pool 24h price change = `-17.84%` (raw: `-17.84`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` (as of `2026-12-10T13:08:34+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `50.8% (5,263 buys / 5,104 sells)` (raw: `50.8`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-10T13:08:34+00:00`)
- **[F14]** Primary pool age = `64.5 days` (raw: `1547.4`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-10T13:08:34+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.04x` (raw: `2.04`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-10T13:08:04+00:00`)
- **[F16]** Top 10 holders combined share = `20.28%` (raw: `20.28`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-10T13:08:35+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `20.28%` (raw: `20.28`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-10T13:08:35+00:00`)
- **[F18]** 30-day high price = `$0.023934` (raw: `0.023933557883980546`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-10T13:08:35+00:00`)
- **[F19]** 30-day low price = `$0.003671` (raw: `0.003671258407628044`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-10T13:08:35+00:00`)
- **[F20]** Drawdown from 30-day high = `-48.05%` (raw: `-48.05`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-10T13:08:35+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `10.69x` (raw: `10.69`) — `GET /onchain/networks/solana/tokens/2j5SaS7xy776qCBpyPQbZjyQSAtKiFgrwjfErthnW2ZM/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-10T13:08:35+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=claudia-2` (as of `2026-12-10T13:08:04+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=claudia-2` (as of `2026-12-10T13:08:04+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:08:35+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:08:35+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:08:35+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.012380` (raw: `0.01238`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-10T13:08:35+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.57%` (raw: `-0.57`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-10T13:08:35+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0049%` (raw: `-0.0049`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-10T13:08:35+00:00`)
- **[N01]** News (Lookonchain): Solana-based meme coin CLAUDIA has surpassed a market capitalization of $12 million, hitting an all-time high. — https://lookonchain.com/feeds/83532
- **[N02]** News (Lookonchain): Analysis: Following the midterm elections, the Federal Reserve will focus its efforts on controlling inflation, and if the Iran conflict is resolved, no further interest rate hikes will be necessary. — https://lookonchain.com/feeds/80643
- **[N03]** News (BeInCrypto): 2 Fed Debates Could Move Bitcoin and Gold Now That a Hold Is Priced In — https://beincrypto.com/fed-debates-bitcoin-gold-hold-priced-in/
- **[N04]** News (PANews (EN)): "Sahm Rule" Creator: The Fed Can't Wait Any Longer, an October Rate Hike Is the Safer "Insurance" — https://www.panewslab.com/en/articles/01a15dfd-28f1-72de-83cb-989a0854d334
- **[N05]** News (PANews (EN)): Bybit营销主管Claudia因个人原因宣布离职 — https://www.panewslab.com/en/articles/01a1597b-9d7f-711d-866e-d53ecb928f1f

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
