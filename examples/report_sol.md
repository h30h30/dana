# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-17T17:40:29+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (32/32 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
Solana (SOL / WSOL) [meta] is trading at a global spot price of $58.1900 [F01] with a global market cap of $34.66B [F02] and a fully diluted valuation of $37.21B [F03]. The asset exhibits a risk score of zero [risk_card] out of one hundred, resulting in a LOW risk level [risk_card] and an execution guard status of ALLOW [risk_card]. On-chain security parameters show that both the mintAuthority [F29] and freezeAuthority [F30] are revoked (null) [F29], [F30]. Jupiter executable pricing for a one thousand dollar USDC buy sits at $58.2106 [F31], representing a tight price gap of +0.04% [F32] relative to CoinGecko spot with a negligible price impact of -0.0009% [F33].

## Market, Liquidity & Holder Analysis
Global twenty-four hour volume across CEX and DEX venues reaches $2.28B [F04], while on-chain WSOL twenty-four hour DEX volume records $1.62B [F08]. The asset trades at an on-chain spot price of $57.1276 [F07] with single-sided token reserves across pools totaling $4.84B [F09]. GeckoTerminal awards the token a score of 89.6/100 [F10] alongside verified metadata status [F11]. Combined liquidity across the top four pools stands at $24.59M [F14], anchored by the primary Orca pool holding $14.17M [F15] in liquidity, an age of 230.7 days [F18], and a twenty-four hour price increase of +8.99% [F16]. Primary pool transaction activity over twenty-four hours displays a buy share of thirty-nine point three percent [F17], derived from 30,697 buys versus 47,444 sells [F17]. The twenty-four hour volume to top-five liquidity ratio is 66.08x [F19]. Across token distribution metrics, WSOL wrapped token accounts total 3,946,984 [F12], while the top ten holders combined share accounts for 59.69% [F13], [F20], [F21]. Over a thirty-day window, native SOL reached a high close of $75.1246 [F22] and a low close of $54.1654 [F23], resulting in a drawdown from the thirty-day high of -27.90% [F24] and an overall all-time high drawdown of -80.16% [F06]. Daily volume lumpiness, measured by the peak-to-median daily volume ratio, registers at 3.47x [F25], while circulating supply is recorded at 595.65M SOL [F05].

## Context & Recent Signals
Ecosystem developments feature five matched CoinGecko AI insights [F26] and five news articles [F27]. Key updates include Solana powering a multi-bank U.S. dollar payment network via CFX and Utila processing over one billion dollars in deposits and withdrawals alongside three billion dollars in on-chain transactions [I01]. Solana has also advanced its post-quantum finality target roadmap to February 2027 [N01], [N02], [N04], [N05], with quantum-resistant votes planned for a Q1 upgrade [I02]. In trading activity, Solana led meme-market trading volume with eighty-three million dollars over twenty-four hours, marking a 56.3% increase out of one hundred thirty-six million total market volume [I03]. Network economics hit new milestones as average transaction fees dropped to $0.00188, allowing one dollar to cover 530 transactions [I04]. Concurrently, institutional headwinds persisted as five Solana treasury firms experienced a 72.8% decrease in combined SOL holdings value from an October peak despite accumulating 21.8% more SOL [I05], matching broader media narratives concerning historic losses [N03].

## Risks and Unknowns
No coverage gaps were logged beyond the explicitly stated system unknowns. The recognized unknowns are: Filtered sixteen anomalous DEX pool(s) with anomalous reserve/volume ratios (greater than one hundred million dollars spoofed TVL or less than one thousand dollars drained liquidity); Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Filtered 16 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$58.1900** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$34.66B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$37.21B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.28B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.65M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.16%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$57.1276** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.62B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.84B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,946,984** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.69%** | Direct API |
| `[F14]` | liquidity | Top 4 pools combined liquidity | **$24.59M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.17M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+8.99%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **39.3% (30,697 buys / 47,444 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **230.7 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **66.08x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.69%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.69%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$75.1246** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-27.90%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.47x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$58.2106** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.04%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0009%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $24,589,388 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.69% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5537.7h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 66.08x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.04% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.17M | $63.47M | 2026-05-01 |
| SOL / USDC | raydium-clmm | $5.22M | $14.93M | 2026-05-01 |
| SOL / USDC | meteora | $2.22M | $9.89M | 2026-05-01 |
| WETH / SOL | orca | $2.99M | $8.53M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (32/32 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$58.1900` (raw: `58.19`) — `GET /coins/solana` (as of `2026-12-17T17:40:29+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$34.66B` (raw: `34662840692.0`) — `GET /coins/solana` (as of `2026-12-17T17:40:29+00:00`)
- **[F03]** Native SOL FDV (USD) = `$37.21B` (raw: `37210703112.0`) — `GET /coins/solana` (as of `2026-12-17T17:40:29+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.28B` (raw: `2277639251.0`) — `GET /coins/solana` (as of `2026-12-17T17:40:29+00:00`)
- **[F05]** Native SOL circulating supply = `595.65M SOL` (raw: `595652493.31`) — `GET /coins/solana` (as of `2026-12-17T17:40:29+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.16%` (raw: `-80.16`) — `GET /coins/solana` (as of `2026-12-17T17:40:29+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$57.1276` (raw: `57.127581801`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-17T17:40:29+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.62B` (raw: `1624788203.06236`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-17T17:40:29+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.84B` (raw: `4835036948.942152`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-17T17:40:29+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-17T17:40:30+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-17T17:40:30+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,946,984` (raw: `3946984`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-17T17:40:30+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.69%` (raw: `59.6879`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-17T17:40:30+00:00`)
- **[F14]** Top 4 pools combined liquidity = `$24.59M` (raw: `24589387.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 4 pools)` (as of `2026-12-17T17:40:30+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.17M` (raw: `14165974.84`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-17T17:40:30+00:00`)
- **[F16]** Primary pool 24h price change = `+8.99%` (raw: `8.99`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-17T17:40:30+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `39.3% (30,697 buys / 47,444 sells)` (raw: `39.3`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-17T17:40:30+00:00`)
- **[F18]** Primary pool age = `230.7 days` (raw: `5537.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-17T17:40:30+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `66.08x` (raw: `66.08`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-17T17:40:29+00:00`)
- **[F20]** Top 10 holders combined share = `59.69%` (raw: `59.69`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-17T17:40:30+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.69%` (raw: `59.69`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-17T17:40:30+00:00`)
- **[F22]** 30-day Native SOL high close = `$75.1246` (raw: `75.12456930553904`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-17T17:40:30+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-17T17:40:30+00:00`)
- **[F24]** Drawdown from 30-day high = `-27.90%` (raw: `-27.9`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-17T17:40:30+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.47x` (raw: `3.47`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-17T17:40:30+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-17T17:40:29+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-17T17:40:29+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T17:40:31+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T17:40:31+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T17:40:31+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$58.2106` (raw: `58.210596`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-17T17:40:31+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.04%` (raw: `0.04`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-17T17:40:31+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0009%` (raw: `-0.0009`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-17T17:40:31+00:00`)
- **[I01]** CoinGecko AI Insight: Solana Powers Multi-Bank USD Payment Network (posted `2026-12-17T12:56:03.387335Z`)
- **[I02]** CoinGecko AI Insight: Solana Plans Quantum-Resistant Finality Upgrade in Q1 (posted `2026-12-17T11:56:16.156432Z`)
- **[I03]** CoinGecko AI Insight: Solana Dominates Meme-Market Trading Volume (posted `2026-12-17T06:56:29.421212Z`)
- **[I04]** CoinGecko AI Insight: Solana Transaction Fees Reach Record Lows (posted `2026-12-17T06:56:29.395340Z`)
- **[I05]** CoinGecko AI Insight: Solana Treasury Firms' SOL Holdings Value Drops Significantly (posted `2026-12-17T06:56:29.372404Z`)
- **[N01]** News (The Defiant): Solana Moves Post-Quantum Finality Target to February — https://thedefiant.io/news/blockchains/solana-moves-post-quantum-finality-target-to-february
- **[N02]** News (Lookonchain): Solana accelerates its post-quantum roadmap, bringing forward its asset and consensus security upgrades to February 2027. — https://lookonchain.com/feeds/86479
- **[N03]** News (AMBCrypto): Solana’s worst year yet? SOL faces historic losses despite growing institutional interest — https://ambcrypto.com/solanas-worst-year-yet-sol-faces-historic-losses-despite-growing-institutional-interest/
- **[N04]** News (PANews (EN)): Solana: Post-Quantum Upgrade to Launch in February 2027, One Month Ahead of Previous Guidance — https://www.panewslab.com/en/articles/01a284ea-025b-76f2-93b6-7af4b1e7e80a
- **[N05]** News (Tree News): SOL: Solana Accelerates Post-Quantum to February, Including Consensus — https://solana.com/news/solana-accelerates-post-quantum-roadmap-to-february-including-consensus

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
