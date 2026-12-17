# Dana Research Memo: パンチ (Punch) on Solana

> **As of:** `2026-12-15T09:34:43+00:00` | **Mint:** `NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` | **Arms Active:** `7/7` | **Risk:** `10/100 (LOW)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (14/14 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump)

## Bottom line
The token Punch (symbol Punch) is trading at $0.001261 [F01] with a verified market cap of $1.26M [F03] and a fully diluted valuation of $1.26M [F02]. Overall risk is rated as low with a score of ten [RISK] out of one hundred, featuring an execution guard of caution due to a Jupiter quote gap of plus two point zero six percent [RISK] exceeding the one point five percent threshold.

## Market, Liquidity & Holder Analysis
Spot price sits at $0.001261 [F01]. Over the past twenty-four hours, DEX volume reached $1.79M [F04], yielding a volume-to-top-five-liquidity ratio of five point thirty-six times [F15]. Combined liquidity across the top five pools stands at $334.03K [F10], with the primary pumpswap pool holding $248.95K [F11] in liquidity and an age of three hundred thirteen days [F14] (seven thousand five hundred twelve point six hours [RISK]). The primary pool experienced a twenty-four-hour price change of negative thirty-two point thirty-eight percent [F12] and handled six thousand three hundred five buys versus four thousand six hundred eighty-five sells, resulting in a buy transaction share of fifty-seven point four percent [F13]. Single-sided token reserves across pools equal $258.21K [F05]. On-chain holders total thirty-one thousand one hundred thirty-nine [F08], and the top ten holders share is twenty point thirty-seven percent [F09], all of which are untagged [F17]. Over a thirty-day window, the token reached a high of $0.008544 [F18] and a low of $0.000164 [F19], presenting an eighty-five point twenty-five percent drawdown [F20] and a peak-to-median daily volume lumpiness ratio of one thousand two hundred sixty-five point zero eight times [F21].

## Context & Recent Signals
The asset has five matched CoinGecko AI insights [F22] and zero news articles [F23]. Early trading saw a large buyer acquire roughly eight percent of supply at launch before exiting early [I01]. Subsequent signals noted widespread global viral exposure [I02], Binance-linked wallet accumulation involving roughly two thousand SOL and six hundred thousand tokens [I03], a KuCoin Alpha listing for the Punch/USDT pair [I04], and a whale realizing a roughly one thousand two hundred forty times profit on twelve point four nine million tokens valued near $398k [I05]. The token operates on the SPL Token-2022 standard [F24], with mint authority revoked [F25] and freeze authority revoked [F26]. The executable Jupiter price for a one thousand USDC buy is $0.001287 [F27], representing a price gap of plus two point zero six percent [F28] compared to the spot price, alongside a reported price impact of negative zero point zero zero thirty-eight percent [F29].

## Risks and Unknowns
The evaluation flagged one caution reason regarding a Jupiter quote gap of plus two point zero six percent [RISK] surpassing one point five percent [RISK]. All other rules passed, including top-five pool liquidity above two hundred fifty thousand dollars ($334,030 actual) [RISK], top ten untagged concentration within normal bounds (twenty point thirty-seven percent actual) [RISK], pool age exceeding seventy hours (seven thousand five hundred twelve point six hours actual) [RISK], twenty-four-hour volume under fifteen times liquidity (five point thirty-six times actual) [RISK], a GeckoTerminal score of ninety-one point seven [F06] (above fifty) [RISK], and revoked mint [F25] and freeze [F26] authorities. Logged unknowns and coverage gaps include: Token includes bonding-curve launchpad metadata (graduated=True); top-holders beta endpoint returned zero labeled CEX/LP/vault tags among the top ten wallets, meaning untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets; no CoinGecko News articles found for coin ID punch-2; and Token-2022 extensions detected on-chain include metadataPointer and tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko News articles found for coin_id 'punch-2'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001261** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.26M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$1.26M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.79M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$258.21K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **91.7/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **31,139** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **20.37%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$334.03K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$248.95K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-32.38%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **57.4% (6,305 buys / 4,685 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **313.0 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **5.36x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **20.37%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **20.37%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.008544** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000164** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-85.25%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1265.08x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.001287** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+2.06%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0038%** | Direct API |

## 2. Rule-Based Risk Card — 10/100 (LOW) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $334,030 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 20.37% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 7512.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 5.36x | > 15.0x | +0 |
| low_gt_score | **PASS** | 91.7 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +2.06% (impact -0.00%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| Punch / SOL | pumpswap | $248.95K | $1.25M | 2026-02-05 |
| Punch / SOL | meteora | $69.96K | $299.40K | 2026-02-14 |
| Punch / SOL | meteora | $10.36K | $228.41K | 2026-02-19 |
| Punch / SOL | meteora-dlmm-pro | $4.46K | $2.74K | 2026-12-11 |
| Punch / USDC | meteora | $316.82 | $5.41K | 2026-02-21 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (14/14 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001261` (raw: `0.001260644536`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-15T09:34:43+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.26M` (raw: `1260220.40332097`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-15T09:34:43+00:00`)
- **[F03]** Verified market cap (USD) = `$1.26M` (raw: `1260220.40333731`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-15T09:34:43+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.79M` (raw: `1790472.59654252`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-15T09:34:43+00:00`)
- **[F05]** Single-sided token reserve across pools = `$258.21K` (raw: `258213.0851844897`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump` (as of `2026-12-15T09:34:43+00:00`)
- **[F06]** GeckoTerminal (GT) score = `91.7/100` (raw: `91.7`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/info` (as of `2026-12-15T09:34:43+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/info` (as of `2026-12-15T09:34:43+00:00`)
- **[F08]** Total onchain holders = `31,139` (raw: `31139`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/info` (as of `2026-12-15T09:34:43+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `20.37%` (raw: `20.3694`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/info` (as of `2026-12-15T09:34:43+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$334.03K` (raw: `334029.5`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-15T09:34:43+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$248.95K` (raw: `248945.48`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` (as of `2026-12-15T09:34:43+00:00`)
- **[F12]** Primary pool 24h price change = `-32.38%` (raw: `-32.38`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` (as of `2026-12-15T09:34:43+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `57.4% (6,305 buys / 4,685 sells)` (raw: `57.4`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-15T09:34:43+00:00`)
- **[F14]** Primary pool age = `313.0 days` (raw: `7512.6`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-15T09:34:43+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `5.36x` (raw: `5.36`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-15T09:34:43+00:00`)
- **[F16]** Top 10 holders combined share = `20.37%` (raw: `20.37`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-15T09:34:44+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `20.37%` (raw: `20.37`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-15T09:34:44+00:00`)
- **[F18]** 30-day high price = `$0.008544` (raw: `0.008544152868208693`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-15T09:34:44+00:00`)
- **[F19]** 30-day low price = `$0.000164` (raw: `0.00016410893869941444`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-15T09:34:44+00:00`)
- **[F20]** Drawdown from 30-day high = `-85.25%` (raw: `-85.25`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-15T09:34:44+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `1265.08x` (raw: `1265.08`) — `GET /onchain/networks/solana/tokens/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-15T09:34:44+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=punch-2` (as of `2026-12-15T09:34:43+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=punch-2` (as of `2026-12-15T09:34:43+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-15T09:34:44+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-15T09:34:44+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-15T09:34:44+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.001287` (raw: `0.001287`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-15T09:34:44+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+2.06%` (raw: `2.06`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-15T09:34:44+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0038%` (raw: `-0.0038`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-15T09:34:44+00:00`)
- **[I01]** CoinGecko AI Insight: PUNCH Launch Saw Large Buyer Exit Early (posted `2026-02-25T19:56:10.639951Z`)
- **[I02]** CoinGecko AI Insight: PUNCH Achieves Widespread Global Viral Exposure (posted `2026-02-25T00:56:03.665509Z`)
- **[I03]** CoinGecko AI Insight: Binance-Linked Wallets Accumulate PUNCH (posted `2026-02-24T19:56:14.990561Z`)
- **[I04]** CoinGecko AI Insight: PUNCH Listed on KuCoin Alpha (posted `2026-02-24T11:56:48.033526Z`)
- **[I05]** CoinGecko AI Insight: PUNCH Whale Realizes Significant Profit (posted `2026-02-23T23:56:12.422665Z`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
