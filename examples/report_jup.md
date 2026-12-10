# Dana Research Memo: Jupiter (JUP) on Solana

> **As of:** `2026-12-10T13:07:49+00:00` | **Mint:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (29/29 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN)

## Bottom line
Jupiter (JUP) [meta] trades at a spot price of $0.200888 [F01] with a fully diluted valuation of $1.38B [F02] and a verified market cap of $666.82M [F03]. The asset has a risk score of twenty-five [RISK] out of one hundred, resulting in a LOW [RISK] level and an ALLOW [RISK] execution guard status. On-chain token configuration reveals that both mint authority [F25] and freeze authority [F26] are revoked, mitigating supply inflation and wallet freeze risks.

## Market, Liquidity & Holder Analysis
The token records a twenty-four-hour DEX volume of $3.20M [F04] and single-sided token reserves of $3.17M [F05] across pools. Combined top-five pool liquidity reaches $2.46M [F10], anchored by the primary Meteora pool holding $1.39M [F11] in liquidity with an age of 996.4 days [F14]. The primary pool exhibited a 24-hour price change of -1.24% [F12] alongside a buy transaction share of 48.5% [F13] spanning five hundred seventy-seven buys and six hundred twelve sells [F13]. The volume-to-liquidity ratio rests at 1.30x [F15]. Over a thirty-day horizon, the token hit a high of $0.274930 [F18] and a low of $0.169370 [F19], reflecting a drawdown of -26.93% [F20] and a lumpiness ratio of 3.02x [F21]. GeckoTerminal assigns a score of 89.6 [F06] out of one hundred with verified metadata [F07]. Total on-chain holders equal 824,806 [F08], while the top 10 holders control a combined share of 64.70% [F09]. Jupiter executable quotes for a one-thousand USDC buy register at $0.200897 [F27] with a price gap of +0.00% [F28] and a negligible price impact of 0.0006% [F29]. Five [F22] AI insights and five [F23] news entries were captured.

## Context & Recent Signals
Ecosystem developments show that Jupiter Vaults integrated a Re7-curated USDC strategy backed by card receivables [I01, N01]. Jupiter secured top Solana spot DEX positioning, pulling in $2.68 billion in spot volume and $3.09 billion in perp volume over a single weekly interval [I02], achieving a 74% weekly volume share [I04, N03]. Additionally, the Jupiter Mobile app launched native SOL staking within its Earn tab [I03], and the Jupiter Bridge went live to facilitate transfers between TON and Solana supporting GRAM and USDT [I05]. Broader market conditions concurrently featured heavy liquidations across Solana perps, including $306 million during a market crash [N02] where Jupiter accounted for 81% of $117.8 million in perp DEX liquidations [N05].

## Risks and Unknowns
The risk model flagged a holder concentration trigger [RISK] because the top ten untagged holders own 64.70% [F17] of supply, exceeding the 50.0% threshold [RISK]. Zero [RISK] rules failed due to low liquidity [RISK], young pool age [RISK], abnormal volume spikes [RISK], low GeckoTerminal scores [RISK], active mint [RISK] or freeze authorities [RISK], or price divergence [RISK]. 

Known coverage gaps and unknowns logged for this asset: Top-holders beta endpoint returned zero [unknowns] labeled CEX, LP, or vault tags among the top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets [unknowns].

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.200888** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.38B** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$666.82M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.20M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$3.17M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **824,806** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **64.70%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$2.46M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (meteora) | **$1.39M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-1.24%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **48.5% (577 buys / 612 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **996.4 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.30x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **64.70%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **64.70%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.274930** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.169370** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-26.93%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.02x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$0.200897** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.00%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0006%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $2,463,680 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 64.70% | > 50.0% | +25 |
| young_top_pool | **PASS** | 23913.9h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.30x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.00% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| JUP / SOL | meteora | $1.39M | $1.04M | 2024-03-19 |
| JUP / SOL | orca | $423.14K | $1.42M | 2026-05-01 |
| JUP / USDC | meteora | $180.86K | $178.74K | 2024-05-27 |
| JUP / JitoSOL | meteora | $300.23K | $69.29K | 2024-03-19 |
| JUP / SOL | meteora | $164.91K | $77.22K | 2024-04-24 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.
- Repair warning: gemini:gemini-3.6-flash -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (29/29 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.200888` (raw: `0.2008881371`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-10T13:07:49+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.38B` (raw: `1378391006.32419`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-10T13:07:49+00:00`)
- **[F03]** Verified market cap (USD) = `$666.82M` (raw: `666821895.699823`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-10T13:07:49+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.20M` (raw: `3203033.03384608`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-10T13:07:49+00:00`)
- **[F05]** Single-sided token reserve across pools = `$3.17M` (raw: `3168692.6482486436`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` (as of `2026-12-10T13:07:49+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-10T13:07:49+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-10T13:07:49+00:00`)
- **[F08]** Total onchain holders = `824,806` (raw: `824806`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-10T13:07:49+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `64.70%` (raw: `64.7005`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` (as of `2026-12-10T13:07:49+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$2.46M` (raw: `2463679.61`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-10T13:07:49+00:00`)
- **[F11]** Primary pool liquidity (meteora) = `$1.39M` (raw: `1394527.93`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-10T13:07:49+00:00`)
- **[F12]** Primary pool 24h price change = `-1.24%` (raw: `-1.24`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` (as of `2026-12-10T13:07:49+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `48.5% (577 buys / 612 sells)` (raw: `48.5`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-10T13:07:49+00:00`)
- **[F14]** Primary pool age = `996.4 days` (raw: `23913.9`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-10T13:07:49+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.30x` (raw: `1.3`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-10T13:07:49+00:00`)
- **[F16]** Top 10 holders combined share = `64.70%` (raw: `64.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-10T13:07:50+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `64.70%` (raw: `64.7`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-10T13:07:50+00:00`)
- **[F18]** 30-day high price = `$0.274930` (raw: `0.27492960662843063`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-10T13:07:50+00:00`)
- **[F19]** 30-day low price = `$0.169370` (raw: `0.16937008456685257`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-10T13:07:50+00:00`)
- **[F20]** Drawdown from 30-day high = `-26.93%` (raw: `-26.93`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-10T13:07:50+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.02x` (raw: `3.02`) — `GET /onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-10T13:07:50+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jupiter-exchange-solana` (as of `2026-12-10T13:07:49+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jupiter-exchange-solana` (as of `2026-12-10T13:07:49+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:07:50+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:07:50+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:07:50+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$0.200897` (raw: `0.200897`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-10T13:07:50+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.00%` (raw: `0.0`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-10T13:07:50+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `0.0006%` (raw: `0.0006`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-10T13:07:50+00:00`)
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
