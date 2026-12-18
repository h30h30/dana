# Dana Research Memo: AgenC (AgenC) on Solana

> **As of:** `2026-12-18T04:00:29+00:00` | **Mint:** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)

## Bottom line
**AgenC (AgenC)** on Solana currently trades at $0.003120 [F01] with $3.31M [F04] in 24h DEX volume across $517.82K [F10] of top-pool liquidity. Dana's deterministic risk engine scores this token **25/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 7/7 data arms active. Top 10 untagged wallets hold 58.55% [F17] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** Spot price (USD): **$0.003120** [F01]; Fully diluted valuation (FDV): **$3.12M** [F02]; Verified market cap (USD): **$3.12M** [F03]; 24h DEX volume (USD): **$3.31M** [F04]; Single-sided token reserve across pools: **$265.38K** [F05].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$517.82K** [F10]; Primary pool liquidity (pumpswap): **$219.22K** [F11]; Primary pool 24h price change: **-20.23%** [F12]; Primary pool 24h buy transaction share: **68.7% (24,399 buys / 11,115 sells)** [F13]; Primary pool age: **231.2 days** [F14]; 24h Volume / Top-5 Liquidity ratio: **6.39x** [F15].
- **Holders:** Top 10 holders combined share: **58.55%** [F16]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **58.55%** [F17].
- **30-Day Price & Volume Behavior:** 30-day high price: **$0.009321** [F18]; 30-day low price: **$0.000543** [F19]; Drawdown from 30-day high: **-66.52%** [F20]; Peak-to-median daily volume ratio (lumpiness): **241.09x** [F21].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token-2022** [F24]; On-chain mintAuthority status: **Revoked (null)** [F25]; On-chain freezeAuthority status: **Revoked (null)** [F26]; Jupiter executable price for $1,000 USDC buy (okx): **$0.003156** [F27]; Jupiter quote vs CoinGecko spot price gap: **+1.15%** [F28]; Jupiter reported price impact ($1,000 buy): **-0.0173%** [F29].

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
| `[F01]` | market | Spot price (USD) | **$0.003120** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$3.12M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$3.12M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.31M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$265.38K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **81.3/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **10,900** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **58.55%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$517.82K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$219.22K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **-20.23%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **68.7% (24,399 buys / 11,115 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **231.2 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **6.39x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **58.55%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **58.55%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.009321** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000543** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-66.52%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **241.09x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **1** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (okx) | **$0.003156** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.15%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0173%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $517,819 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 58.55% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5547.9h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 6.39x | > 15.0x | +0 |
| low_gt_score | **PASS** | 81.3 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.15% (impact -0.02%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| AgenC / SOL | pumpswap | $219.22K | $1.71M | 2026-05-01 |
| BROK / AgenC | pumpswap | $100.68K | $686.01K | 2026-12-13 |
| AgenC / SOL | meteora | $68.66K | $251.55K | 2026-02-25 |
| AgenC / SOL | meteora | $61.03K | $81.07K | 2026-02-24 |
| SI-01 / AgenC | pumpswap | $68.22K | $71.43K | 2026-12-07 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> VALUE_MISMATCH: Line 10: claimed '24', does not match cited source(s): [F06]=81.3/100, [F07]=Yes, [F22]=0.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 10: claimed '24', does not match cited source(s): [F06]=81.3/100, [F07]=Yes, [F22]=0.

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.003120` (raw: `0.003120377673`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T04:00:29+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$3.12M` (raw: `3117520.97310549`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T04:00:29+00:00`)
- **[F03]** Verified market cap (USD) = `$3.12M` (raw: `3117521.21885739`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T04:00:29+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.31M` (raw: `3308307.48176916`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T04:00:29+00:00`)
- **[F05]** Single-sided token reserve across pools = `$265.38K` (raw: `265380.50822559505`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump` (as of `2026-12-18T04:00:29+00:00`)
- **[F06]** GeckoTerminal (GT) score = `81.3/100` (raw: `81.3`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-18T04:00:29+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-18T04:00:29+00:00`)
- **[F08]** Total onchain holders = `10,900` (raw: `10900`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-18T04:00:29+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `58.55%` (raw: `58.5531`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/info` (as of `2026-12-18T04:00:29+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$517.82K` (raw: `517819.47`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-18T04:00:29+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$219.22K` (raw: `219224.62`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-18T04:00:29+00:00`)
- **[F12]** Primary pool 24h price change = `-20.23%` (raw: `-20.23`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` (as of `2026-12-18T04:00:29+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `68.7% (24,399 buys / 11,115 sells)` (raw: `68.7`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-18T04:00:29+00:00`)
- **[F14]** Primary pool age = `231.2 days` (raw: `5547.9`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-18T04:00:29+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `6.39x` (raw: `6.39`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-18T04:00:29+00:00`)
- **[F16]** Top 10 holders combined share = `58.55%` (raw: `58.55`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-18T04:00:29+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `58.55%` (raw: `58.55`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-18T04:00:29+00:00`)
- **[F18]** 30-day high price = `$0.009321` (raw: `0.009320866095450126`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-18T04:00:29+00:00`)
- **[F19]** 30-day low price = `$0.000543` (raw: `0.0005426564550434379`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-18T04:00:29+00:00`)
- **[F20]** Drawdown from 30-day high = `-66.52%` (raw: `-66.52`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-18T04:00:29+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `241.09x` (raw: `241.09`) — `GET /onchain/networks/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-18T04:00:29+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=agenc` (as of `2026-12-18T04:00:29+00:00`)
- **[F23]** Matched CoinGecko news articles = `1` (raw: `1`) — `GET /news?coin_id=agenc` (as of `2026-12-18T04:00:29+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:00:30+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:00:30+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-18T04:00:30+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (okx) = `$0.003156` (raw: `0.003156`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-18T04:00:30+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.15%` (raw: `1.15`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-18T04:00:30+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0173%` (raw: `-0.0173`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-18T04:00:30+00:00`)
- **[N01]** News (Coin Muhendisi): What Is AgenC? — https://coinmuhendisi.com/blog/agenc-nedir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
