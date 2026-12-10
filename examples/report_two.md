# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-10T13:08:00+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (28/28 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
TwoStrangers (TWO) [meta] is trading at a spot price of $0.002010 [F01] with a fully diluted valuation and verified market cap of $1.93M [F02, F03]. The asset carries a low risk score of 25 out of 100 [RISK] and an execution guard rating of ALLOW [RISK]. Two risk rules were triggered due to the primary pool being twenty-five hours old [RISK, F14] and a twenty-four-hour volume to top-five liquidity ratio of 17.66x [RISK, F15], while authorities remain revoked [RISK].

## Market, Liquidity & Holder Analysis
The token operates on the SPL Token-2022 standard with metadataPointer and tokenMetadata extensions detected on-chain [F24, unknowns]. Both mintAuthority and freezeAuthority are revoked [F25, F26, RISK]. Across the top five pools, combined liquidity sits at $326.60K [F10], with the primary pumpswap pool holding $113.18K [F11] and single-sided token reserves across pools totaling $75.73K [F05]. Twenty-four-hour DEX volume reached $5.77M [F04], yielding a volume-to-liquidity ratio of 17.66x [F15]. The primary pool registered a price surge of 1,754.39% [F12] with a buy transaction share of 54.6% spanning 46,815 buys and 38,988 sells [F13]. The GeckoTerminal score is 82.9 out of 100 [F06] with verified metadata [F07]. Total on-chain holders equal 2,815 [F08], and the top 10 holders command a combined share of 23.45% [F09, F16, F17].

## Context & Recent Signals
Over the past two days, TWO hit a high price of $0.002921 and a low of $0.000015 [F18, F19], resulting in a drawdown from its two-day high of 29.38% [F20]. The peak-to-median daily volume lumpiness ratio is 1.11x [F21]. Executable Jupiter quotes for a one-thousand-dollar USDC buy show a price of $0.002038 [F27] with a price gap of +1.43% against the spot price and a price impact of -0.0252% [F28, F29]. Zero CoinGecko AI insights and zero news articles were matched for the token [F22, F23].

## Risks and Unknowns
Triggered risk rules include a primary liquidity pool age of 25.0 hours, which is below the seventy-two-hour threshold, and an abnormal volume-to-liquidity ratio of 17.66x exceeding the 15.0x threshold [RISK]. Logged unknowns and coverage gaps include: token includes bonding-curve launchpad metadata indicating it graduated; filtered one anomalous DEX pool with anomalous reserve/volume ratios; the top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top 10 wallets, meaning the untagged share equals the total top-10 share and may include unlabeled protocol or exchange custody wallets; no CoinGecko AI insights were found; no CoinGecko news articles were found; and Token-2022 extensions including metadataPointer and tokenMetadata were detected on-chain [unknowns].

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
| `[F01]` | market | Spot price (USD) | **$0.002010** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.93M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$1.93M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$5.77M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$75.73K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **82.9/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **2,815** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **23.45%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$326.60K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$113.18K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+1754.39%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **54.6% (46,815 buys / 38,988 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **25.0 hours** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **17.66x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **23.45%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **23.45%** | Calculated |
| `[F18]` | ohlcv | 2-day high price | **$0.002921** | Calculated |
| `[F19]` | ohlcv | 2-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 2-day high | **-29.38%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1.11x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.002038** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.43%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0252%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $326,603 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 23.45% | <= 30.0% | +0 |
| young_top_pool | **TRIGGERED** | 25.0h | < 72.0h | +15 |
| abnormal_vol_liq_ratio | **TRIGGERED** | 17.66x | > 15.0x | +10 |
| low_gt_score | **PASS** | 82.9 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.43% (impact -0.03%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $113.18K | $4.41M | 2026-12-09 |
| TWO / SOL | meteora | $160.93K | $900.94K | 2026-12-09 |
| TWO / SOL | meteora-dlmm-pro | $11.00K | $262.92K | 2026-12-09 |
| TWO / USDC | meteora-dlmm-pro | $11.99K | $14.48K | 2026-12-09 |
| twocats / TWO | pump-fun | $29.50K | $364.45 | 2026-12-09 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (28/28 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002010` (raw: `0.002009598363`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-10T13:08:00+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.93M` (raw: `1927119.38174852`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-10T13:08:00+00:00`)
- **[F03]** Verified market cap (USD) = `$1.93M` (raw: `1927119.38174852`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-10T13:08:00+00:00`)
- **[F04]** 24h DEX volume (USD) = `$5.77M` (raw: `5769190.95426886`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-10T13:08:00+00:00`)
- **[F05]** Single-sided token reserve across pools = `$75.73K` (raw: `75732.84976059296`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-10T13:08:00+00:00`)
- **[F06]** GeckoTerminal (GT) score = `82.9/100` (raw: `82.9`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-10T13:08:00+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-10T13:08:00+00:00`)
- **[F08]** Total onchain holders = `2,815` (raw: `2815`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-10T13:08:00+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `23.45%` (raw: `23.4479`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-10T13:08:00+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$326.60K` (raw: `326602.82`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-10T13:08:00+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$113.18K` (raw: `113176.17`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-10T13:08:00+00:00`)
- **[F12]** Primary pool 24h price change = `+1754.39%` (raw: `1754.39`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-10T13:08:00+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `54.6% (46,815 buys / 38,988 sells)` (raw: `54.6`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-10T13:08:00+00:00`)
- **[F14]** Primary pool age = `25.0 hours` (raw: `25.0`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-10T13:08:00+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `17.66x` (raw: `17.66`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-10T13:08:00+00:00`)
- **[F16]** Top 10 holders combined share = `23.45%` (raw: `23.45`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-10T13:08:00+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `23.45%` (raw: `23.45`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-10T13:08:00+00:00`)
- **[F18]** 2-day high price = `$0.002921` (raw: `0.002921464844302188`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-10T13:08:01+00:00`)
- **[F19]** 2-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-10T13:08:01+00:00`)
- **[F20]** Drawdown from 2-day high = `-29.38%` (raw: `-29.38`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-10T13:08:01+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `1.11x` (raw: `1.11`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-10T13:08:01+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-10T13:08:00+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-10T13:08:00+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:08:01+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:08:01+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-10T13:08:01+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.002038` (raw: `0.002038`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-10T13:08:01+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.43%` (raw: `1.43`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-10T13:08:01+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0252%` (raw: `-0.0252`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-10T13:08:01+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
