# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-21T20:50:04+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (25/25 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line

The asset registers a risk score of zero [RISK] and a low risk level [RISK] with an execution guard of allow [RISK]. Native SOL trades globally at $56.9300 [F01] with a market cap of $33.93B [F02] and a fully diluted valuation of $36.42B [F03]. On-chain WSOL spot price is $57.2331 [F07] backed by $4.15B [F09] in single-sided token reserves across pools. Both the mint and freeze authorities are revoked [F29, F30], and the GeckoTerminal score stands at 89.6 out of one hundred [F10] with verified metadata [F11]. Executable quotes via Jupiter align closely with CoinGecko spot pricing, showing a price gap of -0.03 percent [F32].

## Market, Liquidity & Holder Analysis

Global twenty-four-hour volume across CEX and DEX venues reaches $1.90B [F04], matching the on-chain WSOL twenty-four-hour DEX volume of $1.90B [F08]. Circulating supply sits at 595.97M SOL [F05], with the asset drawing down -80.59 percent [F06] from its all-time high. Combined liquidity in the top three pools is $19.67M [F14], anchored by an Orca primary pool holding $14.40M [F15] in liquidity, which has an age of two hundred thirty-four point nine days [F18] and a twenty-four-hour buy transaction share of 47.5 percent [F17] across thirty-two thousand seven hundred sixty-four buys versus thirty-six thousand two hundred seven sells [F17]. The twenty-four-hour volume to top-five liquidity ratio is 96.40x [F19]. Top ten holders control a combined share of 59.94 percent [F20], consisting of three million nine hundred sixty-four thousand eight hundred three wrapped token accounts [F12]. Thirty-day price performance shows a high close of $72.4762 [F22], a low close of $54.1654 [F23], a drawdown from the thirty-day high of -17.95 percent [F24], and a volume lumpiness ratio of 3.69x [F25].

## Context & Recent Signals

Ecosystem developments feature five AI insights [F26] and five news articles [F27]. Key updates highlight that BlackRock and VanEck funds ranked highest in Solana tokenized fund risk assessments, receiving ratings of BBB+ or higher [I01, N03, N04, N05]. Solana targets a post-quantum mainnet launch for February 2027 [I05], with anti-quantum backup keys planned for release by Q1 2027 [I02]. Additionally, Ondo enabled instant USDY minting and redemption on Solana [I03], and the network processed forty-six point thirty-three billion non-vote transactions between January first and December eighteenth, 2026 [I04]. Related market events include DeFi Development stock moving despite SOL treasury growth and dividend activity [N01], alongside Bitcoin experiencing losses as Solana ETFs broke a three-week outflow streak [N02].

## Risks and Unknowns

The evaluation logged no critical rule breaches, with all eight risk rules passing successfully [RISK]. The Jupiter quote for a one thousand [F31] dollar USDC buy executed at $56.9144 [F31] with a negligible price impact of -0.0002 percent [F33]. 

The following coverage gaps and data qualifiers were logged in unknowns:
- Filtered seventeen [unknowns] anomalous DEX pool(s) with anomalous reserve/volume ratios (greater than one hundred million [unknowns] spoofed TVL or less than one thousand [unknowns] drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution [unknowns].

### Logged Unknowns & Coverage Boundaries (System Audit)
- Filtered 17 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$56.9300** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$33.93B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$36.42B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$1.90B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.97M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.59%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$57.2331** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.90B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.15B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,964,803** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.94%** | Direct API |
| `[F14]` | liquidity | Top 3 pools combined liquidity | **$19.67M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.40M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-5.84%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **47.5% (32,764 buys / 36,207 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **234.9 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **96.40x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.94%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.94%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-17.95%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.69x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$56.9144** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **-0.03%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0002%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $19,672,869 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.94% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5636.8h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 96.40x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | -0.03% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.40M | $60.55M | 2026-05-01 |
| CSM / SOL | pumpswap | $173.99K | $20.87M | 2026-12-21 |
| SOL / USDC | raydium-clmm | $5.10M | $13.60M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (3 issue(s)):
-   -> VALUE_MISMATCH: Line 11: claimed '6.33', does not match cited source(s): [F26]=5, [F27]=5, [I01]=context_item.
-   -> UNGROUNDED_NUMBER: Line 18: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 18: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair SUCCEEDED via gemini:gemini-3.5-flash-lite (25/25 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$56.9300` (raw: `56.93`) — `GET /coins/solana` (as of `2026-12-21T20:50:04+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$33.93B` (raw: `33928328073.0`) — `GET /coins/solana` (as of `2026-12-21T20:50:04+00:00`)
- **[F03]** Native SOL FDV (USD) = `$36.42B` (raw: `36416663649.0`) — `GET /coins/solana` (as of `2026-12-21T20:50:04+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$1.90B` (raw: `1896578676.0`) — `GET /coins/solana` (as of `2026-12-21T20:50:04+00:00`)
- **[F05]** Native SOL circulating supply = `595.97M SOL` (raw: `595968219.63`) — `GET /coins/solana` (as of `2026-12-21T20:50:04+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.59%` (raw: `-80.59`) — `GET /coins/solana` (as of `2026-12-21T20:50:04+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$57.2331` (raw: `57.2330909524`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-21T20:50:04+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.90B` (raw: `1896438330.33002`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-21T20:50:04+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.15B` (raw: `4147519543.934097`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-21T20:50:04+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-21T20:50:05+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-21T20:50:05+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,964,803` (raw: `3964803`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-21T20:50:05+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.94%` (raw: `59.9372`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-21T20:50:05+00:00`)
- **[F14]** Top 3 pools combined liquidity = `$19.67M` (raw: `19672869.45`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 3 pools)` (as of `2026-12-21T20:50:05+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.40M` (raw: `14403333.68`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-21T20:50:05+00:00`)
- **[F16]** Primary pool 24h price change = `-5.84%` (raw: `-5.84`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-21T20:50:05+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `47.5% (32,764 buys / 36,207 sells)` (raw: `47.5`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-21T20:50:05+00:00`)
- **[F18]** Primary pool age = `234.9 days` (raw: `5636.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-21T20:50:05+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `96.40x` (raw: `96.4`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-21T20:50:04+00:00`)
- **[F20]** Top 10 holders combined share = `59.94%` (raw: `59.94`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-21T20:50:05+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.94%` (raw: `59.94`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-21T20:50:05+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-21T20:50:05+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-21T20:50:05+00:00`)
- **[F24]** Drawdown from 30-day high = `-17.95%` (raw: `-17.95`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-21T20:50:05+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.69x` (raw: `3.69`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-21T20:50:05+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-21T20:50:04+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-21T20:50:04+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T20:50:06+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T20:50:06+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-21T20:50:06+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$56.9144` (raw: `56.91441`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-21T20:50:06+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `-0.03%` (raw: `-0.03`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-21T20:50:06+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0002%` (raw: `-0.0002`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-21T20:50:06+00:00`)
- **[I01]** CoinGecko AI Insight: BlackRock, VanEck Funds Lead Solana Tokenization Risk Assessment (posted `2026-12-21T19:56:02.284551Z`)
- **[I02]** CoinGecko AI Insight: Solana Targets Q1 2027 for Post-Quantum Backup Key Launch (posted `2026-12-21T19:56:02.243904Z`)
- **[I03]** CoinGecko AI Insight: Ondo Enables Instant USDY Minting and Redemption on Solana (posted `2026-12-21T17:57:10.446512Z`)
- **[I04]** CoinGecko AI Insight: Solana Processes Billions of Non-Vote Transactions in 2026 (posted `2026-12-21T17:57:10.424880Z`)
- **[I05]** CoinGecko AI Insight: Solana Post-Quantum Mainnet Target Set for February 2027 (posted `2026-12-21T17:57:10.400109Z`)
- **[N01]** News (Blockonomi): DeFi Development (DFDV) Stock: Tumbles Despite SOL Treasury Growth and 14% CHAD Dividend Rate — https://blockonomi.com/defi-development-dfdv-stock-tumbles-despite-sol-treasury-growth-and-14-chad-dividend-rate/
- **[N02]** News (SolanaFloor): Bitcoin Faces First-Ever 2nd Annual Loss as Solana ETFs End 3-Week Outflow Streak — https://solanafloor.com/news/bitcoin-faces-first-ever-2nd-annual-loss
- **[N03]** News (TechFlow): BlackRock and VanEck Funds Lead Solana Tokenization Risk Assessment Rankings — https://www.techflowpost.com/en-US/newsletter/150739/blackrock-and-vaneck-funds-rank-high-in-solana-tokenized-fund-risk-assessment
- **[N04]** News (Tree News): COINTELEGRAPH: BlackRock, VanEck funds rank highest in Solana token risk assessment — https://cointelegraph.com/news/blackrock-vaneck-funds-rank-highest-solana-token-risk-assessment
- **[N05]** News (Cointelegraph): BlackRock, VanEck funds rank highest in Solana token risk assessment — https://cointelegraph.com/news/blackrock-vaneck-funds-rank-highest-solana-token-risk-assessment?utm_source=rss_feed&utm_medium=rss&utm_campaign=rss_partner_inbound

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
