# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-22T18:48:05+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (23/23 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
TwoStrangers (TWO) [meta] trades at a spot price of $0.001677 [F01] with a fully diluted valuation and verified market cap of $1.61M [F02, F03]. The asset records a risk score of zero out of one hundred [RISK], placing it at a low risk level [RISK] with an execution guard of allow [RISK]. On-chain authority checks show that both mintAuthority and freezeAuthority are revoked [F25, F26]. No coverage gaps were logged beyond the explicitly stated unknowns.

## Market, Liquidity & Holder Analysis
Combined liquidity across the top five pools sits at $282.31K [F10], with the primary pumpswap pool holding $123.78K [F11] and exhibiting an age of 13.3 days [F14] (three hundred eighteen point six hours [RISK]). The twenty-four-hour DEX volume is $738.78K [F04], yielding a volume-to-liquidity ratio of 2.62x [F15]. Single-sided token reserves across pools measure $88.82K [F05]. The primary pool experienced a 24-hour price change of -18.47% [F12] alongside a buy transaction share of 58.3% spanning 2,716 buys and 1,941 sells [F13]. The asset supports a total of 12,131 on-chain holders [F08]. The top ten holders control 22.08% of the supply [F09, F16, F17]. Over a 14-day window, the token reached a high of $0.006098 [F18] and a low of $0.000015 [F19], representing a drawdown of -72.50% [F20] from its peak. Peak-to-median daily volume lumpiness registers at 2.91x [F21].

## Context & Recent Signals
GeckoTerminal awards the token a score of 83.4 out of 100 [F06] with verified metadata [F07]. Executable pricing via Jupiter for a one thousand dollar USDC buy evaluates to $0.001700 [F27] with a price gap of +1.39% [F28] against the spot price and a reported price impact of -0.0096% [F29]. Zero matched CoinGecko AI insights [F22] and zero news articles [F23] were found.

## Risks and Unknowns
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001677** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.61M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$1.61M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$738.78K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$88.82K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **83.4/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **12,131** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **22.08%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$282.31K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$123.78K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-18.47%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **58.3% (2,716 buys / 1,941 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **13.3 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.62x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **22.08%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **22.08%** | Calculated |
| `[F18]` | ohlcv | 14-day high price | **$0.006098** | Calculated |
| `[F19]` | ohlcv | 14-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 14-day high | **-72.50%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **2.91x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.001700** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.39%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0096%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $282,313 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 22.08% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 318.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.62x | > 15.0x | +0 |
| low_gt_score | **PASS** | 83.4 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.39% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $123.78K | $317.13K | 2026-12-09 |
| TWO / SOL | meteora | $56.25K | $246.03K | 2026-12-11 |
| TWO / SOL | meteora | $100.70K | $93.47K | 2026-12-09 |
| TWO / SOL | orca | $363.15 | $69.03K | 2026-12-09 |
| TWO / SOL | meteora | $1.23K | $5.59K | 2026-12-15 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (23/23 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001677` (raw: `0.001677124904`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T18:48:05+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.61M` (raw: `1608238.58761392`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T18:48:05+00:00`)
- **[F03]** Verified market cap (USD) = `$1.61M` (raw: `1608238.59780556`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T18:48:05+00:00`)
- **[F04]** 24h DEX volume (USD) = `$738.78K` (raw: `738781.488664166`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T18:48:05+00:00`)
- **[F05]** Single-sided token reserve across pools = `$88.82K` (raw: `88816.9112724036`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T18:48:05+00:00`)
- **[F06]** GeckoTerminal (GT) score = `83.4/100` (raw: `83.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-22T18:48:06+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-22T18:48:06+00:00`)
- **[F08]** Total onchain holders = `12,131` (raw: `12131`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-22T18:48:06+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `22.08%` (raw: `22.0803`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-22T18:48:06+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$282.31K` (raw: `282312.78`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-22T18:48:06+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$123.78K` (raw: `123775.38`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-22T18:48:06+00:00`)
- **[F12]** Primary pool 24h price change = `-18.47%` (raw: `-18.47`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-22T18:48:06+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `58.3% (2,716 buys / 1,941 sells)` (raw: `58.3`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-22T18:48:06+00:00`)
- **[F14]** Primary pool age = `13.3 days` (raw: `318.6`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-22T18:48:06+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.62x` (raw: `2.62`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-22T18:48:05+00:00`)
- **[F16]** Top 10 holders combined share = `22.08%` (raw: `22.08`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-22T18:48:06+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `22.08%` (raw: `22.08`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-22T18:48:06+00:00`)
- **[F18]** 14-day high price = `$0.006098` (raw: `0.006098022035657781`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-22T18:48:07+00:00`)
- **[F19]** 14-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-22T18:48:07+00:00`)
- **[F20]** Drawdown from 14-day high = `-72.50%` (raw: `-72.5`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-22T18:48:07+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `2.91x` (raw: `2.91`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-22T18:48:07+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-22T18:48:05+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-22T18:48:05+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T18:48:07+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T18:48:07+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T18:48:07+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.001700` (raw: `0.0017`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-22T18:48:07+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.39%` (raw: `1.39`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-22T18:48:07+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0096%` (raw: `-0.0096`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-22T18:48:07+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
