# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-23T18:43:52+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `10/100 (LOW)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (20/20 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
TwoStrangers (TWO) trades at a spot price of $0.002042 [F01] with a fully diluted valuation and verified market cap of $1.96M [F02, F03]. The asset carries a low risk score of 10/100 [RISK] and a cautious execution guard [RISK] due to a Jupiter quote gap exceeding normal parameters [RISK]. On-chain authority controls for both minting and freezing are successfully revoked [F25, F26], providing baseline safety against arbitrary supply inflation or account freezing.

## Market, Liquidity & Holder Analysis
Market activity reflects a twenty-four-hour DEX volume of $586.23K [F04] and single-sided token reserves across pools totaling $86.66K [F05]. Combined liquidity in the top five pools stands at $296.25K [F10], with the primary pumpswap pool contributing $140.98K [F11]. The twenty-four-hour volume-to-liquidity ratio is measured at 1.98x [F15], sitting comfortably below warning thresholds [RISK]. Price action over the last fifteen days shows a high of $0.006098 [F18] and a low of $0.000015 [F19], resulting in a drawdown of -66.51% [F20] from the peak. Volume lumpy-ness shows a peak-to-median daily volume ratio of 3.80x [F21].

Holder distribution is spread across twelve thousand thirty-eight on-chain holders [F08]. The top ten holders control 20.80% [F16] of the supply, which is within normal bounds [RISK]. The primary pool has an age of fourteen and three-tenths days [F14], a twenty-four-hour price change of +23.16% [F12], and a transaction split consisting of one thousand eight hundred eighty-four buys and one thousand nine hundred twenty-eight sells [F13], representing a buying share of forty-nine point four percent [F13].

## Context & Recent Signals
The asset holds a GeckoTerminal score of 83.4/100 [F06] with verified metadata [F07]. External context shows zero matched CoinGecko AI insights [F22] and zero matched CoinGecko news articles [F23]. On-chain execution via Jupiter yields a quote price of $0.002090 [F27] for a one thousand dollar USDC buy with a price impact of -0.0242% [F29], creating a +2.36% price gap [F28] compared to the spot price, which triggers a caution flag [RISK].

## Risks and Unknowns
The risk evaluation yielded zero block reasons and one caution reason regarding the Jupiter quote gap of +2.36% [RISK], which surpasses the 1.5% threshold [RISK]. 

The following coverage gaps and unknowns were logged:
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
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
| `[F01]` | market | Spot price (USD) | **$0.002042** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.96M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$1.96M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$586.23K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$86.66K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **83.4/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **12,038** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **20.80%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$296.25K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$140.98K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+23.16%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **49.4% (1,884 buys / 1,928 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **14.3 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.98x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **20.80%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **20.80%** | Calculated |
| `[F18]` | ohlcv | 15-day high price | **$0.006098** | Calculated |
| `[F19]` | ohlcv | 15-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 15-day high | **-66.51%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.80x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.002090** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+2.36%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0242%** | Direct API |

## 2. Rule-Based Risk Card — 10/100 (LOW) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $296,249 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 20.80% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 342.6h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.98x | > 15.0x | +0 |
| low_gt_score | **PASS** | 83.4 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +2.36% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $140.98K | $335.65K | 2026-12-09 |
| TWO / SOL | meteora | $51.62K | $123.32K | 2026-12-11 |
| TWO / SOL | meteora | $101.17K | $51.97K | 2026-12-09 |
| TWO / SOL | orca | $207.36 | $62.67K | 2026-12-09 |
| TWO / SOL | meteora-dlmm-pro | $2.26K | $2.46K | 2026-12-12 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (20/20 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002042` (raw: `0.002042045063`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T18:43:52+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.96M` (raw: `1958163.49655056`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T18:43:52+00:00`)
- **[F03]** Verified market cap (USD) = `$1.96M` (raw: `1958163.49655056`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T18:43:52+00:00`)
- **[F04]** 24h DEX volume (USD) = `$586.23K` (raw: `586231.713973667`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T18:43:52+00:00`)
- **[F05]** Single-sided token reserve across pools = `$86.66K` (raw: `86655.08944501063`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-23T18:43:52+00:00`)
- **[F06]** GeckoTerminal (GT) score = `83.4/100` (raw: `83.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-23T18:43:53+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-23T18:43:53+00:00`)
- **[F08]** Total onchain holders = `12,038` (raw: `12038`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-23T18:43:53+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `20.80%` (raw: `20.7974`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-23T18:43:53+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$296.25K` (raw: `296249.22`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-23T18:43:53+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$140.98K` (raw: `140980.9`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-23T18:43:53+00:00`)
- **[F12]** Primary pool 24h price change = `+23.16%` (raw: `23.16`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-23T18:43:53+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `49.4% (1,884 buys / 1,928 sells)` (raw: `49.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-23T18:43:53+00:00`)
- **[F14]** Primary pool age = `14.3 days` (raw: `342.6`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-23T18:43:53+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.98x` (raw: `1.98`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-23T18:43:52+00:00`)
- **[F16]** Top 10 holders combined share = `20.80%` (raw: `20.8`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-23T18:43:53+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `20.80%` (raw: `20.8`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-23T18:43:53+00:00`)
- **[F18]** 15-day high price = `$0.006098` (raw: `0.006098022035657781`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-23T18:43:53+00:00`)
- **[F19]** 15-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-23T18:43:53+00:00`)
- **[F20]** Drawdown from 15-day high = `-66.51%` (raw: `-66.51`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-23T18:43:53+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `3.80x` (raw: `3.8`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-23T18:43:53+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-23T18:43:52+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-23T18:43:52+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T18:43:54+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T18:43:54+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-23T18:43:54+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.002090` (raw: `0.00209`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-23T18:43:54+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+2.36%` (raw: `2.36`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-23T18:43:54+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0242%` (raw: `-0.0242`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-23T18:43:54+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
