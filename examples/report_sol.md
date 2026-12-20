# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-20T16:52:01+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (27/27 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
Dana evaluation classifies Solana (SOL / WSOL) [meta] with a risk score of zero out of one hundred [RISK], achieving a LOW [RISK] risk level and ALLOW [RISK] execution guard status. Native SOL spot price trades at $59.8300 [F01] with a global market cap of $35.65B [F02] and fully diluted valuation of $38.27B [F03]. Twenty-four-hour global volume across CEX and DEX venues reaches $1.84B [F04], while circulating supply stands at 595.91M SOL [F05] and drawdown from its all-time high sits at -79.60% [F06]. On-chain authority checks confirm that both mintAuthority [F29] and freezeAuthority [F30] are revoked (null). No warning or block rules were triggered during evaluation [RISK].

## Market, Liquidity & Holder Analysis
WSOL on-chain spot price trades at $59.7037 [F07] with twenty-four-hour DEX volume of $1.56B [F08] and single-sided token reserves across pools totaling $4.16B [F09]. GeckoTerminal records a score of 94.8 out of 100 [F10] with verified metadata [F11]. Wrapped SOL token accounts number three million nine hundred fifty-eight thousand five hundred twenty-four [F12]. Combined liquidity across the top five pools equals $25.30M [F14], led by the primary Orca pool holding $15.07M [F15] in liquidity, a twenty-four-hour price change of -0.40% [F16], a primary pool age of two hundred thirty-three point seven days [F18], and a buy transaction share of forty-seven point one percent from thirty-one thousand seven29 buys against thirty-five thousand five hundred sixty-eight sells [F17]. The aggregate twenty-four-hour volume to top-five liquidity ratio is sixty-one point five five times [F19]. Top ten holders control sixty-point one five percent [F20] of supply, which consists entirely of untagged wallets when excluding zero labeled CEX, LP, or vault wallets [F21]. Thirty-day pricing shows a high close of $72.4762 [F22] and a low close of $54.1654 [F23], driving a drawdown of -16.86% from the thirty-day high [F24]. Daily volume lumpiness measured by the peak-to-median daily volume ratio is three point four seven times [F25]. Executable Jupiter pricing for a one thousand dollar USDC buy evaluates to $60.0323 [F31] with a price gap of plus zero point three four percent against spot [F32] and a reported price impact of zero point zero zero zero six percent [F33]. Five matched AI insights [F26] and five news articles [F27] are recorded.

## Context & Recent Signals
Recent AI insights and news report that Solana (SOL) crossed the sixty-dollar threshold, trading between $60.01 [I04] and $60.02 [I01] with twenty-four-hour changes ranging from a gain of 3.62% [I04] to a decrease of 0.63% [I01], alongside TechFlow tracking a twenty-four-hour decline of 0.39% [N01]. In fundamental developments, Solana opened a public testnet on Edgenet for post-quantum signing using ML-DSA-44 signatures and eight-kilobyte transactions, targeting mainnet release in February 2027 [I03, I05]. Conversely, ecosystem headwinds include Solana's tokenized stock market share dropping from eighty-six percent to twenty-two percent over a single year as BNB Chain captured market leadership [I02, N05]. Institutional coverage notes that BlackRock is evaluating XRP and Solana exchange-traded funds driven by client demand [N02], while broader markets prepare for macroeconomic events during Christmas week [N03].

## Risks and Unknowns
Evaluated risk metrics passed all thresholds: top-five pool liquidity exceeds the two hundred fifty thousand dollar minimum at $25,301,786 [RISK], WSOL holder concentration of sixty-point one five percent reflects DEX liquidity vaults rather than native L1 distribution [RISK], the primary pool age of five thousand six hundred eight point nine hours easily clears the seventy-two-hour warning limit [RISK], the aggregate WSOL volume-to-liquidity ratio of sixty-one point five five times is exempt as a native quote asset [RISK], the GeckoTerminal score of 94.8 stays above fifty [RISK], token mint and freeze authorities are revoked [RISK], and Jupiter price divergence of plus zero point three four percent with zero percent impact remains below the one point five percent ceiling [RISK]. 

The following coverage gaps and data filters were logged in unknowns:
- Filtered fifteen anomalous DEX pool(s) with anomalous reserve/volume ratios (greater than one hundred million dollars spoofed TVL or less than one thousand dollars drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Filtered 15 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$59.8300** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$35.65B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$38.27B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$1.84B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.91M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.60%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$59.7037** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.56B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.16B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **94.8/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,958,524** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **60.15%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$25.30M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$15.07M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-0.40%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **47.1% (31,729 buys / 35,568 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **233.7 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **61.55x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **60.15%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **60.15%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-16.86%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.47x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$60.0323** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.34%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **0.0006%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $25,301,786 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 60.15% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5608.9h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 61.55x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 94.8 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.34% (impact 0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $15.07M | $62.55M | 2026-05-01 |
| SOL / USDC | raydium-clmm | $5.31M | $12.84M | 2026-05-01 |
| SOL / USDC | meteora | $2.30M | $12.13M | 2026-05-01 |
| jellyjelly / SOL | raydium | $2.53M | $11.30M | 2026-05-01 |
| SOL / USDC | humidifi | $94.32K | $10.92M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (27/27 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$59.8300` (raw: `59.83`) — `GET /coins/solana` (as of `2026-12-20T16:52:01+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$35.65B` (raw: `35651713509.0`) — `GET /coins/solana` (as of `2026-12-20T16:52:01+00:00`)
- **[F03]** Native SOL FDV (USD) = `$38.27B` (raw: `38266351804.0`) — `GET /coins/solana` (as of `2026-12-20T16:52:01+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$1.84B` (raw: `1836621637.0`) — `GET /coins/solana` (as of `2026-12-20T16:52:01+00:00`)
- **[F05]** Native SOL circulating supply = `595.91M SOL` (raw: `595913409.34`) — `GET /coins/solana` (as of `2026-12-20T16:52:01+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.60%` (raw: `-79.6`) — `GET /coins/solana` (as of `2026-12-20T16:52:01+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$59.7037` (raw: `59.703668384`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-20T16:52:01+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.56B` (raw: `1557206744.98144`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-20T16:52:01+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.16B` (raw: `4163686983.0234103`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-20T16:52:01+00:00`)
- **[F10]** GeckoTerminal (GT) score = `94.8/100` (raw: `94.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-20T16:52:01+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-20T16:52:01+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,958,524` (raw: `3958524`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-20T16:52:01+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `60.15%` (raw: `60.1485`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-20T16:52:01+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$25.30M` (raw: `25301785.88`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-20T16:52:02+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$15.07M` (raw: `15069146.69`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-20T16:52:02+00:00`)
- **[F16]** Primary pool 24h price change = `-0.40%` (raw: `-0.4`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-20T16:52:02+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `47.1% (31,729 buys / 35,568 sells)` (raw: `47.1`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-20T16:52:02+00:00`)
- **[F18]** Primary pool age = `233.7 days` (raw: `5608.9`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-20T16:52:02+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `61.55x` (raw: `61.55`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-20T16:52:01+00:00`)
- **[F20]** Top 10 holders combined share = `60.15%` (raw: `60.15`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-20T16:52:02+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `60.15%` (raw: `60.15`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-20T16:52:02+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-20T16:52:02+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-20T16:52:02+00:00`)
- **[F24]** Drawdown from 30-day high = `-16.86%` (raw: `-16.86`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-20T16:52:02+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.47x` (raw: `3.47`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-20T16:52:02+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-20T16:52:01+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-20T16:52:01+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T16:52:02+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T16:52:02+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-20T16:52:02+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$60.0323` (raw: `60.032311`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-20T16:52:03+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.34%` (raw: `0.34`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-20T16:52:03+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `0.0006%` (raw: `0.0006`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-20T16:52:03+00:00`)
- **[I01]** CoinGecko AI Insight: Solana (SOL) Price Surpasses $60 Mark (posted `2026-12-20T12:56:03.696358Z`)
- **[I02]** CoinGecko AI Insight: Solana's Tokenized Stock Market Share Plunges (posted `2026-12-20T08:56:02.001244Z`)
- **[I03]** CoinGecko AI Insight: Solana Launches Public Testnet for Post-Quantum Signing (posted `2026-12-20T00:55:50.774951Z`)
- **[I04]** CoinGecko AI Insight: SOL surpasses $60, SOL rises 3.6% (posted `2026-12-20T00:55:50.748715Z`)
- **[I05]** CoinGecko AI Insight: Solana Successfully Tests Post-Quantum Transaction Signing on Edgenet (posted `2026-12-19T16:55:37.950737Z`)
- **[N01]** News (TechFlow): SOL breaks above $60, down 0.39% over 24 hours — https://www.techflowpost.com/en-US/newsletter/150616/sol-60-24-0-39
- **[N02]** News (COINTURK NEWS): BlackRock evaluates XRP and Solana ETFs, cites client demand — https://en.coin-turk.com/blackrock-evaluates-xrp-and-solana-etfs-cites-client-demand/?utm_source=rss&utm_medium=rss&utm_campaign=blackrock-evaluates-xrp-and-solana-etfs-cites-client-demand
- **[N03]** News (CoinGape): Top Major Macro Events That Could Shake the Crypto Market This Christmas Week — https://coingape.com/markets/top-major-macro-events-that-could-shake-the-crypto-market-this-christmas-week/
- **[N04]** News (TechFlow): SOL breaks through $60, down 0.63% over 24 hours — https://www.techflowpost.com/en-US/newsletter/150594/sol-60-24-0-63
- **[N05]** News (Cointribune): Tokenized Stocks: Solana’s Market Share Plunges From 86% to 22% in One Year — https://www.cointribune.com/en/tokenized-stocks-solanas-market-share-plunges-from-86-to-22-in-one-year/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
