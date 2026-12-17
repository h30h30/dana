# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-17T04:44:38+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $55.4372 [F07] with $1.64B [F08] in 24h DEX volume across $21.64M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.58% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$55.4372** [F07]; WSOL onchain 24h DEX volume (USD): **$1.64B** [F08]; WSOL onchain Single-sided token reserve across pools: **$15.69B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$21.64M** [F14]; Primary pool liquidity (orca): **$13.81M** [F15]; Primary pool 24h price change: **-0.70%** [F16]; Primary pool 24h buy transaction share: **39.3% (33,483 buys / 51,779 sells)** [F17]; Primary pool age: **230.2 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **76.00x** [F19].
- **Holders:** Top 10 holders combined share: **59.58%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.58%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$75.1246** [F22]; 30-day Native SOL low close: **$54.1654** [F23]; Drawdown from 30-day high: **-27.90%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.47x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$55.5644** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.03%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0003%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Western Union Integrates Solana Stablecoin for Transfers — Western Union USDPT enables Stablecard users in over 30 countries to receive transfers as a Solana stablecoin, replacing traditional cash pickup.
- **CoinGecko AI Insight [I02]:** Ledger Atom to Support Solana Mobile Seeker Apps — Ledger Atom will provide support for over 1,800 Solana Mobile Seeker applications. This expands the ecosystem for Solana mobile users.
- **CoinGecko AI Insight [I03]:** Solana ETFs Experience Net Outflows in December — Solana ETFs reported $12.6 million in net outflows so far in December. This included $8.8 million in inflows on other trading days.
- **News [N01] (PANews (EN)):** Total Value of SOL Holdings at Five Solana Treasury Companies Falls 72.8% From Peak, While Holdings Rise 21.8%
- **News [N02] (Benzinga):** Bitcoin, Dogecoin Inch Up, While Ethereum, XRP Slip: Whales Loading Up on BTC Again, Says Popular Analyst
- **News [N03] (Lookonchain):** Solana developers propose a post-quantum finality verification scheme, planning to add a second verification mechanism for Alpenglow consensus.

## Risks and Unknowns
- Filtered 15 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$55.5500** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$33.09B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$35.52B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.14B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.60M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-81.06%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$55.4372** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.64B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$15.69B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,944,525** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.58%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$21.64M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$13.81M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-0.70%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **39.3% (33,483 buys / 51,779 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **230.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **76.00x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.58%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.58%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$75.1246** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-27.90%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.47x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$55.5644** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.03%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $21,638,246 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.58% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5524.7h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 76.00x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.03% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $13.81M | $66.71M | 2026-05-01 |
| Optimus / SOL | pumpswap | $187.73K | $18.26M | 2026-12-17 |
| SOL / USDC | raydium-clmm | $5.12M | $15.40M | 2026-05-01 |
| AgenC / SOL | pumpswap | $245.41K | $11.90M | 2026-05-01 |
| SOL / USDC | meteora | $2.28M | $10.67M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (4 issue(s)):
-   -> VALUE_MISMATCH: Line 5: claimed '$15.69B', does not match cited source(s): [F14]=$21.64M, [RISK]=0/100, [RISK]=0/100.
-   -> VALUE_MISMATCH: Line 11: claimed '2.0', does not match cited source(s): [RISK]=0/100.
-   -> UNGROUNDED_NUMBER: Line 12: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 12: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 3 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 2: claimed '2.0', does not match cited source(s): [RISK]=0/100.
-   -> UNGROUNDED_NUMBER: Line 12: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 12: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$55.5500` (raw: `55.55`) — `GET /coins/solana` (as of `2026-12-17T04:44:38+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$33.09B` (raw: `33087500449.0`) — `GET /coins/solana` (as of `2026-12-17T04:44:38+00:00`)
- **[F03]** Native SOL FDV (USD) = `$35.52B` (raw: `35519490996.0`) — `GET /coins/solana` (as of `2026-12-17T04:44:38+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.14B` (raw: `2136985649.0`) — `GET /coins/solana` (as of `2026-12-17T04:44:38+00:00`)
- **[F05]** Native SOL circulating supply = `595.60M SOL` (raw: `595597472.17`) — `GET /coins/solana` (as of `2026-12-17T04:44:38+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-81.06%` (raw: `-81.06`) — `GET /coins/solana` (as of `2026-12-17T04:44:38+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$55.4372` (raw: `55.4372425141`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-17T04:44:39+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.64B` (raw: `1644591174.15323`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-17T04:44:39+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$15.69B` (raw: `15691540366.351545`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-17T04:44:39+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-17T04:44:39+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-17T04:44:39+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,944,525` (raw: `3944525`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-17T04:44:39+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.58%` (raw: `59.5765`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-17T04:44:39+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$21.64M` (raw: `21638245.83`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-17T04:44:39+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$13.81M` (raw: `13809060.46`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-17T04:44:39+00:00`)
- **[F16]** Primary pool 24h price change = `-0.70%` (raw: `-0.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-17T04:44:39+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `39.3% (33,483 buys / 51,779 sells)` (raw: `39.3`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-17T04:44:39+00:00`)
- **[F18]** Primary pool age = `230.2 days` (raw: `5524.7`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-17T04:44:39+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `76.00x` (raw: `76.0`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-17T04:44:38+00:00`)
- **[F20]** Top 10 holders combined share = `59.58%` (raw: `59.58`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-17T04:44:39+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.58%` (raw: `59.58`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-17T04:44:39+00:00`)
- **[F22]** 30-day Native SOL high close = `$75.1246` (raw: `75.12456930553904`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-17T04:44:39+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-17T04:44:39+00:00`)
- **[F24]** Drawdown from 30-day high = `-27.90%` (raw: `-27.9`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-17T04:44:39+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.47x` (raw: `3.47`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-17T04:44:39+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-17T04:44:38+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-17T04:44:38+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:44:39+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:44:39+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-17T04:44:39+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$55.5644` (raw: `55.564422`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-17T04:44:40+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.03%` (raw: `0.03`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-17T04:44:40+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-17T04:44:40+00:00`)
- **[I01]** CoinGecko AI Insight: Western Union Integrates Solana Stablecoin for Transfers (posted `2026-12-17T00:55:55.124654Z`)
- **[I02]** CoinGecko AI Insight: Ledger Atom to Support Solana Mobile Seeker Apps (posted `2026-12-17T00:55:55.101014Z`)
- **[I03]** CoinGecko AI Insight: Solana ETFs Experience Net Outflows in December (posted `2026-12-17T00:55:55.080218Z`)
- **[I04]** CoinGecko AI Insight: Solana Accelerates Quantum-Resistant Roadmap, Proposes Finality Method (posted `2026-12-16T23:55:45.430924Z`)
- **[I05]** CoinGecko AI Insight: Weak Nonce Study Exposes Solana Wallet Signing Keys (posted `2026-12-16T15:56:44.145270Z`)
- **[N01]** News (PANews (EN)): Total Value of SOL Holdings at Five Solana Treasury Companies Falls 72.8% From Peak, While Holdings Rise 21.8% — https://www.panewslab.com/en/articles/01a281ea-dd2a-7595-8337-7f6ca97502f4
- **[N02]** News (Benzinga): Bitcoin, Dogecoin Inch Up, While Ethereum, XRP Slip: Whales Loading Up on BTC Again, Says Popular Analyst — https://www.benzinga.com/crypto/cryptocurrency/26/12/64234897/bitcoin-ethereum-xrp-dogecoin-crypto-market-10?utm_source=coingecko&utm_campaign=partner_feed&utm_medium=referral
- **[N03]** News (Lookonchain): Solana developers propose a post-quantum finality verification scheme, planning to add a second verification mechanism for Alpenglow consensus. — https://lookonchain.com/feeds/86289
- **[N04]** News (Lookonchain): Arthur Hayes: HYPE will outperform SOL by the end of 2026, and calls for suggestions on charitable donations — https://lookonchain.com/feeds/86291
- **[N05]** News (TechFlow): Arthur Hayes: HYPE Will Outperform SOL by the End of the Year — https://www.techflowpost.com/en-US/newsletter/150103/arthur-hayes-hype-sol-1c19ab5e5a53c8982667

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
