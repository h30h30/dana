# Dana Research Memo: Lamport Robotics (LAMPORT) on Solana

> **As of:** `2026-12-21T04:04:55+00:00` | **Mint:** `D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` | **Arms Active:** `7/7` | **Risk:** `35/100 (MODERATE)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (9/9 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun)

## Bottom line
Lamport Robotics (LAMPORT) [meta] trades at a spot price of $0.000770 [F01] with a fully diluted valuation and verified market cap of $768.82K [F02, F03]. The asset carries a moderate risk score of thirty-five out of one hundred [RISK] and a caution execution guard [RISK]. While foundational security parameters show that on-chain mint and freeze authorities are revoked [F25, F26], liquidity and volume characteristics present notable structural concerns. 

## Market, Liquidity & Holder Analysis
Combined liquidity across the top five pools sits at $139.12K [F10], failing the two hundred fifty thousand dollar threshold and triggering a low-liquidity warning [RISK]. The primary Raydium pool holds $68.12K [F11] in liquidity, is forty-five point four days old [F14], and recorded a twenty-four hour price surge of one hundred fifty-five point five percent [F12] alongside a buy transaction share of fifty-two point one percent across twelve thousand one hundred forty buys and eleven thousand one hundred sixty-nine sells [F13]. Single-sided token reserves across pools measure $56.86K [F05]. Twenty-four hour DEX volume reaches $3.04M [F04], which yields a volume-to-liquidity ratio of twenty-one point eight-eight times [F15], exceeding the fifteen times threshold and indicating spike or wash risk [RISK]. 

The token has a total of two thousand five hundred two on-chain holders [F08]. The top ten holders control thirty-nine point four five percent of the supply [F09, F16, F17], triggering a holder concentration warning as it exceeds thirty percent [RISK]. Price action over a thirty-day window reflects a high of $0.002487 [F18], a low of $0.000025 [F19], and a current drawdown of sixty-nine point seven seven percent [F20], accompanied by extreme volume lumpiness with a peak-to-median daily volume ratio of four hundred eighty-six point nine nine times [F21]. Executable Jupiter pricing for a one thousand dollar buy is $0.000775 [F27] with a minor price gap of plus zero point six four percent [F28] and minimal price impact of minus zero point zero zero six three percent [F29].

## Context & Recent Signals
The asset holds a GeckoTerminal score of seventy-six point one out of one hundred [F06] with verified metadata [F07]. There are zero matched CoinGecko AI insights [F22] and zero matched CoinGecko news articles [F23] recorded for the token.

## Risks and Unknowns
Logged unknowns and structural gaps include:
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin ID lamport-robotics.
- No CoinGecko News articles found for coin ID lamport-robotics.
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
| `[F01]` | market | Spot price (USD) | **$0.000770** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$768.82K** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$768.82K** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.04M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$56.86K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **76.1/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **2,502** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **39.45%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$139.12K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$68.12K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+155.53%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **52.1% (12,140 buys / 11,169 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **45.4 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **21.88x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **39.45%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **39.45%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.002487** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.000025** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-69.77%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **486.99x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.000775** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.64%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0063%** | Direct API |

## 2. Rule-Based Risk Card — 35/100 (MODERATE) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $139,120 | < $250,000 | +15 |
| holder_concentration_warn | **TRIGGERED** | 39.45% | > 30.0% | +10 |
| young_top_pool | **PASS** | 1088.4h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **TRIGGERED** | 21.88x | > 15.0x | +10 |
| low_gt_score | **PASS** | 76.1 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.64% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| LAMPORT / SOL | raydium | $68.12K | $1.69M | 2026-11-05 |
| LAMPORT / SOL | meteora | $61.89K | $927.50K | 2026-11-10 |
| LAMPORT / SOL | meteora-dlmm-pro | $4.44K | $265.25K | 2026-12-19 |
| LAMPORT / SOL | meteora-dlmm-pro | $3.07K | $88.92K | 2026-12-20 |
| LAMPORT / SOL | raydium-clmm | $1.61K | $8.39K | 2026-12-20 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (9/9 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.000770` (raw: `0.000769934446`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-21T04:04:55+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$768.82K` (raw: `768820.745826166`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-21T04:04:55+00:00`)
- **[F03]** Verified market cap (USD) = `$768.82K` (raw: `768820.745826166`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-21T04:04:55+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.04M` (raw: `3043512.88584717`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-21T04:04:55+00:00`)
- **[F05]** Single-sided token reserve across pools = `$56.86K` (raw: `56861.46390488146`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun` (as of `2026-12-21T04:04:55+00:00`)
- **[F06]** GeckoTerminal (GT) score = `76.1/100` (raw: `76.1`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/info` (as of `2026-12-21T04:04:55+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/info` (as of `2026-12-21T04:04:55+00:00`)
- **[F08]** Total onchain holders = `2,502` (raw: `2502`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/info` (as of `2026-12-21T04:04:55+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `39.45%` (raw: `39.4491`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/info` (as of `2026-12-21T04:04:55+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$139.12K` (raw: `139119.55`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-21T04:04:55+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$68.12K` (raw: `68115.75`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` (as of `2026-12-21T04:04:55+00:00`)
- **[F12]** Primary pool 24h price change = `+155.53%` (raw: `155.53`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` (as of `2026-12-21T04:04:55+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `52.1% (12,140 buys / 11,169 sells)` (raw: `52.1`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-21T04:04:55+00:00`)
- **[F14]** Primary pool age = `45.4 days` (raw: `1088.4`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-21T04:04:55+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `21.88x` (raw: `21.88`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-21T04:04:55+00:00`)
- **[F16]** Top 10 holders combined share = `39.45%` (raw: `39.45`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-21T04:04:56+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `39.45%` (raw: `39.45`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-21T04:04:56+00:00`)
- **[F18]** 30-day high price = `$0.002487` (raw: `0.002486971400985966`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-21T04:04:56+00:00`)
- **[F19]** 30-day low price = `$0.000025` (raw: `2.4761391415905637e-05`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-21T04:04:56+00:00`)
- **[F20]** Drawdown from 30-day high = `-69.77%` (raw: `-69.77`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-21T04:04:56+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `486.99x` (raw: `486.99`) — `GET /onchain/networks/solana/tokens/D4CzGsZgusVj2K8R1its5H8WWdo9mazbDwBc6qvsmfun/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-21T04:04:56+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=lamport-robotics` (as of `2026-12-21T04:04:55+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=lamport-robotics` (as of `2026-12-21T04:04:55+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:04:56+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:04:56+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T04:04:56+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.000775` (raw: `0.000775`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-21T04:04:56+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.64%` (raw: `0.64`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-21T04:04:56+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0063%` (raw: `-0.0063`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-21T04:04:56+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
