# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-11T13:49:46+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `50/100 (MODERATE)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (11/11 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
TwoStrangers (TWO) [meta] is assigned a moderate risk score of fifty [RISK] out of one hundred [RISK] with an execution guard of caution [RISK]. The asset trades at a spot price of $0.000922 [F01] with a verified market capitalization of $884.03K [F03] and a fully diluted valuation of $884.03K [F02]. On-chain authorities for both minting [F25] and freezing [F26] have been successfully revoked, and the token operates on the SPL Token-2022 standard [F24]. However, caution is warranted due to a Jupiter quote gap of plus 1.87% [RISK], which exceeds the one point five percent threshold [RISK].

## Market, Liquidity & Holder Analysis
The token exhibits heavy trading activity with a twenty-four-hour DEX volume of $3.59M [F04]. Across the top five pools, combined liquidity sits at $137.91K [F10], with the primary pumpswap pool holding $76.22K [F11]. This drives a twenty-four-hour volume-to-liquidity ratio of twenty-six point zero two times [F15], triggering a risk warning for potential wash or spike behavior [RISK]. Single-sided token reserves across pools stand at $53.17K [F05]. Over the past three days, the price reached a high of $0.002921 [F18] and a low of $0.000015 [F19], resulting in a drawdown of sixty-eight point four four percent [F20] from its peak, alongside a peak-to-median daily volume lumpiness ratio of one point two eight times [F21]. The primary pool has a twenty-four-hour price change of minus forty-seven point two four percent [F12] and a buy transaction share of fifty-four point zero percent [F13], comprising sixteen thousand seven hundred fifty-six buys versus fourteen thousand two hundred eighty-eight sells [F13]. Holder distribution appears relatively dispersed, with a total of seven thousand two55 on-chain holders [F08] and a top ten holder concentration of nineteen point two three percent [F09], which passes normal concentration bounds [RISK].

## Context & Recent Signals
GeckoTerminal awards the asset a score of eighty-one point eight out of one hundred [F06], passing minimum threshold checks [RISK], alongside verified metadata status [F07]. Zero matched CoinGecko AI insights [F22] and zero news articles [F23] are currently available for the asset. The primary liquidity pool age is forty-nine point seven hours [RISK], or approximately two point one days [F14], triggering a young pool warning since it is under seventy-two hours old [RISK]. An executable one thousand dollar USDC buy on Jupiter yields an execution price of $0.000939 [F27] with a price impact of minus zero point zero one two five percent [F29] and a price gap of plus one point eight seven percent [F28] compared to the CoinGecko spot price.

## Risks and Unknowns
Triggered risk rules include a combined top-five pool liquidity below two hundred fifty thousand dollars [RISK], a primary liquidity pool younger than seventy-two hours [RISK], a twenty-four-hour volume exceeding fifteen times top-five liquidity [RISK], and a Jupiter price gap exceeding one point five percent [RISK]. 

Logged coverage gaps and unknowns include:
- Token includes bonding-curve launchpad metadata (graduated=True).
- Filtered one anomalous DEX pool(s) with anomalous reserve/volume ratios (greater than one hundred million dollars spoofed TVL or less than one thousand dollars drained liquidity).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id twostrangers.
- No CoinGecko News articles found for coin_id twostrangers.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Filtered 1 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.000922** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$884.03K** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$884.03K** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.59M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$53.17K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **81.8/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **7,255** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **19.23%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$137.91K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$76.22K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-47.24%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **54.0% (16,756 buys / 14,288 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **2.1 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **26.02x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **19.23%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **19.23%** | Calculated |
| `[F18]` | ohlcv | 3-day high price | **$0.002921** | Calculated |
| `[F19]` | ohlcv | 3-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 3-day high | **-68.44%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1.28x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (okx) | **$0.000939** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.87%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0125%** | Direct API |

## 2. Rule-Based Risk Card — 50/100 (MODERATE) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $137,914 | < $250,000 | +15 |
| holder_concentration | **PASS** | 19.23% | <= 30.0% | +0 |
| young_top_pool | **TRIGGERED** | 49.7h | < 72.0h | +15 |
| abnormal_vol_liq_ratio | **TRIGGERED** | 26.02x | > 15.0x | +10 |
| low_gt_score | **PASS** | 81.8 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +1.87% (impact -0.01%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $76.22K | $2.15M | 2026-12-09 |
| TWO / SOL | meteora | $46.45K | $954.71K | 2026-12-09 |
| TWO / SOL | meteora-dlmm-pro | $5.26K | $141.24K | 2026-12-09 |
| TWO / USDC | meteora-dlmm-pro | $9.72K | $45.21K | 2026-12-09 |
| TWO / MM | meteora | $261.63 | $11.12K | 2026-12-10 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (11/11 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.000922` (raw: `0.0009218720639`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-11T13:49:46+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$884.03K` (raw: `884031.230268147`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-11T13:49:46+00:00`)
- **[F03]** Verified market cap (USD) = `$884.03K` (raw: `884031.311257282`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-11T13:49:46+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.59M` (raw: `3588795.37417812`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-11T13:49:46+00:00`)
- **[F05]** Single-sided token reserve across pools = `$53.17K` (raw: `53169.071165510846`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-11T13:49:46+00:00`)
- **[F06]** GeckoTerminal (GT) score = `81.8/100` (raw: `81.8`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-11T13:49:46+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-11T13:49:46+00:00`)
- **[F08]** Total onchain holders = `7,255` (raw: `7255`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-11T13:49:46+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `19.23%` (raw: `19.2313`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-11T13:49:46+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$137.91K` (raw: `137913.54`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-11T13:49:46+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$76.22K` (raw: `76221.62`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-11T13:49:46+00:00`)
- **[F12]** Primary pool 24h price change = `-47.24%` (raw: `-47.24`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-11T13:49:46+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `54.0% (16,756 buys / 14,288 sells)` (raw: `54.0`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-11T13:49:46+00:00`)
- **[F14]** Primary pool age = `2.1 days` (raw: `49.7`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-11T13:49:46+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `26.02x` (raw: `26.02`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-11T13:49:46+00:00`)
- **[F16]** Top 10 holders combined share = `19.23%` (raw: `19.23`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-11T13:49:47+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `19.23%` (raw: `19.23`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-11T13:49:47+00:00`)
- **[F18]** 3-day high price = `$0.002921` (raw: `0.002921464844302188`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-11T13:49:47+00:00`)
- **[F19]** 3-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-11T13:49:47+00:00`)
- **[F20]** Drawdown from 3-day high = `-68.44%` (raw: `-68.44`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-11T13:49:47+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `1.28x` (raw: `1.28`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-11T13:49:47+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-11T13:49:46+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-11T13:49:46+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-11T13:49:47+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-11T13:49:47+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-11T13:49:47+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (okx) = `$0.000939` (raw: `0.000939`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-11T13:49:47+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.87%` (raw: `1.87`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-11T13:49:47+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0125%` (raw: `-0.0125`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-11T13:49:47+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
