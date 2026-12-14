# Dana Research Memo: Heartbeat (BEAT) on Solana

> **As of:** `2026-12-14T03:20:16+00:00` | **Mint:** `3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump` | **Arms Active:** `6/7` | **Risk:** `55/100 (HIGH)` | **Execution Guard:** `BLOCK`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (22/22 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: BLOCKED** — Elevated deterministic risk score. Swap action suppressed.

## Bottom line
Heartbeat (BEAT) carries a risk score of fifty-five [RISK] out of one hundred, categorizing it as HIGH [RISK] with an execution guard of BLOCK [RISK]. The asset trades at a spot price of $0.000482 [F01] with a fully diluted valuation (FDV) of $447.74K [F02]. Core risk drivers include a primary pool age of 46.1 hours [F13], combined top-five pool liquidity of $106.29K [F09] which falls below the $250,000 threshold [RISK], and an abnormal twenty-four hour volume-to-liquidity ratio of 49.72x [F14]. Additionally, a Jupiter quote gap of +2.46% [F25] exceeds the 1.5% caution threshold [RISK].

## Market, Liquidity & Holder Analysis
The token exhibits a twenty-four hour DEX volume of $5.28M [F03], backed by a single-sided token reserve across pools of $56.44K [F04]. The primary pumpswap pool holds $67.53K [F10] in liquidity and has suffered a twenty-four hour price change of -68.48% [F11] across sixty-seven thousand six hundred and eighteen buys and sixty-seven thousand and seventy sells [F12], representing a 50.2% [F12] buy transaction share. The three-day trading range spans a high of $0.002038 [F17] and a low of $0.000018 [F18], creating a drawdown from the three-day high of -76.54% [F19] and a peak-to-median daily volume ratio lumpy profile of 2.80x [F20]. On-chain distribution shows six thousand six hundred and twenty-four total holders [F07], with the top ten holders controlling a combined share of 28.18% [F15], which satisfies the concentration safety threshold of thirty percent or less [RISK].

## Context & Recent Signals
The GeckoTerminal score is registered at 79.2/100 [F05], passing the minimum safety threshold [RISK]. However, metadata is unverified on GeckoTerminal [F06], and the token lacks a linked CoinGecko coin ID, causing the context and news research arms to be skipped. On-chain program architecture utilizes the SPL Token-2022 standard [F21] with both mint authority [F22] and freeze authority [F23] successfully revoked. The executable Jupiter price for a one thousand dollar USDC buy sits at $0.000494 [F24] with a reported price impact of -0.0267% [F26].

## Risks and Unknowns
The evaluation flagged four specific cautionary triggers: combined top-five pool liquidity under two hundred and fifty thousand dollars [RISK], a primary liquidity pool younger than seventy-two hours [RISK], a volume-to-liquidity ratio exceeding fifteen times [RISK], and a Jupiter price gap exceeding 1.5% [RISK]. 

The following unknown variables and coverage gaps were logged:
- CoinGecko verified market cap is null/unverified; FDV is shown separately and not substituted.
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.
- Token has no linked coingecko_coin_id; Coin Insights and News arms were skipped.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- CoinGecko verified market cap is null/unverified; FDV is shown separately and not substituted.
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- Token has no linked coingecko_coin_id; Coin Insights and News arms were skipped.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.000482** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$447.74K** | Direct API |
| `[F03]` | market | 24h DEX volume (USD) | **$5.28M** | Direct API |
| `[F04]` | market | Single-sided token reserve across pools | **$56.44K** | Direct API |
| `[F05]` | metadata | GeckoTerminal (GT) score | **79.2/100** | Direct API |
| `[F06]` | metadata | GT verified metadata | **No** | Direct API |
| `[F07]` | metadata | Total onchain holders | **6,624** | Direct API |
| `[F08]` | metadata | Top 10 holders share (all wallet types) | **28.18%** | Direct API |
| `[F09]` | liquidity | Top 5 pools combined liquidity | **$106.29K** | Calculated |
| `[F10]` | liquidity | Primary pool liquidity (pumpswap) | **$67.53K** | Direct API |
| `[F11]` | liquidity | Primary pool 24h price change | **-68.48%** | Direct API |
| `[F12]` | liquidity | Primary pool 24h buy transaction share | **50.2% (67,618 buys / 67,070 sells)** | Calculated |
| `[F13]` | liquidity | Primary pool age | **46.1 hours** | Calculated |
| `[F14]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **49.72x** | Calculated |
| `[F15]` | holders | Top 10 holders combined share | **28.18%** | Calculated |
| `[F16]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **28.18%** | Calculated |
| `[F17]` | ohlcv | 3-day high price | **$0.002038** | Calculated |
| `[F18]` | ohlcv | 3-day low price | **$0.000018** | Calculated |
| `[F19]` | ohlcv | Drawdown from 3-day high | **-76.54%** | Calculated |
| `[F20]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **2.80x** | Calculated |
| `[F21]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F22]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F23]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F24]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.000494** | Calculated |
| `[F25]` | solana | Jupiter quote vs CoinGecko spot price gap | **+2.46%** | Calculated |
| `[F26]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0267%** | Direct API |

## 2. Rule-Based Risk Card — 55/100 (HIGH) | Guard: BLOCK

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $106,286 | < $250,000 | +15 |
| holder_concentration | **PASS** | 28.18% | <= 30.0% | +0 |
| young_top_pool | **TRIGGERED** | 46.1h | < 72.0h | +15 |
| abnormal_vol_liq_ratio | **TRIGGERED** | 49.72x | > 15.0x | +10 |
| low_gt_score | **PASS** | 79.2 | < 50.0 | +0 |
| unverified_market_cap | **TRIGGERED** | null | verified required | +5 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +2.46% (impact -0.03%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| BEAT / SOL | pumpswap | $67.53K | $3.46M | 2026-12-12 |
| BEAT / SOL | meteora | $18.87K | $702.48K | 2026-12-12 |
| BEAT / SOL | meteora | $15.63K | $340.46K | 2026-12-12 |
| BEAT / SOL | meteora | $1.02K | $519.78K | 2026-12-12 |
| BEAT / SOL | meteora-dlmm-pro | $3.23K | $102.13K | 2026-12-12 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (22/22 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.000482` (raw: `0.0004819020454`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump` (as of `2026-12-14T03:20:16+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$447.74K` (raw: `447739.115605966`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump` (as of `2026-12-14T03:20:16+00:00`)
- **[F03]** 24h DEX volume (USD) = `$5.28M` (raw: `5284665.23457679`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump` (as of `2026-12-14T03:20:16+00:00`)
- **[F04]** Single-sided token reserve across pools = `$56.44K` (raw: `56441.75707046922`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump` (as of `2026-12-14T03:20:16+00:00`)
- **[F05]** GeckoTerminal (GT) score = `79.2/100` (raw: `79.2`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/info` (as of `2026-12-14T03:20:17+00:00`)
- **[F06]** GT verified metadata = `No` (raw: `False`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/info` (as of `2026-12-14T03:20:17+00:00`)
- **[F07]** Total onchain holders = `6,624` (raw: `6624`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/info` (as of `2026-12-14T03:20:17+00:00`)
- **[F08]** Top 10 holders share (all wallet types) = `28.18%` (raw: `28.1756`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/info` (as of `2026-12-14T03:20:17+00:00`)
- **[F09]** Top 5 pools combined liquidity = `$106.29K` (raw: `106286.11`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-14T03:20:34+00:00`)
- **[F10]** Primary pool liquidity (pumpswap) = `$67.53K` (raw: `67527.38`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/pools` (as of `2026-12-14T03:20:34+00:00`)
- **[F11]** Primary pool 24h price change = `-68.48%` (raw: `-68.48`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/pools` (as of `2026-12-14T03:20:34+00:00`)
- **[F12]** Primary pool 24h buy transaction share = `50.2% (67,618 buys / 67,070 sells)` (raw: `50.2`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-14T03:20:34+00:00`)
- **[F13]** Primary pool age = `46.1 hours` (raw: `46.1`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-14T03:20:34+00:00`)
- **[F14]** 24h Volume / Top-5 Liquidity ratio = `49.72x` (raw: `49.72`) — `Calculated from F09 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-14T03:20:16+00:00`)
- **[F15]** Top 10 holders combined share = `28.18%` (raw: `28.18`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-14T03:20:34+00:00`)
- **[F16]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `28.18%` (raw: `28.18`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-14T03:20:34+00:00`)
- **[F17]** 3-day high price = `$0.002038` (raw: `0.002038055456204025`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-14T03:20:34+00:00`)
- **[F18]** 3-day low price = `$0.000018` (raw: `1.773477764674172e-05`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-14T03:20:34+00:00`)
- **[F19]** Drawdown from 3-day high = `-76.54%` (raw: `-76.54`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-14T03:20:34+00:00`)
- **[F20]** Peak-to-median daily volume ratio (lumpiness) = `2.80x` (raw: `2.8`) — `GET /onchain/networks/solana/tokens/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-14T03:20:34+00:00`)
- **[F21]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-14T03:20:34+00:00`)
- **[F22]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-14T03:20:34+00:00`)
- **[F23]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-14T03:20:34+00:00`)
- **[F24]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.000494` (raw: `0.000494`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-14T03:20:34+00:00`)
- **[F25]** Jupiter quote vs CoinGecko spot price gap = `+2.46%` (raw: `2.46`) — `Calculated from F24 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-14T03:20:34+00:00`)
- **[F26]** Jupiter reported price impact ($1,000 buy) = `-0.0267%` (raw: `-0.0267`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-14T03:20:34+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
