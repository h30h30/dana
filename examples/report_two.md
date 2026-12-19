# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-19T16:34:54+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `10/100 (LOW)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (20/20 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
TwoStrangers (TWO) is trading at a spot price of $0.002084 [F01] with a verified market cap of $2.00M [F03] and a fully diluted valuation of $2.00M [F02]. The asset receives an overall risk score of ten out of one hundred [RISK], placing it in a low-risk tier [RISK] with a caution execution guard [RISK] driven by a Jupiter quote gap. On-chain architecture utilizes the SPL Token-2022 standard [F24] with both mint authority [F25] and freeze authority [F26] revoked.

## Market, Liquidity & Holder Analysis
The token records a twenty-four-hour DEX volume of $769.79K [F04] against a top-five pool combined liquidity of $342.06K [F10], yielding a volume-to-liquidity ratio of 2.25x [F15]. Single-sided token reserves across pools sit at $111.68K [F05]. The primary pool on pumpswap holds $139.85K [F11] in liquidity, spans an age of ten point two days [F14], and experienced a twenty-four-hour price change of -27.59% [F12] with a buy transaction share of 56.4% from two thousand nine hundred sixty-three buys and two thousand two hundred ninety sells [F13]. Over an eleven-day period, the token reached a high of $0.006098 [F18] and a low of $0.000015 [F19], resulting in a drawdown of -65.82% [F20] and a peak-to-median daily volume lumpiness ratio of 2.02x [F21]. On-chain holders total twelve thousand five hundred nineteen [F08], with the top ten holders controlling 18.94% [F09], [F16], entirely consisting of untagged wallets [F17].

## Context & Recent Signals
GeckoTerminal assigns the asset a score of 83.4 out of one hundred [F06] with verified metadata [F07]. External context shows zero matched CoinGecko AI insights [F22] and zero matched CoinGecko news articles [F23]. An executable one thousand USDC buy order via Jupiter yields an execution price of $0.002132 [F27] with a reported price impact of -0.0219% [F29], creating a price gap of +2.29% [F28] compared to the spot price.

## Risks and Unknowns
The risk evaluation engine logged a caution trigger because the Jupiter price gap of +2.29% [RISK] exceeds the one point five percent threshold. Explicitly reported unknowns and coverage gaps include: Token includes bonding-curve launchpad metadata (graduated=True); Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets, meaning untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets; No CoinGecko AI Insights found for coin_id 'twostrangers'; No CoinGecko News articles found for coin_id 'twostrangers'; and Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.002084** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.00M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.00M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$769.79K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$111.68K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **83.4/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **12,519** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **18.94%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$342.06K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$139.85K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-27.59%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **56.4% (2,963 buys / 2,290 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **10.2 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.25x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **18.94%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **18.94%** | Calculated |
| `[F18]` | ohlcv | 11-day high price | **$0.006098** | Calculated |
| `[F19]` | ohlcv | 11-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 11-day high | **-65.82%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **2.02x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (okx) | **$0.002132** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+2.29%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0219%** | Direct API |

## 2. Rule-Based Risk Card — 10/100 (LOW) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $342,057 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 18.94% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 244.4h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.25x | > 15.0x | +0 |
| low_gt_score | **PASS** | 83.4 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +2.29% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $139.85K | $385.05K | 2026-12-09 |
| TWO / SOL | meteora | $69.82K | $188.30K | 2026-12-11 |
| TWO / SOL | meteora | $122.78K | $88.52K | 2026-12-09 |
| TWO / USDC | meteora-dlmm-pro | $7.54K | $19.98K | 2026-12-14 |
| TWO / SOL | meteora | $2.08K | $13.57K | 2026-12-15 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 5: claimed '$0.0006098', does not match cited source(s): [F18]=$0.006098.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (20/20 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002084` (raw: `0.002084479396`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T16:34:54+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.00M` (raw: `1998870.72832347`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T16:34:54+00:00`)
- **[F03]** Verified market cap (USD) = `$2.00M` (raw: `1998870.73626129`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T16:34:54+00:00`)
- **[F04]** 24h DEX volume (USD) = `$769.79K` (raw: `769792.596159928`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T16:34:54+00:00`)
- **[F05]** Single-sided token reserve across pools = `$111.68K` (raw: `111681.91428494352`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T16:34:54+00:00`)
- **[F06]** GeckoTerminal (GT) score = `83.4/100` (raw: `83.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-19T16:34:55+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-19T16:34:55+00:00`)
- **[F08]** Total onchain holders = `12,519` (raw: `12519`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-19T16:34:55+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `18.94%` (raw: `18.9364`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-19T16:34:55+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$342.06K` (raw: `342057.45`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-19T16:34:55+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$139.85K` (raw: `139845.87`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-19T16:34:55+00:00`)
- **[F12]** Primary pool 24h price change = `-27.59%` (raw: `-27.59`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-19T16:34:55+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `56.4% (2,963 buys / 2,290 sells)` (raw: `56.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-19T16:34:55+00:00`)
- **[F14]** Primary pool age = `10.2 days` (raw: `244.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-19T16:34:55+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.25x` (raw: `2.25`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-19T16:34:54+00:00`)
- **[F16]** Top 10 holders combined share = `18.94%` (raw: `18.94`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-19T16:34:55+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `18.94%` (raw: `18.94`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-19T16:34:55+00:00`)
- **[F18]** 11-day high price = `$0.006098` (raw: `0.006098022035657781`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-19T16:34:55+00:00`)
- **[F19]** 11-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-19T16:34:55+00:00`)
- **[F20]** Drawdown from 11-day high = `-65.82%` (raw: `-65.82`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-19T16:34:55+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `2.02x` (raw: `2.02`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-19T16:34:55+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-19T16:34:54+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-19T16:34:54+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:34:56+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:34:56+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T16:34:56+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (okx) = `$0.002132` (raw: `0.002132`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-19T16:34:56+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+2.29%` (raw: `2.29`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-19T16:34:56+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0219%` (raw: `-0.0219`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-19T16:34:56+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
