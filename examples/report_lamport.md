# Dana Research Memo: Lamport Robotics (LAMPORT) on Solana

> **As of:** `2026-12-20T16:52:43+00:00` | **Mint:** `D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` | **Arms Active:** `7/7` | **Risk:** `45/100 (MODERATE)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (37/37 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun)

## Bottom line
Lamport Robotics (LAMPORT) [meta] trades at a spot price of $0.000903 [F01] with a verified market cap of $901.97K [F03] and a fully diluted valuation of $901.97K [F02]. The asset carries a moderate risk score of 45/100 [RISK] and a execution guard status of CAUTION [RISK], primarily driven by thin pool liquidity relative to volume and a Jupiter quote price gap exceeding normal thresholds. On-chain security parameters are sound with both mint and freeze authorities revoked [F25, F26].

## Market, Liquidity & Holder Analysis
Combined top-five pool liquidity sits at $153.88K [F10], failing the $250,000 threshold [RISK] and triggering a low-liquidity warning [RISK]. The primary Raydium pool holds $76.09K [F11] in liquidity and is 44.9 days [F14] (or 1077.2 hours [RISK]) old. Despite modest depth, twenty-four-hour DEX volume reached $3.05M [F04], yielding an abnormal volume-to-liquidity ratio of 19.83x [F15] that exceeds the 15.0x safety limit [RISK] and flags potential volume lumpy behavior or wash trading risks [RISK]. The primary pool experienced a twenty-four-hour price surge of +1107.26% [F12] with a buy transaction share of 52.5% [F13] across 13,422 buys and 12,146 sells [F13]. Over a thirty-day window, LAMPORT reached a high of $0.002487 [F18] and a low of $0.000025 [F19], reflecting a -63.68% [F20] drawdown from its peak and a severe volume lumpiness ratio (peak-to-median daily volume) of 411.21x [F21]. Single-sided token reserves across pools total $64.49K [F05]. Total on-chain holders stand at 2,572 [F08], with the top ten holders controlling 38.56% [F09, F16, F17] of the supply, which triggers a holder concentration warning as it exceeds thirty percent [RISK].

## Context & Recent Signals
The asset operates on the SPL Token-2022 standard [F24]. GeckoTerminal awards the token a score of 76.1/100 [F06] with verified metadata [F07]. Executable pricing via Jupiter for a one thousand USDC buy yields an effective price of $0.000918 [F27] with a reported price impact of -0.0227% [F29]. This creates a +1.65% [F28] price gap relative to the CoinGecko spot price, exceeding the 1.5% tolerance threshold [RISK] and triggering a cautionary rule [RISK]. Zero matched CoinGecko AI insights [F22] and zero news articles [F23] were found for the token.

## Risks and Unknowns
Risk factors include a Jupiter quote gap of +1.65% [RISK], a combined top-five liquidity pool size of $153.88K [F10] below the $250,000 minimum [RISK], top-ten holder concentration at 38.56% [F09] exceeding the 30% ceiling [RISK], and an elevated twenty-four-hour volume-to-liquidity ratio of 19.83x [F15] surpassing the 15.0x limit [RISK]. Positive structural notes include revoked mint authority [F25], revoked freeze authority [F26], and a GeckoTerminal score of 76.1 [F06] clearing the 50.0 safety mark [RISK].

Logged unknowns and coverage gaps comprise:
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'lamport-robotics'.
- No CoinGecko News articles found for coin_id 'lamport-robotics'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'lamport-robotics'.
- No CoinGecko News articles found for coin_id 'lamport-robotics'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.000903** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$901.97K** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$901.97K** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.05M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$64.49K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **76.1/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **2,572** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **38.56%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$153.88K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$76.09K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+1107.26%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **52.5% (13,422 buys / 12,146 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **44.9 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **19.83x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **38.56%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **38.56%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.002487** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000025** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-63.68%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **411.21x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.000918** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.65%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0227%** | Direct API |

## 2. Rule-Based Risk Card — 45/100 (MODERATE) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $153,883 | < $250,000 | +15 |
| holder_concentration_warn | **TRIGGERED** | 38.56% | > 30.0% | +10 |
| young_top_pool | **PASS** | 1077.2h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **TRIGGERED** | 19.83x | > 15.0x | +10 |
| low_gt_score | **PASS** | 76.1 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap_warn | **TRIGGERED** | +1.65% (impact -0.02%) | > 1.5% | +10 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| LAMPORT / SOL | raydium | $76.09K | $1.94M | 2026-11-05 |
| LAMPORT / SOL | meteora | $66.56K | $744.22K | 2026-11-10 |
| LAMPORT / SOL | meteora-dlmm-pro | $7.46K | $253.28K | 2026-12-19 |
| LAMPORT / SOL | meteora-dlmm-pro | $2.84K | $70.93K | 2026-12-20 |
| LAMPORT / USDC | meteora-dlmm-pro | $925.90 | $46.73K | 2026-12-19 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (37/37 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.000903` (raw: `0.0009032795377`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-20T16:52:43+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$901.97K` (raw: `901974.168131546`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-20T16:52:43+00:00`)
- **[F03]** Verified market cap (USD) = `$901.97K` (raw: `901974.172652211`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-20T16:52:43+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.05M` (raw: `3051250.27210527`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-20T16:52:43+00:00`)
- **[F05]** Single-sided token reserve across pools = `$64.49K` (raw: `64492.11436340686`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-20T16:52:43+00:00`)
- **[F06]** GeckoTerminal (GT) score = `76.1/100` (raw: `76.1`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/info` (as of `2026-12-20T16:52:43+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/info` (as of `2026-12-20T16:52:43+00:00`)
- **[F08]** Total onchain holders = `2,572` (raw: `2572`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/info` (as of `2026-12-20T16:52:43+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `38.56%` (raw: `38.5605`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/info` (as of `2026-12-20T16:52:43+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$153.88K` (raw: `153883.13`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-20T16:52:43+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$76.09K` (raw: `76093.67`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` (as of `2026-12-20T16:52:43+00:00`)
- **[F12]** Primary pool 24h price change = `+1107.26%` (raw: `1107.26`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` (as of `2026-12-20T16:52:43+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `52.5% (13,422 buys / 12,146 sells)` (raw: `52.5`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-20T16:52:43+00:00`)
- **[F14]** Primary pool age = `44.9 days` (raw: `1077.2`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-20T16:52:43+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `19.83x` (raw: `19.83`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-20T16:52:43+00:00`)
- **[F16]** Top 10 holders combined share = `38.56%` (raw: `38.56`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-20T16:52:44+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `38.56%` (raw: `38.56`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-20T16:52:44+00:00`)
- **[F18]** 30-day high price = `$0.002487` (raw: `0.002486971400985966`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-20T16:52:44+00:00`)
- **[F19]** 30-day low price = `$0.000025` (raw: `2.4761391415905637e-05`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-20T16:52:44+00:00`)
- **[F20]** Drawdown from 30-day high = `-63.68%` (raw: `-63.68`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-20T16:52:44+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `411.21x` (raw: `411.21`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-20T16:52:44+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=lamport-robotics` (as of `2026-12-20T16:52:43+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=lamport-robotics` (as of `2026-12-20T16:52:43+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T16:52:44+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T16:52:44+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T16:52:44+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.000918` (raw: `0.000918`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-20T16:52:44+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+1.65%` (raw: `1.65`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-20T16:52:44+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0227%` (raw: `-0.0227`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-20T16:52:44+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
