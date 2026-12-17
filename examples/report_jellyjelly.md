# Dana Research Memo: jelly-my-jelly (jellyjelly) on Solana

> **As of:** `2026-12-17T04:45:40+00:00` | **Mint:** `FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` | **Arms Active:** `7/7` | **Risk:** `25/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (36/36 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump)

## Bottom line
Jelly-My-Jelly (`jellyjelly`) [meta] trades at a spot price of $0.067396 [F01] with a verified market cap of $67.40M [F03] and a fully diluted valuation (FDV) of $67.39M [F02]. The asset holds an execution guard status of ALLOW [RISK] with a risk score of 25/100 [RISK] (LOW level [RISK]), underpinned by healthy top-five pool liquidity of $4.15M [F10] and revoked on-chain mint [F25] and freeze authorities [F26]. However, severe structural concentration risks persist, as the top ten holders control 86.92% [F16] of the supply, mirroring historical pump-and-dump behaviors and previous exchange delistings [I03].

## Market, Liquidity & Holder Analysis
The token exhibits a 24-hour DEX volume of $3.79M [F04] and a volume-to-liquidity ratio of 0.91x [F15]. Liquidity is concentrated heavily in its primary Raydium pool [F11], which accounts for $4.09M [F11] of the total $4.15M [F10] top-five pool liquidity and is 230.2 days old [F14]. Over the past twenty-four hours, the primary pool gained 16.96% [F12] with ten thousand three hundred thirty-one buys against eleven thousand twenty-five sells, reflecting a buy transaction share of 48.4% [F13]. Single-sided token reserves across pools stand at $2.40M [F05]. Across thirty-day trading ranges, the token reached a high of $0.070849 [F18] and a low of $0.028717 [F19], placing the current drawdown from its thirty-day high at -5.42% [F20]. Volume lumpiness is elevated, indicated by a peak-to-median daily volume ratio of 10.55x [F21]. On-chain distribution shows thirty-three thousand nine25 total holders [F08], but holder concentration is highly critical: the top ten holders own 86.92% [F09] of the supply, which triggered the holder concentration risk rule [RISK].

## Context & Recent Signals
GeckoTerminal assigns the asset a score of 89.6/100 [F06] with verified metadata [F07]. Jupiter executable quotes for a one thousand USDC buy show a price of $0.067595 [F27], yielding a nominal +0.30% price gap relative to CoinGecko spot [F28] and a minimal price impact of -0.0001% [F29]. Historical context reveals extreme volatility and prior manipulation flags: Bubblemaps previously flagged that seven wallets withdrew twenty percent of supply from exchanges prior to a +600% surge [I04], and historical price action included a drop of 87.6% from a five hundred million dollar peak within two days [I02], past whale manipulation on HyperLiquid leading to delisting [I03], and recent leverage activity such as trader 0x9236 securing a 73.67% return on a four times long [N01]. Five CoinGecko AI insights [F22] and five news articles [F23] track these developments.

## Risks and Unknowns
The risk evaluation engine registered a score of 25/100 [RISK] driven entirely by the critical holder concentration rule [RISK], where untagged top holders command 86.92% [RISK] of the supply, far exceeding the 50.0% [RISK] warning threshold. Conversely, liquidity depth passed comfortably with $4,151,308 [RISK] in top-five pool liquidity against a threshold of $250,000 [RISK], the pool age of 5524.7h [RISK] exceeded the seventy-two-hour limit [RISK], and the volume-to-liquidity ratio of 0.91x [RISK] avoided excessive spikes [RISK]. GeckoTerminal score of 89.6 [RISK] remained well above the fifty-point floor [RISK], mint [F25] and freeze [F26] authorities remain successfully revoked [RISK], and the Jupiter price gap of +0.30% [RISK] stays well within the 1.5% ceiling [RISK]. 

Logged coverage gaps and unknowns comprise the following: Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.067396** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$67.39M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$67.40M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$3.79M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$2.40M** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **33,925** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **86.92%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$4.15M** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (raydium) | **$4.09M** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+16.96%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **48.4% (10,331 buys / 11,025 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **230.2 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **0.91x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **86.92%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **86.92%** | Calculated |
| `[F18]` | ohlcv | 30-day high price | **$0.070849** | Calculated |
| `[F19]` | ohlcv | 30-day low price | **$0.028717** | Calculated |
| `[F20]` | ohlcv | Drawdown from 30-day high | **-5.42%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **10.55x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$0.067595** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.30%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0001%** | Direct API |

## 2. Rule-Based Risk Card — 25/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $4,151,308 | >= $250,000 | +0 |
| holder_concentration_critical | **TRIGGERED** | 86.92% | > 50.0% | +25 |
| young_top_pool | **PASS** | 5524.7h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 0.91x | > 15.0x | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.30% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| jellyjelly / SOL | raydium | $4.09M | $3.77M | 2026-05-01 |
| jellyjelly / SOL | orca | $17.98K | $12.91K | 2025-01-30 |
| jellyjelly / SOL | meteora | $5.15K | $8.61K | 2025-01-30 |
| Coinomi / jellyjelly | orca | $16.07K | $2.44K | 2026-04-08 |
| jellyjelly / SOL | meteora | $20.22K | $332.22 | 2025-01-29 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (36/36 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.067396` (raw: `0.06739627409`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-17T04:45:40+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$67.39M` (raw: `67393980.443979`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-17T04:45:40+00:00`)
- **[F03]** Verified market cap (USD) = `$67.40M` (raw: `67396213.3912205`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-17T04:45:40+00:00`)
- **[F04]** 24h DEX volume (USD) = `$3.79M` (raw: `3794787.1487415`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-17T04:45:40+00:00`)
- **[F05]** Single-sided token reserve across pools = `$2.40M` (raw: `2395110.119827348`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump` (as of `2026-12-17T04:45:40+00:00`)
- **[F06]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-17T04:45:40+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-17T04:45:40+00:00`)
- **[F08]** Total onchain holders = `33,925` (raw: `33925`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-17T04:45:40+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `86.92%` (raw: `86.919`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/info` (as of `2026-12-17T04:45:40+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$4.15M` (raw: `4151307.65`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-17T04:45:40+00:00`)
- **[F11]** Primary pool liquidity (raydium) = `$4.09M` (raw: `4091892.68`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` (as of `2026-12-17T04:45:40+00:00`)
- **[F12]** Primary pool 24h price change = `+16.96%` (raw: `16.96`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` (as of `2026-12-17T04:45:40+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `48.4% (10,331 buys / 11,025 sells)` (raw: `48.4`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-17T04:45:40+00:00`)
- **[F14]** Primary pool age = `230.2 days` (raw: `5524.7`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-17T04:45:40+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `0.91x` (raw: `0.91`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-17T04:45:40+00:00`)
- **[F16]** Top 10 holders combined share = `86.92%` (raw: `86.92`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-17T04:45:41+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `86.92%` (raw: `86.92`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-17T04:45:41+00:00`)
- **[F18]** 30-day high price = `$0.070849` (raw: `0.07084928366850976`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-17T04:45:41+00:00`)
- **[F19]** 30-day low price = `$0.028717` (raw: `0.028716593271236258`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-17T04:45:41+00:00`)
- **[F20]** Drawdown from 30-day high = `-5.42%` (raw: `-5.42`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-17T04:45:41+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `10.55x` (raw: `10.55`) — `GET /onchain/networks/solana/tokens/FeR8VBqNRSUD5NtXAj2n3j1dAHkZHfyDktKuLXD4pump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-17T04:45:41+00:00`)
- **[F22]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=jelly-my-jelly` (as of `2026-12-17T04:45:40+00:00`)
- **[F23]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=jelly-my-jelly` (as of `2026-12-17T04:45:40+00:00`)
- **[F24]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:45:41+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:45:41+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:45:41+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (metis) = `$0.067595` (raw: `0.067595`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-17T04:45:41+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.30%` (raw: `0.3`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-17T04:45:41+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0001%` (raw: `-0.0001`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-17T04:45:41+00:00`)
- **[I01]** CoinGecko AI Insight: JELLYJELLY Listed as Hotcoin Daily Top Gainer (posted `2026-06-15T08:56:11.185623Z`)
- **[I02]** CoinGecko AI Insight: JELLY Market Cap Drops 87.6% (posted `2025-11-07T06:55:55.103164Z`)
- **[I03]** CoinGecko AI Insight: JELLYJELLY Past Manipulation Led to Delisting (posted `2025-11-05T07:56:08.422131Z`)
- **[I04]** CoinGecko AI Insight: Bubblemaps Flags JELLYJELLY Manipulation Concerns (posted `2025-11-05T07:56:08.401400Z`)
- **[I05]** CoinGecko AI Insight: JELLYJELLY Soars Amidst Crypto Downturn (posted `2025-11-05T07:56:08.377787Z`)
- **[N01]** News (Lookonchain): Trader 0x9236 Gains $103.6K on 4x $JELLYJELLY Long in 1 Day, 73.67% Return — https://lookonchain.com/feeds/84748
- **[N02]** News (Lookonchain): Trader 0x9236 opened a 4x long on 13.04M $JELLYJELLY ($563K) on Aster yesterday and is already up $103.6K in just 1 day, a 73.67% return! — https://lookonchain.com/feeds/84742
- **[N03]** News (Lookonchain): JELLY Market Cap Sees 87% Evaporation from All-Time High, AIA Skyrockets 800% Before Slight Pullback — https://lookonchain.com/feeds/36096
- **[N04]** News (BeInCrypto): JELLYJELLY Hits $500 Million Market Cap Amid Crypto Crash, Attracts Manipulation Scrutiny — https://beincrypto.com/jellyjelly-crypto-surge-manipulation-claims/
- **[N05]** News (Lookonchain): JELLY Surges 130% in 24 Hours, Market Cap Hits Above $220 Million — https://lookonchain.com/feeds/35632

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
