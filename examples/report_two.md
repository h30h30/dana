# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-21T20:51:27+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `10/100 (LOW)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (20/20 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
TwoStrangers (TWO) [meta] is trading at a spot price of $0.001866 [F01] with a verified market cap and fully diluted valuation of $1.79M [F02] [F03]. The asset carries a low risk score of 10/100 [RISK] and a CAUTION execution guard [RISK] driven by a Jupiter quote gap of plus 1.57% [RISK], which exceeds the threshold of 1.5% [RISK]. On-chain security parameters show that both the mintAuthority and freezeAuthority are revoked [RISK] under the SPL Token-2022 standard [F24]. 

## Market, Liquidity & Holder Analysis
The token's twenty-four-hour DEX volume stands at $741.43K [F04], yielding a volume-to-top-five-liquidity ratio of 2.33x [F15] against a combined top-five pool liquidity of $318.62K [F10]. The primary pump-swap liquidity pool holds $129.31K [F11], has an age of twelve point four days [F14], and recorded a negative price change of 13.58% [F12] alongside a buy transaction share of 48.8% spanning three thousand sixty-five buys versus three thousand two hundred nineteen sells [F13]. Single-sided token reserves across pools equal $94.04K [F05]. Total on-chain holders are twelve thousand four hundred fifty-five [F08], with the top ten holders controlling a combined share of 20.15% [F09] [F16]. The thirteen-day high price reached $0.006098 [F18] and the low reached $0.000015 [F19], resulting in a drawdown of 69.40% [F20] and a peak-to-median daily volume lumpiness ratio of 2.36x [F21]. The executable Jupiter price for a one thousand dollar USDC buy is $0.001895 [F27] with a price impact of minus 0.0222% [F29].

## Context & Recent Signals
GeckoTerminal awards the token a score of 83.4/100 [F06] with verified metadata [F07]. Matched CoinGecko AI insights total zero [F22] and matched CoinGecko news articles total zero [F23]. 

## Risks and Unknowns
The risk evaluation rules logged zero blocking reasons and one caution reason relating to the Jupiter quote gap [RISK]. Explicitly reported unknowns and coverage gaps comprise the following items: Token includes bonding-curve launchpad metadata (graduated=True); Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top 10 wallets, meaning untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets; No CoinGecko AI Insights found for coin_id twostrangers; No CoinGecko News articles found for coin_id twostrangers; and Token-2022 extensions detected on-chain include metadataPointer and tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001866** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.79M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$1.79M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$741.43K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$94.04K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **83.4/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **12,455** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **20.15%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$318.62K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$129.31K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-13.58%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **48.8% (3,065 buys / 3,219 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **12.4 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.33x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **20.15%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **20.15%** | Calculated |
| `[F18]` | ohlcv | 13-day high price | **$0.006098** | Calculated |
| `[F19]` | ohlcv | 13-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 13-day high | **-69.40%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **2.36x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.001895** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.57%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0222%** | Direct API |

## 2. Rule-Based Risk Card — 10/100 (LOW) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $318,617 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 20.15% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 296.7h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.33x | > 15.0x | +0 |
| low_gt_score | **PASS** | 83.4 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +1.57% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $129.31K | $418.37K | 2026-12-09 |
| TWO / SOL | meteora | $79.96K | $194.25K | 2026-12-11 |
| TWO / SOL | meteora | $107.38K | $46.19K | 2026-12-09 |
| TWO / SOL | meteora | $1.78K | $7.66K | 2026-12-15 |
| TWO / SOL | orca | $191.16 | $67.07K | 2026-12-09 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (20/20 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001866` (raw: `0.001865920514`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-21T20:51:27+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.79M` (raw: `1789287.31467211`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-21T20:51:27+00:00`)
- **[F03]** Verified market cap (USD) = `$1.79M` (raw: `1789287.32293744`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-21T20:51:27+00:00`)
- **[F04]** 24h DEX volume (USD) = `$741.43K` (raw: `741430.393414312`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-21T20:51:27+00:00`)
- **[F05]** Single-sided token reserve across pools = `$94.04K` (raw: `94041.80867681646`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-21T20:51:27+00:00`)
- **[F06]** GeckoTerminal (GT) score = `83.4/100` (raw: `83.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-21T20:51:27+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-21T20:51:27+00:00`)
- **[F08]** Total onchain holders = `12,455` (raw: `12455`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-21T20:51:27+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `20.15%` (raw: `20.1506`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-21T20:51:27+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$318.62K` (raw: `318617.33`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-21T20:51:27+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$129.31K` (raw: `129312.41`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-21T20:51:27+00:00`)
- **[F12]** Primary pool 24h price change = `-13.58%` (raw: `-13.58`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-21T20:51:27+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `48.8% (3,065 buys / 3,219 sells)` (raw: `48.8`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-21T20:51:27+00:00`)
- **[F14]** Primary pool age = `12.4 days` (raw: `296.7`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-21T20:51:27+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.33x` (raw: `2.33`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-21T20:51:27+00:00`)
- **[F16]** Top 10 holders combined share = `20.15%` (raw: `20.15`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-21T20:51:28+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `20.15%` (raw: `20.15`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-21T20:51:28+00:00`)
- **[F18]** 13-day high price = `$0.006098` (raw: `0.006098022035657781`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-21T20:51:28+00:00`)
- **[F19]** 13-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-21T20:51:28+00:00`)
- **[F20]** Drawdown from 13-day high = `-69.40%` (raw: `-69.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-21T20:51:28+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `2.36x` (raw: `2.36`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-21T20:51:28+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-21T20:51:27+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-21T20:51:27+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T20:51:28+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T20:51:28+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T20:51:28+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.001895` (raw: `0.001895`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-21T20:51:29+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.57%` (raw: `1.57`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-21T20:51:29+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0222%` (raw: `-0.0222`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-21T20:51:29+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
