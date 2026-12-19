# Dana Research Memo: TwoStrangers (TWO) on Solana

> **As of:** `2026-12-19T03:58:15+00:00` | **Mint:** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` | **Arms Active:** `7/7` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (12/12 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

## Bottom line
TwoStrangers (TWO) [meta] trades at a spot price of $0.002377 [F01] with a verified market cap of $2.28M [F03] and a fully diluted valuation of $2.28M [F02]. The asset receives a risk score of zero [RISK] out of one hundred, resulting in a low [RISK] risk level and an execution guard status of allow [RISK]. On-chain authority checks show that both the mint authority [F25] and the freeze authority [F26] are revoked. No coverage gaps were logged beyond the explicitly stated unknowns.

## Market, Liquidity & Holder Analysis
The token exhibits a twenty-four-hour DEX volume of $1.05M [F04], paired against a top-five pool combined liquidity of $360.58K [F10]. This yields a volume-to-top-five-liquidity ratio of 2.90x [F15], which passes baseline stability checks [RISK]. The primary liquidity pool on pumpswap [F11] holds $147.90K [F11] in liquidity and has an age of nine point seven days [F14] (two hundred thirty-one point eight hours [RISK]). Over the last twenty-four hours, the primary pool gained seven point zero seven percent [F12] with a buy transaction share of fifty-four point two percent, broken down into three thousand nine hundred forty-eight buys versus three thousand three hundred thirty-six sells [F13]. Single-sided token reserves across pools stand at $116.00K [F05]. Holder distribution spans twelve thousand six-hundred fifty-four total on-chain holders [F08], with the top ten wallets holding a combined share of eighteen point six-eight percent [F16]. Because zero labeled CEX, LP, or vault wallets were detected among the top ten [F17], the untagged concentration remains at eighteen point six-eight percent [F17], staying well within normal safety thresholds [RISK]. 

## Context & Recent Signals
Over an eleven-day window, the asset reached a high price of $0.006098 [F18] and a low price of $0.000015 [F19], creating a current drawdown from the eleven-day high of sixty-one point one-two percent [F20]. Volume lumpiness, measured by the peak-to-median daily volume ratio, sits at 2.02x [F21]. GeckoTerminal awards the token a score of eighty-six point five out of one hundred [F06] alongside verified metadata status [F07]. Executing a one-thousand-dollar USDC buy via Jupiter routes through okx [F27] at an executable price of $0.002400 [F27], representing a price gap of plus zero point nine-six percent [F28] relative to the CoinGecko spot price with a reported price impact of negative zero point zero one one two percent [F29], passing execution validation [RISK]. Matched CoinGecko AI insights total zero [F22], and matched CoinGecko news articles total zero [F23].

## Risks and Unknowns
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned zero labeled CEX/LP/vault tags among top ten wallets; untagged share equals total top-ten share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Token includes bonding-curve launchpad metadata (graduated=True).
- Top-holders beta endpoint returned 0 labeled CEX/LP/vault tags among top 10 wallets; untagged share equals total top-10 share and may include unlabeled protocol or exchange custody wallets.
- No CoinGecko AI Insights found for coin_id 'twostrangers'.
- No CoinGecko News articles found for coin_id 'twostrangers'.
- Token-2022 extensions detected on-chain: metadataPointer, tokenMetadata.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | market | Spot price (USD) | **$0.002377** | Direct API |
| `[F02]` | market | Fully diluted valuation (FDV) | **$2.28M** | Direct API |
| `[F03]` | market | Verified market cap (USD) | **$2.28M** | Direct API |
| `[F04]` | market | 24h DEX volume (USD) | **$1.05M** | Direct API |
| `[F05]` | market | Single-sided token reserve across pools | **$116.00K** | Direct API |
| `[F06]` | metadata | GeckoTerminal (GT) score | **86.5/100** | Direct API |
| `[F07]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F08]` | metadata | Total onchain holders | **12,654** | Direct API |
| `[F09]` | metadata | Top 10 holders share (all wallet types) | **18.68%** | Direct API |
| `[F10]` | liquidity | Top 5 pools combined liquidity | **$360.58K** | Calculated |
| `[F11]` | liquidity | Primary pool liquidity (pumpswap) | **$147.90K** | Direct API |
| `[F12]` | liquidity | Primary pool 24h price change | **+7.07%** | Direct API |
| `[F13]` | liquidity | Primary pool 24h buy transaction share | **54.2% (3,948 buys / 3,336 sells)** | Calculated |
| `[F14]` | liquidity | Primary pool age | **9.7 days** | Calculated |
| `[F15]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **2.90x** | Calculated |
| `[F16]` | holders | Top 10 holders combined share | **18.68%** | Calculated |
| `[F17]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **18.68%** | Calculated |
| `[F18]` | ohlcv | 11-day high price | **$0.006098** | Calculated |
| `[F19]` | ohlcv | 11-day low price | **$0.000015** | Calculated |
| `[F20]` | ohlcv | Drawdown from 11-day high | **-61.12%** | Calculated |
| `[F21]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **2.02x** | Calculated |
| `[F22]` | context | Matched CoinGecko AI insights | **0** | Direct API |
| `[F23]` | context | Matched CoinGecko news articles | **0** | Direct API |
| `[F24]` | solana | On-chain token program standard | **SPL Token-2022** | Direct API |
| `[F25]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F26]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F27]` | solana | Jupiter executable price for $1,000 USDC buy (okx) | **$0.002400** | Calculated |
| `[F28]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.96%** | Calculated |
| `[F29]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0112%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $360,577 | >= $250,000 | +0 |
| holder_concentration | **PASS** | 18.68% | <= 30.0% | +0 |
| young_top_pool | **PASS** | 231.8h | < 72.0h | +0 |
| abnormal_vol_liq_ratio | **PASS** | 2.90x | > 15.0x | +0 |
| low_gt_score | **PASS** | 86.5 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.96% (impact -0.01%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| TWO / SOL | pumpswap | $147.90K | $518.37K | 2026-12-09 |
| TWO / SOL | meteora | $128.80K | $154.85K | 2026-12-09 |
| TWO / SOL | meteora | $74.08K | $227.54K | 2026-12-11 |
| TWO / USDC | meteora-dlmm-pro | $7.75K | $27.76K | 2026-12-14 |
| TWO / SOL | meteora | $2.05K | $19.52K | 2026-12-15 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (12/12 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Spot price (USD) = `$0.002377` (raw: `0.002376995431`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T03:58:15+00:00`)
- **[F02]** Fully diluted valuation (FDV) = `$2.28M` (raw: `2279373.27710782`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T03:58:15+00:00`)
- **[F03]** Verified market cap (USD) = `$2.28M` (raw: `2279373.51754356`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T03:58:15+00:00`)
- **[F04]** 24h DEX volume (USD) = `$1.05M` (raw: `1046043.07132019`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T03:58:15+00:00`)
- **[F05]** Single-sided token reserve across pools = `$116.00K` (raw: `116001.83413650676`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump` (as of `2026-12-19T03:58:15+00:00`)
- **[F06]** GeckoTerminal (GT) score = `86.5/100` (raw: `86.5`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-19T03:58:16+00:00`)
- **[F07]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-19T03:58:16+00:00`)
- **[F08]** Total onchain holders = `12,654` (raw: `12654`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-19T03:58:16+00:00`)
- **[F09]** Top 10 holders share (all wallet types) = `18.68%` (raw: `18.6775`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/info` (as of `2026-12-19T03:58:16+00:00`)
- **[F10]** Top 5 pools combined liquidity = `$360.58K` (raw: `360576.65`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-19T03:58:16+00:00`)
- **[F11]** Primary pool liquidity (pumpswap) = `$147.90K` (raw: `147898.57`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-19T03:58:16+00:00`)
- **[F12]** Primary pool 24h price change = `+7.07%` (raw: `7.07`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` (as of `2026-12-19T03:58:16+00:00`)
- **[F13]** Primary pool 24h buy transaction share = `54.2% (3,948 buys / 3,336 sells)` (raw: `54.2`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-19T03:58:16+00:00`)
- **[F14]** Primary pool age = `9.7 days` (raw: `231.8`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-19T03:58:16+00:00`)
- **[F15]** 24h Volume / Top-5 Liquidity ratio = `2.90x` (raw: `2.9`) — `Calculated from F10 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-19T03:58:15+00:00`)
- **[F16]** Top 10 holders combined share = `18.68%` (raw: `18.68`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-19T03:58:16+00:00`)
- **[F17]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `18.68%` (raw: `18.68`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-19T03:58:16+00:00`)
- **[F18]** 11-day high price = `$0.006098` (raw: `0.006098022035657781`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(candle.high)` (as of `2026-12-19T03:58:16+00:00`)
- **[F19]** 11-day low price = `$0.000015` (raw: `1.5371392481481765e-05`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `min(candle.low)` (as of `2026-12-19T03:58:16+00:00`)
- **[F20]** Drawdown from 11-day high = `-61.12%` (raw: `-61.12`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-19T03:58:16+00:00`)
- **[F21]** Peak-to-median daily volume ratio (lumpiness) = `2.02x` (raw: `2.02`) — `GET /onchain/networks/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump/ohlcv/day` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-19T03:58:16+00:00`)
- **[F22]** Matched CoinGecko AI insights = `0` (raw: `0`) — `GET /insights?coin_id=twostrangers` (as of `2026-12-19T03:58:15+00:00`)
- **[F23]** Matched CoinGecko news articles = `0` (raw: `0`) — `GET /news?coin_id=twostrangers` (as of `2026-12-19T03:58:15+00:00`)
- **[F24]** On-chain token program standard = `SPL Token-2022` (raw: `SPL Token-2022`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:58:17+00:00`)
- **[F25]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:58:17+00:00`)
- **[F26]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-19T03:58:17+00:00`)
- **[F27]** Jupiter executable price for $1,000 USDC buy (okx) = `$0.002400` (raw: `0.0024`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-19T03:58:17+00:00`)
- **[F28]** Jupiter quote vs CoinGecko spot price gap = `+0.96%` (raw: `0.96`) — `Calculated from F27 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-19T03:58:17+00:00`)
- **[F29]** Jupiter reported price impact ($1,000 buy) = `-0.0112%` (raw: `-0.0112`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-19T03:58:17+00:00`)

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
