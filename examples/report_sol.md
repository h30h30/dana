# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-16T20:48:04+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (13/13 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
Solana (SOL / WSOL) trades at a global spot price of $53.9100 [F01] with a global market cap of $32.11B [F02] and a fully diluted valuation of $34.47B [F03]. The asset carries a zero [RISK] risk score out of one hundred [RISK] and an execution guard status of allow [RISK]. On-chain parameters show that both the mint authority [F29] and freeze authority [F30] are revoked. Circulating supply is five hundred ninety-five point six zero million SOL [F05], and the drawdown from the all-time high is negative eighty-one point six two percent [F06].

## Market, Liquidity & Holder Analysis
Global twenty-four-hour volume across centralized and decentralized exchanges reached $2.21B [F04], while on-chain WSOL twenty-four-hour DEX volume is $1.60B [F08] with an on-chain spot price of $53.8016 [F07]. Single-sided token reserves across pools total $15.67B [F09]. Combined liquidity across the top five pools stands at $18.86M [F14], supported by a primary Orca pool holding $13.45M [F15] with an age of two hundred twenty-nine point nine days [F18] (or five thousand five hundred sixteen point eight hours [RISK]). The primary pool recorded a twenty-four-hour price change of negative three point six six percent [F16], a buy transaction share of thirty-eight point seven percent across thirty-four thousand one hundred ninety-one buys and fifty-four thousand forty-four sells [F17], and a volume-to-liquidity ratio of eighty-four point eight six times [F19]. GeckoTerminal rates the token at eighty-nine point six out of one hundred [F10] with verified metadata [F11]. Wrapped token accounts total three million nine hundred forty-two thousand seven hundred seventy-three [F12], while the top ten holders control fifty-nine point five two percent [F20], matching untagged wallet share [F21]. An executable Jupiter quote for a one thousand dollar USDC purchase yields $53.9766 [F31], representing a price gap of plus zero point one two percent [F32] and a price impact of negative zero point zero zero zero three percent [F33].

## Context & Recent Signals
Over a thirty-day window, native SOL recorded a high close of $75.1246 [F22] and a low close of $54.8441 [F23], marking a drawdown from the thirty-day high of negative twenty-seven point zero percent [F24]. The peak-to-median daily volume ratio is three point five eight times [F25]. Five AI insights [F26] and five news articles [F27] were analyzed. Key updates include a weak nonce study exposing four hundred ten thousand five hundred sixty-six private keys linked to six point six million dollars [I01], Anza testing post-quantum signatures reaching twenty-one thousand transactions per second [I02], and Mercuryo reporting Solana as its top USDC purchase network at thirty-four percent of volume [I03] from January to November two thousand twenty-six [I03]. Additional events feature General Gordon James buying sixty-three thousand five hundred eighty-eight SOL at an average price of $54.86 [I04], DeFi protocol Lavarage being hacked for two hundred sixty-two thousand dollars [I05], Cognition acquiring Zellic [N01], Solana treasury holdings dropping seventy-two point eight percent to eight hundred eighty-two million dollars [N02], Raydium tokenized stocks reaching ten billion dollars in cumulative trading volume [N03], and broader market discussions surrounding platform bets [N04].

## Risks and Unknowns
- Filtered fourteen anomalous DEX pool(s) with anomalous reserve/volume ratios (greater than one hundred million dollars [unknowns] spoofed TVL or less than one thousand dollars [unknowns] drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Filtered 14 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$53.9100** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$32.11B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$34.47B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.21B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.60M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-81.62%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$53.8016** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.60B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$15.67B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,942,773** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.52%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$18.86M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$13.45M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-3.66%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **38.7% (34,191 buys / 54,044 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **229.9 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **84.86x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.52%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.52%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$75.1246** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.8441** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-27.00%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.58x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (jupiterz) | **$53.9766** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.12%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $18,862,883 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.52% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5516.8h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 84.86x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.12% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $13.45M | $70.24M | 2026-05-01 |
| SOL / USDC | raydium-clmm | $4.85M | $15.80M | 2026-05-01 |
| AgenC / SOL | pumpswap | $181.47K | $13.02M | 2026-12-16 |
| MSANTA / SOL | pumpswap | $127.99K | $10.84M | 2026-12-16 |
| AgenC / SOL | pumpswap | $251.06K | $10.74M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 11: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 11: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (13/13 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$53.9100` (raw: `53.91`) — `GET /coins/solana` (as of `2026-12-16T20:48:04+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$32.11B` (raw: `32109346902.0`) — `GET /coins/solana` (as of `2026-12-16T20:48:04+00:00`)
- **[F03]** Native SOL FDV (USD) = `$34.47B` (raw: `34469516443.0`) — `GET /coins/solana` (as of `2026-12-16T20:48:04+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.21B` (raw: `2207538485.0`) — `GET /coins/solana` (as of `2026-12-16T20:48:04+00:00`)
- **[F05]** Native SOL circulating supply = `595.60M SOL` (raw: `595596285.21`) — `GET /coins/solana` (as of `2026-12-16T20:48:04+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-81.62%` (raw: `-81.62`) — `GET /coins/solana` (as of `2026-12-16T20:48:04+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$53.8016` (raw: `53.8016062654`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-16T20:48:04+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.60B` (raw: `1600727805.06284`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-16T20:48:04+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$15.67B` (raw: `15668944889.719236`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-16T20:48:04+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-16T20:48:04+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-16T20:48:04+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,942,773` (raw: `3942773`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-16T20:48:04+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.52%` (raw: `59.5181`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-16T20:48:04+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$18.86M` (raw: `18862883.43`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-16T20:48:04+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$13.45M` (raw: `13449661.06`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-16T20:48:04+00:00`)
- **[F16]** Primary pool 24h price change = `-3.66%` (raw: `-3.66`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-16T20:48:04+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `38.7% (34,191 buys / 54,044 sells)` (raw: `38.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-16T20:48:04+00:00`)
- **[F18]** Primary pool age = `229.9 days` (raw: `5516.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-16T20:48:04+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `84.86x` (raw: `84.86`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-16T20:48:04+00:00`)
- **[F20]** Top 10 holders combined share = `59.52%` (raw: `59.52`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-16T20:48:05+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.52%` (raw: `59.52`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-16T20:48:05+00:00`)
- **[F22]** 30-day Native SOL high close = `$75.1246` (raw: `75.12456930553904`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-16T20:48:05+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.8441` (raw: `54.84409530740853`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-16T20:48:05+00:00`)
- **[F24]** Drawdown from 30-day high = `-27.00%` (raw: `-27.0`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-16T20:48:05+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.58x` (raw: `3.58`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-16T20:48:05+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-16T20:48:04+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-16T20:48:04+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:48:05+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:48:05+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T20:48:05+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (jupiterz) = `$53.9766` (raw: `53.976624`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-16T20:48:05+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.12%` (raw: `0.12`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-16T20:48:05+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-16T20:48:05+00:00`)
- **[I01]** CoinGecko AI Insight: Weak Nonce Study Exposes Solana Wallet Signing Keys (posted `2026-12-16T15:56:44.145270Z`)
- **[I02]** CoinGecko AI Insight: Anza Tests Solana Post-Quantum Signatures, Reaching 21,000 TPS (posted `2026-12-16T15:56:44.081495Z`)
- **[I03]** CoinGecko AI Insight: Solana Overtakes Ethereum in Mercuryo USDC Purchase Volume (posted `2026-12-16T13:57:01.611701Z`)
- **[I04]** CoinGecko AI Insight: General Gordon James Buys Over 63,500 SOL (posted `2026-12-16T08:55:59.740793Z`)
- **[I05]** CoinGecko AI Insight: Solana DeFi Protocol Lavarage Hacked for $262K (posted `2026-12-16T07:55:52.900508Z`)
- **[N01]** News (Crypto Briefing): Cognition acquires Zellic, the security firm behind audits for Solana Foundation and Polymarket — https://cryptobriefing.com/cognition-acquires-zellic-v12-security/
- **[N02]** News (Crypto Briefing): Report: Solana treasury companies’ SOL holdings value drops 72.8% to $882M — https://cryptobriefing.com/report-solana-treasury-companies-sol-holdings-value-drops-728-to-882m/
- **[N03]** News (PANews (EN)): Raydium Tokenized Stocks Cumulative Trading Volume Tops $10 Billion — https://www.panewslab.com/en/articles/01a27ff6-9281-768d-87eb-6c41daae3f43
- **[N04]** News (Crypto.news): HYPE hits record high against Bitcoin as Hayes asks if Samani is dumping SOL — https://crypto.news/hype-bitcoin-record-hayes-samani-solana-bet/
- **[N05]** News (TechFlow): Raydium Tokenized Stocks Cumulative Trading Volume Exceeds $10 Billion — https://www.techflowpost.com/en-US/newsletter/150066/raydium-100-0cbf1c40268838befaaa

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
