# Dana Research Memo: AgenC (AgenC) on Solana

> **As of:** `2026-12-20T03:45:40+00:00` | **Mint:** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (11/11 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)

## Bottom line
AgenC trades at a spot price of $0.003176 [F01] with a verified market cap and fully diluted valuation of $3.17M [F02] [F03]. The asset exhibits a risk score of twenty-five out of one hundred [RISK] and carries an execution guard status of ALLOW [RISK]. While foundational safety checks pass—including revoked mint and freeze authorities [F25] [F26] and healthy liquidity depth [RISK]—the asset triggers a warning due to high holder concentration in the top ten wallets [RISK].

## Market, Liquidity & Holder Analysis
Market activity is supported by twenty-four hour DEX volume of $1.79M [F04] and single-sided token reserves across pools totaling $267.28K [F05]. Combined liquidity across the top five pools reaches $522.51K [F10], with the primary pumpswap pool accounting for $229.68K [F11] over an age of two hundred thirty-three point two days [F14]. The primary pool shows a twenty-four hour price change of plus two point zero percent [F12] and a buy transaction share of seventy-five point three percent, spanning eighteen thousand six70 buys versus six thousand one hundred thirty-two sells [F13]. The volume-to-liquidity ratio sits at 3.43x [F15]. 

The token has experienced a thirty-day high of $0.009321 [F18] and a thirty-day low of $0.000543 [F19], translating to a drawdown of sixty-five point nine two percent [F20] from its peak. Peak-to-median daily volume lumpiness is measured at 216.55x [F21]. On-chain holder distribution shows eleven thousand one hundred nine total holders [F08], but the top ten wallets control fifty-eight point nine one percent of the supply [F09] [F16] [F17]. Jupiter execution pricing for a one thousand dollar USDC buy sits at $0.003215 [F27], showing a minor price gap of plus one point two three percent [F28] against the spot price with minimal price impact of minus zero point zero one three seven percent [F29].

## Context & Recent Signals
GeckoTerminal awards the token a score of eighty-five point seven out of one hundred [F06] with verified metadata [F07]. On-chain integration utilizes the SPL Token-2022 standard [F24]. Contextual tracking reveals zero matched CoinGecko AI insights [F22] and one matched news article [F23], specifically a blog piece titled "What Is AgenC?" published by Coin Muhendisi [N01].

## Risks and Unknowns
The risk evaluation engine logged a single warning rule for holder concentration, noting that the top ten untagged holders own more than fifty percent of the supply [RISK]. All other rules passed, including liquidity depth [RISK], pool maturity [RISK], volume-to-liquidity spikes [RISK], gecko terminal score [RISK], revoked mint and freeze authorities [RISK], and Jupiter price alignment [RISK]. 

The following coverage gaps and unknown items were explicitly logged:
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'agenc'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'agenc'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.003176** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$3.17M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$3.17M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.79M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$267.28K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.7/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **11,109** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **58.91%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$522.51K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$229.68K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+2.00%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **75.3% (18,670 buys / 6,132 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **233.2 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **3.43x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **58.91%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **58.91%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.009321** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000543** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-65.92%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **216.55x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **1** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.003215** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.23%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0137%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $522,512 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 58.91% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5595.7h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 3.43x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.7 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.23% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| AgenC / SOL | pumpswap | $229.68K | $1.07M | 2026-05-01 |
| BROK / AgenC | pumpswap | $102.84K | $308.81K | 2026-12-13 |
| AgenC / SOL | meteora | $87.52K | $105.75K | 2026-02-25 |
| SI-01 / AgenC | pumpswap | $73.23K | $67.66K | 2026-12-07 |
| WAVE / AgenC | pumpswap | $29.24K | $45.52K | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (11/11 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.003176` (raw: `0.003176244376`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-20T03:45:40+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$3.17M` (raw: `3173325.65348001`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-20T03:45:40+00:00`)
- **[F03]** Verified market cap (USD) = `$3.17M` (raw: `3173325.71003411`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-20T03:45:40+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.79M` (raw: `1794469.85493525`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-20T03:45:40+00:00`)
- **[F05]** Single-sided token reserve across pools = `$267.28K` (raw: `267280.0789856309`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-20T03:45:40+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.7/100` (raw: `85.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-20T03:45:41+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-20T03:45:41+00:00`)
- **[F08]** Total onchain holders = `11,109` (raw: `11109`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-20T03:45:41+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `58.91%` (raw: `58.9112`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-20T03:45:41+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$522.51K` (raw: `522512.26`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-20T03:45:41+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$229.68K` (raw: `229682.39`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-20T03:45:41+00:00`)
- **[F12]** Primary pool 24h price change = `+2.00%` (raw: `2.0`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-20T03:45:41+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `75.3% (18,670 buys / 6,132 sells)` (raw: `75.3`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-20T03:45:41+00:00`)
- **[F14]** Primary pool age = `233.2 days` (raw: `5595.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-20T03:45:41+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `3.43x` (raw: `3.43`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-20T03:45:40+00:00`)
- **[F16]** Top 10 holders combined share = `58.91%` (raw: `58.91`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-20T03:45:42+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `58.91%` (raw: `58.91`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-20T03:45:42+00:00`)
- **[F18]** 30-day high price = `$0.009321` (raw: `0.009320866095450126`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-20T03:45:42+00:00`)
- **[F19]** 30-day low price = `$0.000543` (raw: `0.0005426564550434379`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-20T03:45:42+00:00`)
- **[F20]** Drawdown from 30-day high = `-65.92%` (raw: `-65.92`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-20T03:45:42+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `216.55x` (raw: `216.55`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-20T03:45:42+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=agenc` (as of `2026-12-20T03:45:40+00:00`)
- **[F23]** Matched CoinGecko news articles = `1` (raw: `1`) — `GET /news?coin_id=agenc` (as of `2026-12-20T03:45:40+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:45:43+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:45:43+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T03:45:43+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.003215` (raw: `0.003215`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-20T03:45:43+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.23%` (raw: `1.23`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-20T03:45:43+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0137%` (raw: `-0.0137`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-20T03:45:43+00:00`)
- **[N01]** News (Coin Muhendisi): What Is AgenC? — https://coinmuhendisi.com/blog/agenc-nedir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
