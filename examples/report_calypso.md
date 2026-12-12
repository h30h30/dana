# Dana Research Memo: Claudeligula (CALYPSO) on Solana

> **As of:** `2026-12-12T13:47:11+00:00` | **Mint:** `HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` | **Arms Active:** `6/7` | **Risk:** `45/100 (MODERATE)` | **Execution Guard:** `CAUTION`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (9/9 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: CAUTION** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump)

## Bottom line
Claudeligula (CALYPSO) [meta] is assigned a moderate risk score of forty-five out of one hundred [RISK] with a caution execution guard [RISK]. The asset trades at a spot price of $0.001451 [F01] under the SPL Token-2022 program standard [F21]. On-chain mint authority and freeze authority are both revoked [F22, F23], mitigating supply inflation and wallet freezing risks. However, low primary pool liquidity under two hundred fifty thousand dollars [RISK] and extreme trading velocity relative to available depth necessitate strict risk management.

## Market, Liquidity & Holder Analysis
The fully diluted valuation stands at $1.43M [F02], while twenty-four-hour DEX volume reaches $9.41M [F03]. Combined top-five pool liquidity is registered at $225.94K [F09], with the primary pumpswap pool holding $124.84K [F10]. Single-sided token reserves across pools equal $84.16K [F04]. The twenty-four-hour volume to top-five liquidity ratio sits at forty-one point six three times [F14], crossing the fifteen times threshold [RISK] and indicating significant wash or spike risk. The primary pool is seventeen point six hours old [F13], triggering young pool warnings [RISK] given it is under seventy-two hours [RISK]. The primary pool experienced a price increase of thirty-four hundred fifty-one point eight four percent [F11] with a buy transaction share of fifty-four point zero percent across sixty thousand nine02 buys and fifty-one thousand nine hundred thirty-eight sells [F12]. Two-day high and low prices are marked at $0.002043 [F17] and $0.000039 [F18] respectively, reflecting a twenty-eight point nine six percent drawdown from the peak [F19]. Peak-to-median daily volume lumpiness is measured at one point three six times [F20]. Total on-chain holders equal four thousand seven hundred ninety-seven [F07], and the top ten holders combined share is eighteen point zero six percent [F08, F15, F16]. Jupiter executable pricing for a one thousand dollar USDC buy is $0.001472 [F24] with a price gap of plus one point four one percent [F25] and an impact of minus zero point zero one percent [F26], successfully passing the one point five percent price gap rule [RISK].

## Context & Recent Signals
The asset has a GeckoTerminal score of seventy-nine point six out of one hundred [F05], passing the fifty point zero minimum threshold [RISK]. GeckoTerminal verified metadata is marked as no [F06], and verified market cap is unverified and null [RISK]. The token has no linked coingecko_coin_id, causing coin insights and news arms to be skipped. No insights or news items were logged in the ledger.

## Risks and Unknowns
The risk evaluation yielded a score of forty-five [RISK] driven by low liquidity [RISK], young pool age [RISK], abnormal volume-to-liquidity ratios [RISK], and unverified market cap data [RISK]. Listed coverage gaps and unknowns include: CoinGecko verified market cap is null or unverified, with FDV shown separately and not substituted; the token includes bonding-curve launchpad metadata indicating it graduated; the top-holders beta endpoint returned zero labeled CEX, LP, or vault tags among the top ten wallets, meaning the untagged share equals the total top-ten share and may include unlabeled protocol or exchange custody wallets; the token has no linked coingecko_coin_id, leading to skipped Coin Insights and News arms; and Token-2022 extensions were detected on-chain, specifically metadataPointer and tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- CoinGecko verified market cap is null/unverified; FDV is shown separately and not substituted.
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- Token has no linked coingecko_coin_id; Coin Insights and News arms were skipped.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.001451** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$1.43M** | Direct API |
| `[F03]` | market | 24h DEX volume (USD) | **$9.41M** | Direct API |
| `[F04]` | market | Single-sided token reserve across pools | **$84.16K** | Direct API |
| `[F05]` | metadata | GeckoTerminal (GT) score | **79.6/100** | Direct API |
| `[F06]` | metadata | GT verified metadata | **No** | Direct API |
| `[F07]` | metadata | Total onchain holders | **4,797** | Direct API |
| `[F08]` | metadata | Top 10 holders share (all wallet types) | **18.06%** | Direct API |
| `[F09]` | liquidity | Top 5 pools combined liquidity | **$225.94K** | Calculated |
| `[F10]` | liquidity | Primary pool liquidity (pumpswap) | **$124.84K** | Direct API |
| `[F11]` | liquidity | Primary pool 24h price change | **+3451.84%** | Direct API |
| `[F12]` | liquidity | Primary pool 24h buy transaction share | **54.0% (60,902 buys / 51,938 sells)** | Calculated |
| `[F13]` | liquidity | Primary pool age | **17.6 hours** | Calculated |
| `[F14]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **41.63x** | Calculated |
| `[F15]` | holders | Top 10 holders combined share | **18.06%** | Calculated |
| `[F16]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **18.06%** | Calculated |
| `[F17]` | ohlcv | 2-day high price | **$0.002043** | Calculated |
| `[F18]` | ohlcv | 2-day low price | **$0.000039** | Calculated |
| `[F19]` | ohlcv | Drawdown from 2-day high | **-28.96%** | Calculated |
| `[F20]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **1.36x** | Calculated |
| `[F21]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F22]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F23]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F24]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.001472** | Calculated |
| `[F25]` | solana | Jupiter quote vs CoinGecko spot price gap | **+1.41%** | Calculated |
| `[F26]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0100%** | Direct API |

## 2. Rule-Based Risk Card — 45/100 (MODERATE) | Guard: CAUTION

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| low_liquidity_warn | **TRIGGERED** | $225,939 | < $250,000 | +15 |
| holder_concentration | **PASS** | 18.06% | <= 30.0% | +0 |
| young_top_pool | **TRIGGERED** | 17.6h | < 72.0h | +15 |
| abnormal_vol_liq_ratio | **TRIGGERED** | 41.63x | > 15.0x | +10 |
| low_gt_score | **PASS** | 79.6 | < 50.0 | +0 |
| unverified_market_cap | **TRIGGERED** | null | verified required | +5 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +1.41% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| CALYPSO / ANT | pumpswap | $124.84K | $7.37M | 2026-12-11 |
| CALYPSO / SOL | meteora | $65.68K | $973.29K | 2026-12-11 |
| CALYPSO / SOL | meteora | $25.07K | $310.39K | 2026-12-11 |
| CALYPSO / SOL | meteora-dlmm-pro | $6.64K | $281.83K | 2026-12-11 |
| CALYPSO / SOL | meteora | $3.71K | $59.84K | 2026-12-11 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (9/9 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.001451` (raw: `0.001451299051`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` (as of `2026-12-12T13:47:11+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$1.43M` (raw: `1426926.64533044`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` (as of `2026-12-12T13:47:11+00:00`)
- **[F03]** 24h DEX volume (USD) = `$9.41M` (raw: `9405368.14663114`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` (as of `2026-12-12T13:47:11+00:00`)
- **[F04]** Single-sided token reserve across pools = `$84.16K` (raw: `84157.00436304833`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump` (as of `2026-12-12T13:47:11+00:00`)
- **[F05]** GeckoTerminal (GT) score = `79.6/100` (raw: `79.6`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/info` (as of `2026-12-12T13:47:12+00:00`)
- **[F06]** GT verified metadata = `No` (raw: `False`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/info` (as of `2026-12-12T13:47:12+00:00`)
- **[F07]** Total onchain holders = `4,797` (raw: `4797`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/info` (as of `2026-12-12T13:47:12+00:00`)
- **[F08]** Top 10 holders share (all wallet types) = `18.06%` (raw: `18.0575`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/info` (as of `2026-12-12T13:47:12+00:00`)
- **[F09]** Top 5 pools combined liquidity = `$225.94K` (raw: `225938.97`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-12T13:47:12+00:00`)
- **[F10]** Primary pool liquidity (pumpswap) = `$124.84K` (raw: `124840.28`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` (as of `2026-12-12T13:47:12+00:00`)
- **[F11]** Primary pool 24h price change = `+3451.84%` (raw: `3451.84`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` (as of `2026-12-12T13:47:12+00:00`)
- **[F12]** Primary pool 24h buy transaction share = `54.0% (60,902 buys / 51,938 sells)` (raw: `54.0`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-12T13:47:12+00:00`)
- **[F13]** Primary pool age = `17.6 hours` (raw: `17.6`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-12T13:47:12+00:00`)
- **[F14]** 24h Volume / Top-5 Liquidity ratio = `41.63x` (raw: `41.63`) — `Calculated from F09 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-12T13:47:11+00:00`)
- **[F15]** Top 10 holders combined share = `18.06%` (raw: `18.06`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-12T13:47:12+00:00`)
- **[F16]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `18.06%` (raw: `18.06`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-12T13:47:12+00:00`)
- **[F17]** 2-day high price = `$0.002043` (raw: `0.002042945239759843`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-12T13:47:12+00:00`)
- **[F18]** 2-day low price = `$0.000039` (raw: `3.936822125563448e-05`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-12T13:47:12+00:00`)
- **[F19]** Drawdown from 2-day high = `-28.96%` (raw: `-28.96`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-12T13:47:12+00:00`)
- **[F20]** Peak-to-median daily volume ratio (lumpiness) = `1.36x` (raw: `1.36`) — `GET /onchain/networks/solana/tokens/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-12T13:47:12+00:00`)
- **[F21]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-12T13:47:12+00:00`)
- **[F22]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-12T13:47:12+00:00`)
- **[F23]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-12T13:47:12+00:00`)
- **[F24]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.001472` (raw: `0.001472`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-12T13:47:12+00:00`)
- **[F25]** Jupiter quote vs CoinGecko spot price gap = `+1.41%` (raw: `1.41`) — `Calculated from F24 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-12T13:47:12+00:00`)
- **[F26]** Jupiter reported price impact ($1,000 buy) = `-0.0100%` (raw: `-0.01`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-12T13:47:12+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
