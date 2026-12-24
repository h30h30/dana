# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-24T04:57:46+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (39/39 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
Solana (SOL / WSOL) [meta] holds a low-risk evaluation score of zero out of one hundred [RISK] with an execution guard status of allow [RISK]. The native spot price trades at $59.1000 [F01] with a global market capitalization of $35.25B [F02] and fully diluted valuation of $37.81B [F03]. Dual-asset coverage applies here: native SOL functions as the L1 gas and staking asset, whereas WSOL acts as the one-to-one SPL token wrapper utilized across Solana decentralized exchange pools [meta]. On-chain authority checks confirm that both mint and freeze authorities are revoked [RISK]. 

## Market, Liquidity & Holder Analysis
Native SOL records a circulating supply of 596.53M SOL [F05] and a twenty-four-hour global volume across centralized and decentralized exchanges of $2.76B [F04]. The asset is currently down -79.85% [F06] from its all-time high. On-chain WSOL spot pricing registers at $59.1579 [F07] alongside a twenty-four-hour decentralized exchange volume of $1.88B [F08] and a single-sided token reserve across pools reaching $4.16B [F09]. 

GeckoTerminal scores the asset at 89.6 out of one hundred [F10] with verified metadata [F11]. WSOL wrapped token accounts total 3,981,268 [F12]. Combined liquidity in the top five pools is $25.61M [F14], passing the threshold check of greater than or equal to $250,000 [RISK]. The primary Orca liquidity pool accounts for $15.16M [F15] of liquidity with an age of 237.2 days [F18], showing a twenty-four-hour price change of +0.76% [F16] and a buy transaction share of 47.9% based on thirty-nine thousand seven hundred ninety-eight buys versus forty-three thousand three hundred forty-one sells [F17]. 

The twenty-four-hour volume-to-top-five-liquidity ratio is 73.32x [F19]. The top ten token holders control a combined share of 59.26% [F20], representing untagged wallets holding 59.26% [F21], which reflects DEX liquidity vaults rather than native L1 distribution [RISK]. Thirty-day trading metrics show a high close of $72.4762 [F22], a low close of $54.1654 [F23], a drawdown from the thirty-day high of -18.39% [F24], and a peak-to-median daily volume lumpiness ratio of 3.69x [F25]. Executable Jupiter quotes for a one thousand dollar USDC buy yield $59.1055 [F31] with a price gap of +0.01% [F32] and an impact of -0.0001% [F33], maintaining alignment with CoinGecko spot pricing.

## Context & Recent Signals
The ledger logs five matched CoinGecko AI insights [F26] and five news articles [F27]. Key intelligence highlights that Kyle Samani, owner of Forward Industries, transferred 1.459 million SOL valued at $91.39 million to FalconX and Wintermute while withdrawing $48.64 million USDC over a one-month period [I01]. This included an additional transfer of 300,000 SOL valued at approximately $17.92 million to FalconX [I02, N02]. Total dumps by the chairman reached 1.47M SOL valued at $92.45 million since November 18 [N03]. Additionally, FTX moved 250,000 SOL to Wintermute [N04]. 

On the technical front, a Solana prototype demonstrated a non-batched throughput of 21,000 transactions per second across eight validators [I03]. Solana Privacy Rings added required attested AWS enclave signatures alongside zero-knowledge proofs to guard against BN254 weaknesses [I04]. Network development targets post-quantum asset and consensus security by February 2027, followed by the Anza Quantumglow upgrade and STARK proofs by Q1 2027 [I05]. Legal updates note that a court accepted a lawsuit from Drift users against Circle concerning USDC freeze obligations [N01], while crypto wallet tracker Cielo announced its shutdown [N05].

## Risks and Unknowns
No coverage gaps were logged beyond the explicitly stated system unknowns. The evaluated data carries two explicit data qualifiers: fourteen anomalous decentralized exchange pools with skewed reserve-to-volume ratios were filtered out, and top-holder metrics reflect WSOL protocol custody accounts rather than native L1 validator distributions [unknowns].

### Logged Unknowns & Coverage Boundaries (System Audit)
- Filtered 14 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$59.1000** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$35.25B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$37.81B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.76B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **596.53M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-79.85%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$59.1579** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.88B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.16B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,981,268** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.26%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$25.61M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$15.16M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+0.76%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **47.9% (39,798 buys / 43,341 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **237.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **73.32x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.26%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.26%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-18.39%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.69x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$59.1055** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.01%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0001%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $25,610,262 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.26% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5693.0h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 73.32x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.01% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $15.16M | $61.33M | 2026-05-01 |
| FCR / SOL | pumpswap | $162.63K | $21.39M | 2026-12-23 |
| USOV / SOL | pumpswap | $281.83K | $16.27M | 2026-12-24 |
| SOL / USDC | raydium-clmm | $5.28M | $12.54M | 2026-05-01 |
| ZEC / SOL | orca | $4.73M | $12.27M | 2026-05-09 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (39/39 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$59.1000` (raw: `59.1`) — `GET /coins/solana` (as of `2026-12-24T04:57:46+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$35.25B` (raw: `35253321179.0`) — `GET /coins/solana` (as of `2026-12-24T04:57:46+00:00`)
- **[F03]** Native SOL FDV (USD) = `$37.81B` (raw: `37810466237.0`) — `GET /coins/solana` (as of `2026-12-24T04:57:46+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.76B` (raw: `2762385436.0`) — `GET /coins/solana` (as of `2026-12-24T04:57:46+00:00`)
- **[F05]** Native SOL circulating supply = `596.53M SOL` (raw: `596527652.06`) — `GET /coins/solana` (as of `2026-12-24T04:57:46+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-79.85%` (raw: `-79.85`) — `GET /coins/solana` (as of `2026-12-24T04:57:46+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$59.1579` (raw: `59.1578550756`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-24T04:57:47+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.88B` (raw: `1877858111.31243`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-24T04:57:47+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.16B` (raw: `4161996116.037892`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-24T04:57:47+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-24T04:57:47+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-24T04:57:47+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,981,268` (raw: `3981268`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-24T04:57:47+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.26%` (raw: `59.2583`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-24T04:57:47+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$25.61M` (raw: `25610262.26`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-24T04:57:47+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$15.16M` (raw: `15157933.81`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-24T04:57:47+00:00`)
- **[F16]** Primary pool 24h price change = `+0.76%` (raw: `0.76`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-24T04:57:47+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `47.9% (39,798 buys / 43,341 sells)` (raw: `47.9`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-24T04:57:47+00:00`)
- **[F18]** Primary pool age = `237.2 days` (raw: `5693.0`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-24T04:57:47+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `73.32x` (raw: `73.32`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-24T04:57:46+00:00`)
- **[F20]** Top 10 holders combined share = `59.26%` (raw: `59.26`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-24T04:57:47+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.26%` (raw: `59.26`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-24T04:57:47+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-24T04:57:47+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-24T04:57:47+00:00`)
- **[F24]** Drawdown from 30-day high = `-18.39%` (raw: `-18.39`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-24T04:57:47+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.69x` (raw: `3.69`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-24T04:57:47+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-24T04:57:46+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-24T04:57:46+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T04:57:47+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T04:57:47+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-24T04:57:47+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$59.1055` (raw: `59.105533`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-24T04:57:48+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.01%` (raw: `0.01`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-24T04:57:48+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0001%` (raw: `-0.0001`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-24T04:57:48+00:00`)
- **[I01]** CoinGecko AI Insight: Owner of Largest SOL Treasury Moves 1.459M SOL (posted `2026-12-24T01:56:37.266746Z`)
- **[I02]** CoinGecko AI Insight: Kyle Samani Transfers 300,000 SOL to FalconX (posted `2026-12-24T01:56:37.243706Z`)
- **[I03]** CoinGecko AI Insight: Solana Prototype Reaches 21,000 TPS (posted `2026-12-23T18:55:56.730948Z`)
- **[I04]** CoinGecko AI Insight: Solana Privacy Rings Enhances Private Transfer Security (posted `2026-12-23T18:55:56.708949Z`)
- **[I05]** CoinGecko AI Insight: Solana Targets Post-Quantum Security Milestones for 2027 (posted `2026-12-23T18:55:56.682307Z`)
- **[N01]** News (PANews (EN)): Court Accepts Drift Users' Lawsuit Against Circle; Dispute Centers on USDC Freeze Obligation — https://www.panewslab.com/en/articles/01a2a613-68fd-740b-b5ad-deee065fdb23
- **[N02]** News (Lookonchain): An affiliated wallet of Forward Industries' chairman has transferred another 300,000 SOL to a trading platform, valued at approximately $17.92 million. — https://lookonchain.com/feeds/87431
- **[N03]** News (Lookonchain): Forward Industries Chairman Kyle Samani dumps another 300K $SOL ($17.92M), totaling 1.47M $SOL ($92.45M) since Nov 18 — https://lookonchain.com/feeds/87432
- **[N04]** News (Altcoin Buzz): FTX Moves 250,000 SOL to Wintermute Weeks After Binance Transfer — https://www.altcoinbuzz.io/ftx-solana-wintermute-binance-transfer
- **[N05]** News (BeInCrypto): Crypto Wallet Tracker Cielo Joins 2026's Growing Shutdown List — https://beincrypto.com/cielo-shut-down-crypto-wallet-tracker/?utm_source=coingecko&utm_medium=syndication

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
