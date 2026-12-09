# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-09T11:55:21+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
**Jupiter (JUP)** on Solana currently trades at $0.197586 [F01] with $2.03M [F04] in 24h DEX volume across $2.44M [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **25/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 64.70% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.197586** [F01]; Fully diluted valuation (FDV): **$1.36B** [F02]; Verified market cap (USD): **$655.86M** [F03]; 24h DEX volume (USD): **$2.03M** [F04]; Single-sided token reserve across pools: **$3.27M** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$2.44M** [F10]; Primary pool liquidity (meteora): **$1.38M** [F11]; Primary pool 24h price change: **-2.70%** [F12]; Primary pool 24h buy transaction share: **41.0% (267 buys / 384 sells)** [F13]; Primary pool age: **995.4 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **0.83x** [F15].
- **Holders:** Top 10 holders combined share: **64.70%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **64.70%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.274930** [F18]; 30-day low price: **$0.169370** [F19]; Drawdown from 30-day high: **-28.13%** [F20]; Peak-to-median daily volume ratio (lumpiness): **2.98x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (jupiterz): **$0.197176** [F27]; Jupiter quote vs CoinGecko spot price gap: **-0.21%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0002%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables — Jupiter Vaults integrated a new Re7-curated USDC strategy. This strategy is backed by card receivables, potentially increasing stablecoin utility and bridging DeFi with traditional finance.
- **CoinGecko AI Insight [I02]:** Jupiter Leads Solana DEXs in Spot Volume with Billions in Weekly Trades — Jupiter recorded $2.68 billion in spot DEX volume and $3.09 billion in perp DEX volume from Nov. 30 to Dec. 6, becoming the top Solana spot DEX.
- **CoinGecko AI Insight [I03]:** Jupiter Mobile App Introduces Native SOL Staking — Jupiter Mobile app has integrated native SOL staking, now accessible in its 'Earn' tab. Users can utilize this feature to stake and earn on their Solana (SOL) holdings.
- **News [N01] (Crypto Briefing):** Jupiter Vaults adds Re7-curated USDC strategy backed by card receivables
- **News [N02] (SolanaFloor):** Solana Perps Faced $306M in Weekly Liquidations as Lending Withdrawals Accelerate During Market Crash
- **News [N03] (Crypto Briefing):** Jupiter regains Solana aggregator dominance with 74% weekly volume share

## Risks and Unknowns
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.197586** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.36B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$655.86M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$2.03M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.27M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,764** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.70%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.44M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.38M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-2.70%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **41.0% (267 buys / 384 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **995.4 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **0.83x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.70%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.70%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-28.13%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **2.98x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.197176** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.21%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0002%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,440,918 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.70% | > 50.0% | +25 |
| young_top_pool | **PASS** | 23888.7h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 0.83x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.21% | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.38M | $550.44K | 2024-03-19 |
| JUP / SOL | orca | $418.47K | $1.02M | 2026-05-01 |
| JUP / USDC | meteora | $177.77K | $99.23K | 2024-05-27 |
| JUP / JitoSOL | meteora | $300.09K | $36.63K | 2024-03-19 |
| JUP / SOL | meteora | $163.91K | $42.72K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Provider warning: gemini:gemini-3.5-flash-lite -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Provider warning: gemini:gemini-3.6-flash -> Client error '429 Too Many Requests' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429
- Provider warning: gemini:gemini-3.8-flash -> The read operation timed out
- Provider warning: groq:llama-3.3-70b-versatile -> HTTP 403: {"error":{"message":"Access denied. Please check your network settings."}}
- Provider warning: groq:openai/gpt-oss-120b -> HTTP 403: {"error":{"message":"Access denied. Please check your network settings."}}
- No LLM key active or all providers failed; using deterministic grounded renderer.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.197586` (raw: `0.197586167`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T11:55:21+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.36B` (raw: `1355734595.40479`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T11:55:21+00:00`)
- **[F03]** Verified market cap (USD) = `$655.86M` (raw: `655861437.845783`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T11:55:21+00:00`)
- **[F04]** 24h DEX volume (USD) = `$2.03M` (raw: `2027451.53593601`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T11:55:21+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.27M` (raw: `3272009.2791245147`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-09T11:55:21+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-09T11:55:23+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-09T11:55:23+00:00`)
- **[F08]** Total onchain holders = `824,764` (raw: `824764`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-09T11:55:23+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.70%` (raw: `64.6981`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-09T11:55:23+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.44M` (raw: `2440917.58`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-09T11:55:24+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.38M` (raw: `1380676.81`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-09T11:55:24+00:00`)
- **[F12]** Primary pool 24h price change = `-2.70%` (raw: `-2.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-09T11:55:24+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `41.0% (267 buys / 384 sells)` (raw: `41.0`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-09T11:55:24+00:00`)
- **[F14]** Primary pool age = `995.4 days` (raw: `23888.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-09T11:55:24+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `0.83x` (raw: `0.83`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-09T11:55:21+00:00`)
- **[F16]** Top 10 holders combined share = `64.70%` (raw: `64.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-09T11:55:25+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.70%` (raw: `64.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-09T11:55:25+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-09T11:55:27+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-09T11:55:27+00:00`)
- **[F20]** Drawdown from 30-day high = `-28.13%` (raw: `-28.13`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-09T11:55:27+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `2.98x` (raw: `2.98`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-09T11:55:27+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-09T11:55:21+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-09T11:55:21+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T11:55:29+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T11:55:29+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-09T11:55:29+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.197176` (raw: `0.197176`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-09T11:55:31+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `-0.21%` (raw: `-0.21`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-09T11:55:31+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0002%` (raw: `-0.0002`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-09T11:55:31+00:00`)
- **[I01]** CoinGecko AI Insight: Jupiter Vaults Adds Re7-Curated USDC Strategy Backed by Card Receivables (posted `2026-12-08T14:56:17.671936Z`)
- **[I02]** CoinGecko AI Insight: Jupiter Leads Solana DEXs in Spot Volume with Billions in Weekly Trades (posted `2026-12-08T11:56:14.098232Z`)
- **[I03]** CoinGecko AI Insight: Jupiter Mobile App Introduces Native SOL Staking (posted `2026-12-07T17:57:15.576693Z`)
- **[I04]** CoinGecko AI Insight: Jupiter Achieves 74% Weekly Volume Share in Solana DEX Market (posted `2026-12-07T12:56:19.531745Z`)
- **[I05]** CoinGecko AI Insight: Jupiter Bridge Launches for TON and Solana Transfers (posted `2026-12-07T11:56:07.752861Z`)
- **[N01]** News (Crypto Briefing): Jupiter Vaults adds Re7-curated USDC strategy backed by card receivables — https://cryptobriefing.com/jupiter-vaults-plume-nopal-usdc-strategy/
- **[N02]** News (SolanaFloor): Solana Perps Faced $306M in Weekly Liquidations as Lending Withdrawals Accelerate During Market Crash — https://solanafloor.com/news/solana-perps-faced-306-m-in-weekly-liquidations
- **[N03]** News (Crypto Briefing): Jupiter regains Solana aggregator dominance with 74% weekly volume share — https://cryptobriefing.com/jupiter-regains-solana-aggregator-market-share/
- **[N04]** News (PANews (EN)): DeFi and AI Tokens Rally Broadly, RAY Up Over 21% in 24 Hours — https://www.panewslab.com/en/articles/01a24b62-62f3-75a2-b017-3a82e3d46c53
- **[N05]** News (Crypto Briefing): Jupiter accounts for 81% of $117.8 million in Solana perp DEX liquidations — https://cryptobriefing.com/jupiter-81-percent-solana-perp-liquidations/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
