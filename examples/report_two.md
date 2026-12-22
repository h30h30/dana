# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-22T05:41:07+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (10/10 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
TwoStrangers (TWO) is an SPL Token-2022 asset [F24] carrying a low risk score of zero out of one hundred [RISK] and an execution guard status of allow [RISK]. The asset trades at a spot price of $0.001729 [F01] with a verified market capitalization of $1.66M [F03] and a fully diluted valuation of $1.66M [F02]. On-chain authorities are secure with both the mint authority [F25] and freeze authority [F26] revoked. 

## Market, Liquidity & Holder Analysis
The token's combined top-five pool liquidity stands at $296.54K [F10], comfortably clearing the warning threshold of two hundred fifty thousand dollars [RISK]. The primary pump-swap pool accounts for $125.54K [F11] in liquidity and is twelve point seven days [F14] old. Over the trailing twenty-four-hour period, the primary pool registered a price decline of thirty-three point sixteen percent [F12] alongside a buy transaction share of fifty-two point nine percent [F13], comprising two thousand three hundred ninety-four buys against two thousand one hundred thirty sells [F13]. Total twenty-four-hour DEX volume reached $583.47K [F4], yielding a volume-to-liquidity ratio of one point ninety-seven times [F15]. Across fourteen days of historical trading, TWO hit a high of $0.006098 [F18] and a low of $0.000015 [F19], resulting in a steep drawdown of seventy-one point sixty-four percent [F20] and a volume lumpiness ratio of two point nine one times [F21]. Single-sided token reserves across pools measure $97.84K [F5]. Holder distribution spans twelve thousand two hundred ninety-three total on-chain addresses [F08], with the top ten holders controlling twenty point five two percent [F09] of the supply, which matches the untagged concentration metric of twenty point five two percent [F17] and sits well below the thirty percent ceiling [RISK]. 

## Context & Recent Signals
GeckoTerminal awards the token a score of eighty-three point four out of one hundred [F06], which is above the fifty-point caution line [RISK] and supported by verified metadata [F07]. Executable routing via Jupiter for a one thousand dollar USDC buy [F27] returns a price of $0.001737 [F27] with a minimal price impact of negative zero point zero one three one percent [F29] and a negligible price gap of plus zero point four seven percent [F28] compared to the spot reference. External intelligence reveals zero matched CoinGecko AI insights [F22] and zero matched CoinGecko news articles [F23].

## Risks and Unknowns
No coverage gaps were logged beyond the explicitly stated unknowns. The recorded unknowns include: token includes bonding-curve launchpad metadata where graduated equals true; top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top ten wallets, meaning untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets; no CoinGecko AI insights found for coin ID twostrangers; no CoinGecko news articles found for coin ID twostrangers; and Token-2022 extensions detected on-chain include metadataPointer and tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001729** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.66M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$1.66M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$583.47K** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$97.84K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **83.4/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **12,293** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **20.52%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$296.54K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$125.54K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-33.16%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **52.9% (2,394 buys / 2,130 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **12.7 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **1.97x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **20.52%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **20.52%** | Calculated |
| `[F18]` | ohlcv | 14-day high price | **$0.006098** | Calculated |
| `[F19]` | ohlcv | 14-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 14-day high | **-71.64%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **2.91x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.001737** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.47%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0131%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $296,538 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 20.52% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 305.5h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 1.97x | > 15.0x | +0 |
| low_gt_score | **PASS** | 83.4 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.47% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $125.54K | $293.31K | 2026-12-09 |
| TWO / SOL | meteora | $69.63K | $177.71K | 2026-12-11 |
| TWO / SOL | meteora | $100.05K | $46.33K | 2026-12-09 |
| TWO / SOL | meteora | $1.23K | $4.46K | 2026-12-15 |
| TWO / SOL | orca | $98.86 | $55.29K | 2026-12-09 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> INCOMPLETE_OUTPUT: Draft is too short (93 chars; minimum 300 required).
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## market, liquidity & holder analysis, ## context & recent signals, ## risks and unknowns.
-   -> INSUFFICIENT_GROUNDING: Draft verified only 1 numeric fact(s); at least 5 required.
- Repair warning: gemini:gemini-3.6-flash -> Server error '503 Service Unavailable' for url 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/503
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (10/10 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001729` (raw: `0.001729290215`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T05:41:07+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.66M` (raw: `1658268.29207463`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T05:41:07+00:00`)
- **[F03]** Verified market cap (USD) = `$1.66M` (raw: `1658268.29844303`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T05:41:07+00:00`)
- **[F04]** 24h DEX volume (USD) = `$583.47K` (raw: `583470.386041078`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T05:41:07+00:00`)
- **[F05]** Single-sided token reserve across pools = `$97.84K` (raw: `97835.86931904503`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-22T05:41:07+00:00`)
- **[F06]** GeckoTerminal (GT) score = `83.4/100` (raw: `83.4`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-22T05:41:08+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-22T05:41:08+00:00`)
- **[F08]** Total onchain holders = `12,293` (raw: `12293`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-22T05:41:08+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `20.52%` (raw: `20.5247`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-22T05:41:08+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$296.54K` (raw: `296537.88`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-22T05:41:08+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$125.54K` (raw: `125535.29`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-22T05:41:08+00:00`)
- **[F12]** Primary pool 24h price change = `-33.16%` (raw: `-33.16`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-22T05:41:08+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `52.9% (2,394 buys / 2,130 sells)` (raw: `52.9`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-22T05:41:08+00:00`)
- **[F14]** Primary pool age = `12.7 days` (raw: `305.5`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-22T05:41:08+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `1.97x` (raw: `1.97`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-22T05:41:07+00:00`)
- **[F16]** Top 10 holders combined share = `20.52%` (raw: `20.52`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-22T05:41:08+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `20.52%` (raw: `20.52`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-22T05:41:08+00:00`)
- **[F18]** 14-day high price = `$0.006098` (raw: `0.006098022035657781`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-22T05:41:08+00:00`)
- **[F19]** 14-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-22T05:41:08+00:00`)
- **[F20]** Drawdown from 14-day high = `-71.64%` (raw: `-71.64`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-22T05:41:08+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `2.91x` (raw: `2.91`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-22T05:41:08+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-22T05:41:07+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-22T05:41:07+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:41:08+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:41:08+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T05:41:08+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.001737` (raw: `0.001737`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-22T05:41:08+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.47%` (raw: `0.47`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-22T05:41:08+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0131%` (raw: `-0.0131`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-22T05:41:08+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
