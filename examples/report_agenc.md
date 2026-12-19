# Dana Research Memo: AgenC (AgenC) on Solana

> **As of:** `2026-12-19T03:58:19+00:00` | **Mint:** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` | **Arms Active:** `7/7` | **Risk:** `35/100 (MODERATE)` | **Execution Guard:** `CAUTION`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)

## Bottom line
**AgenC (AgenC)** on Solana currently trades at $0.003130 [F01] with $1.50M [F04] in 24h DEX volume across $493.81K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **35/100 (MODERATE) [RISK]** (Execution Guard: **CAUTION**) with 7/7 data arms active. Top 10 untagged wallets hold 58.70% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.003130** [F01]; Fully diluted valuation (FDV): **$3.13M** [F02]; Verified market cap (USD): **$3.13M** [F03]; 24h DEX volume (USD): **$1.50M** [F04]; Single-sided token reserve across pools: **$269.94K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$493.81K** [F10]; Primary pool liquidity (pumpswap): **$229.90K** [F11]; Primary pool 24h price change: **+0.87%** [F12]; Primary pool 24h buy transaction share: **73.2% (16,887 buys / 6,186 sells)** [F13]; Primary pool age: **232.2 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **3.03x** [F15].
- **Holders:** Top 10 holders combined share: **58.70%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **58.70%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.009321** [F18]; 30-day low price: **$0.000543** [F19]; Drawdown from 30-day high: **-66.42%** [F20]; Peak-to-median daily volume ratio (lumpiness): **236.40x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (metis): **$0.003185** [F27]; Jupiter quote vs CoinGecko spot price gap: **+1.76%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0190%** [F29].

## Context & Recent Signals
- **CoinGecko AI Insights:** None returned for this token.
- **News [N01] (Coin Muhendisi):** What Is AgenC?

## Risks and Unknowns
- Token includes bonding-curve launchpad metadata (graduated=False).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'agenc'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.003130** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$3.13M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$3.13M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.50M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$269.94K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **85.7/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **11,071** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **58.70%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$493.81K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$229.90K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+0.87%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **73.2% (16,887 buys / 6,186 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **232.2 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **3.03x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **58.70%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **58.70%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.009321** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000543** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-66.42%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **236.40x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **1** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.003185** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.76%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0190%** | Direct API |

## 2. Rule-Based Risk Card — 35/100 (MODERATE) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $493,806 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 58.70% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5571.9h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 3.03x | > 15.0x | +0 |
| low_gt_score | **PASS** | 85.7 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +1.76% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| AgenC / SOL | pumpswap | $229.90K | $843.56K | 2026-05-01 |
| BROK / AgenC | pumpswap | $88.14K | $235.55K | 2026-12-13 |
| AgenC / SOL | meteora | $71.73K | $85.35K | 2026-02-25 |
| SI-01 / AgenC | pumpswap | $79.61K | $38.95K | 2026-12-07 |
| WAVE / AgenC | pumpswap | $24.42K | $43.20K | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 8: claimed '24', does not match cited source(s): [F24]=SPL Token-2022, [F25]=Revoked (null), [F26]=Revoked (null).
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 8: claimed '24', does not match cited source(s): [F24]=SPL Token-2022, [F25]=Revoked (null), [F26]=Revoked (null).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.003130` (raw: `0.003130090709`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-19T03:58:19+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$3.13M` (raw: `3127216.78219064`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-19T03:58:19+00:00`)
- **[F03]** Verified market cap (USD) = `$3.13M` (raw: `3127217.2234353`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-19T03:58:19+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.50M` (raw: `1496944.04660696`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-19T03:58:19+00:00`)
- **[F05]** Single-sided token reserve across pools = `$269.94K` (raw: `269943.9678593656`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-19T03:58:19+00:00`)
- **[F06]** GeckoTerminal (GT) score = `85.7/100` (raw: `85.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-19T03:58:20+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-19T03:58:20+00:00`)
- **[F08]** Total onchain holders = `11,071` (raw: `11071`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-19T03:58:20+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `58.70%` (raw: `58.701`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-19T03:58:20+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$493.81K` (raw: `493805.78`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-19T03:58:20+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$229.90K` (raw: `229901.37`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-19T03:58:20+00:00`)
- **[F12]** Primary pool 24h price change = `+0.87%` (raw: `0.87`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-19T03:58:20+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `73.2% (16,887 buys / 6,186 sells)` (raw: `73.2`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-19T03:58:20+00:00`)
- **[F14]** Primary pool age = `232.2 days` (raw: `5571.9`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-19T03:58:20+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `3.03x` (raw: `3.03`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-19T03:58:19+00:00`)
- **[F16]** Top 10 holders combined share = `58.70%` (raw: `58.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-19T03:58:20+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `58.70%` (raw: `58.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-19T03:58:20+00:00`)
- **[F18]** 30-day high price = `$0.009321` (raw: `0.009320866095450126`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-19T03:58:20+00:00`)
- **[F19]** 30-day low price = `$0.000543` (raw: `0.0005426564550434379`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-19T03:58:20+00:00`)
- **[F20]** Drawdown from 30-day high = `-66.42%` (raw: `-66.42`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-19T03:58:20+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `236.40x` (raw: `236.4`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-19T03:58:20+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=agenc` (as of `2026-12-19T03:58:19+00:00`)
- **[F23]** Matched CoinGecko news articles = `1` (raw: `1`) — `GET /news?coin_id=agenc` (as of `2026-12-19T03:58:19+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:58:21+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:58:21+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:58:21+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.003185` (raw: `0.003185`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-19T03:58:21+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.76%` (raw: `1.76`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-19T03:58:21+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0190%` (raw: `-0.019`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-19T03:58:21+00:00`)
- **[N01]** News (Coin Muhendisi): What Is AgenC? — https://coinmuhendisi.com/blog/agenc-nedir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
