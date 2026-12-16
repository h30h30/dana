# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-16T05:35:32+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $55.7462 [F07] with $1.54B [F08] in 24h DEX volume across $21.43M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 60.14% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$55.7462** [F07]; WSOL onchain 24h DEX volume (USD): **$1.54B** [F08]; WSOL onchain Single-sided token reserve across pools: **$15.63B** [F09].
- **Liquidity & Pools:** Top 4 pools combined liquidity: **$21.43M** [F14]; Primary pool liquidity (orca): **$13.85M** [F15]; Primary pool 24h price change: **+1.38%** [F16]; Primary pool 24h buy transaction share: **44.4% (33,062 buys / 41,339 sells)** [F17]; Primary pool age: **229.2 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **71.71x** [F19].
- **Holders:** Top 10 holders combined share: **60.14%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **60.14%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$75.1246** [F22]; 30-day Native SOL low close: **$54.8441** [F23]; Drawdown from 30-day high: **-27.00%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.50x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$55.9628** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.04%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0003%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Ethereum Gains on Solana in Stablecoin Flows and DEX Volume — Ethereum's net stablecoin supply increased by $1.34B in seven days, while Solana's fell by $288.1M. Ethereum also leads Solana in average daily DEX volume since September 2024.
- **CoinGecko AI Insight [I02]:** Solana Led DEX Volume in Tokenized Anthropic Stock Last Week — Solana handled 52% of DEX volume for tokenized Anthropic stock last week. This volume exceeded all other networks combined.
- **CoinGecko AI Insight [I03]:** Whale Buys $3.49 Million of Spot SOL on Hyperliquid — A whale transferred 10.37 million USDC to Hyperliquid, purchasing 63,600 SOL for approximately $3.49 million. Additional buy orders totaling $2.8 million remained open.
- **News [N01] (Lookonchain):** Stablecoin card spending hit a record $1.48 billion in November, up 157% from January.
- **News [N02] (Lookonchain):** PNUT dropped over 37% in the past 24 hours, with its current market capitalization standing at 13.41 million USD.
- **News [N03] (Lookonchain):** Hyperliquid's November revenue is nearly twice the combined revenue of Ethereum and Solana.

## Risks and Unknowns
- Filtered 16 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$55.9400** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$33.31B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$35.76B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.75B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.54M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.93%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$55.7462** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.54B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$15.63B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,945,064** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **60.14%** | Direct API |
| `[F14]` | liquidity | Top 4 pools combined liquidity | **$21.43M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$13.85M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+1.38%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **44.4% (33,062 buys / 41,339 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **229.2 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **71.71x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **60.14%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **60.14%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$75.1246** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.8441** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-27.00%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.50x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$55.9628** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.04%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $21,434,424 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 60.14% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5501.6h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 71.71x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.04% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $13.85M | $71.52M | 2026-05-01 |
| SOL / USDC | raydium-clmm | $5.01M | $15.83M | 2026-05-01 |
| SOL / USDC | meteora | $2.39M | $14.12M | 2026-05-01 |
| TENEO / SOL | pumpswap | $181.01K | $9.21M | 2026-12-16 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (1 issue(s)):
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## risks and unknowns.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 8 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 8: claimed '10.37M', does not match cited source(s): [F26]=5, [F27]=5, [I01]=context_item.
-   -> VALUE_MISMATCH: Line 8: claimed '$3.49M', does not match cited source(s): [F26]=5, [F27]=5, [I01]=context_item.
-   -> VALUE_MISMATCH: Line 8: claimed '$2.8M', does not match cited source(s): [F26]=5, [F27]=5, [I01]=context_item.
-   -> VALUE_MISMATCH: Line 8: claimed '$12.98B', does not match cited source(s): [F26]=5, [F27]=5, [I01]=context_item.
-   -> VALUE_MISMATCH: Line 8: claimed '$17.3B', does not match cited source(s): [F26]=5, [F27]=5, [I01]=context_item.
-   -> ... and 3 more issue(s) omitted for brevity.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$55.9400` (raw: `55.94`) — `GET /coins/solana` (as of `2026-12-16T05:35:32+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$33.31B` (raw: `33309327339.0`) — `GET /coins/solana` (as of `2026-12-16T05:35:32+00:00`)
- **[F03]** Native SOL FDV (USD) = `$35.76B` (raw: `35757620519.0`) — `GET /coins/solana` (as of `2026-12-16T05:35:32+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.75B` (raw: `2749615666.0`) — `GET /coins/solana` (as of `2026-12-16T05:35:32+00:00`)
- **[F05]** Native SOL circulating supply = `595.54M SOL` (raw: `595541243.65`) — `GET /coins/solana` (as of `2026-12-16T05:35:32+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.93%` (raw: `-80.93`) — `GET /coins/solana` (as of `2026-12-16T05:35:32+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$55.7462` (raw: `55.7462369426`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-16T05:35:32+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.54B` (raw: `1537043054.92032`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-16T05:35:32+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$15.63B` (raw: `15633707728.497013`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-16T05:35:32+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-16T05:35:32+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-16T05:35:32+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,945,064` (raw: `3945064`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-16T05:35:32+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `60.14%` (raw: `60.1391`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-16T05:35:32+00:00`)
- **[F14]** Top 4 pools combined liquidity = `$21.43M` (raw: `21434424.03`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 4 pools)` (as of `2026-12-16T05:35:32+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$13.85M` (raw: `13851149.79`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-16T05:35:32+00:00`)
- **[F16]** Primary pool 24h price change = `+1.38%` (raw: `1.38`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-16T05:35:32+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `44.4% (33,062 buys / 41,339 sells)` (raw: `44.4`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-16T05:35:32+00:00`)
- **[F18]** Primary pool age = `229.2 days` (raw: `5501.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-16T05:35:32+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `71.71x` (raw: `71.71`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-16T05:35:32+00:00`)
- **[F20]** Top 10 holders combined share = `60.14%` (raw: `60.14`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-16T05:35:32+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `60.14%` (raw: `60.14`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-16T05:35:32+00:00`)
- **[F22]** 30-day Native SOL high close = `$75.1246` (raw: `75.12456930553904`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-16T05:35:32+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.8441` (raw: `54.84409530740853`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-16T05:35:32+00:00`)
- **[F24]** Drawdown from 30-day high = `-27.00%` (raw: `-27.0`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-16T05:35:32+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.50x` (raw: `3.5`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-16T05:35:32+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-16T05:35:32+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-16T05:35:32+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:35:33+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:35:33+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-16T05:35:33+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$55.9628` (raw: `55.962841`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-16T05:35:33+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.04%` (raw: `0.04`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-16T05:35:33+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-16T05:35:33+00:00`)
- **[I01]** CoinGecko AI Insight: Ethereum Gains on Solana in Stablecoin Flows and DEX Volume (posted `2026-12-16T02:56:17.379884Z`)
- **[I02]** CoinGecko AI Insight: Solana Led DEX Volume in Tokenized Anthropic Stock Last Week (posted `2026-12-16T02:56:17.353076Z`)
- **[I03]** CoinGecko AI Insight: Whale Buys $3.49 Million of Spot SOL on Hyperliquid (posted `2026-12-16T02:56:17.326032Z`)
- **[I04]** CoinGecko AI Insight: Kyle Samani-Linked Wallet Unstakes $13.62M SOL After Kamino Debt Repayment (posted `2026-12-16T02:56:17.282856Z`)
- **[I05]** CoinGecko AI Insight: Solana Stablecoin Supply at $12.98 Billion, Below Record (posted `2026-12-15T21:56:45.494196Z`)
- **[N01]** News (Lookonchain): Stablecoin card spending hit a record $1.48 billion in November, up 157% from January. — https://lookonchain.com/feeds/86100
- **[N02]** News (Lookonchain): PNUT dropped over 37% in the past 24 hours, with its current market capitalization standing at 13.41 million USD. — https://lookonchain.com/feeds/86103
- **[N03]** News (Lookonchain): Hyperliquid's November revenue is nearly twice the combined revenue of Ethereum and Solana. — https://lookonchain.com/feeds/86108
- **[N04]** News (BeInCrypto): Retail Crypto Purchases Hit a Three-Month High as Bitcoin Fell 22.6%, New Paybis Data Shows — https://beincrypto.com/retail-crypto-purchase-hit-high-bitcoin-fell-paybis/?utm_source=coingecko&utm_medium=syndication
- **[N05]** News (PANews (EN)): Delphi Digital: Hyperliquid's November Revenue Nearly Twice Ethereum and Solana Combined — https://www.panewslab.com/en/articles/01a27cd8-7986-739a-9cfa-9ce2bae9a73b

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
