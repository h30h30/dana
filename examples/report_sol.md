# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-12T13:45:49+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $57.9737 [F07] with $1.93B [F08] in 24h DEX volume across $14.83M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.54% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$57.9737** [F07]; WSOL onchain 24h DEX volume (USD): **$1.93B** [F08]; WSOL onchain Single-sided token reserve across pools: **$15.66B** [F09].
- **Liquidity & Pools:** Top 5 pools combined liquidity: **$14.83M** [F14]; Primary pool liquidity (orca): **$14.21M** [F15]; Primary pool 24h price change: **+1.36%** [F16]; Primary pool 24h buy transaction share: **47.2% (30,846 buys / 34,508 sells)** [F17]; Primary pool age: **225.6 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **130.42x** [F19].
- **Holders:** Top 10 holders combined share: **59.54%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.54%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$81.6391** [F22]; 30-day Native SOL low close: **$56.5745** [F23]; Drawdown from 30-day high: **-29.82%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.15x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$57.9647** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.11%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0004%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Solana Activates SIMD-0433 for Automatic Account Resizing on Mainnet — Solana activated SIMD-0433 on mainnet, enabling automatic program account resizing during upgrades. This feature refunds excess rent when accounts shrink, removing the need for manual expansion.
- **CoinGecko AI Insight [I02]:** Solana-Tracked ETFs See Significant Inflows — US spot crypto ETFs, including those tracking Solana, recorded $527 million in combined net inflows for the week ending Dec. 11.
- **CoinGecko AI Insight [I03]:** Solana DeFi Protocol Hylo Suffers $5.19M Exploit — Solana-based Hylo protocol experienced a Dec. 11 exploit, burning 9.86 million hyUSD and netting attackers an estimated $5.19 million. Hylo offers a 10% bounty.
- **News [N01] (Blockonomi):** Hylo Exploit Triggers 10% Bounty After 9.86M hyUSD Pool Loss
- **News [N02] (Lookonchain):** Solana Mainnet activates SIMD-0433, introducing automatic account scaling and rent refund mechanisms.
- **News [N03] (Crypto Briefing):** Solana activates SIMD-0433 on mainnet, letting programs resize automatically

## Risks and Unknowns
- Filtered 15 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$57.9000** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$34.41B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$37.01B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$3.16B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **594.24M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.26%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$57.9737** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.93B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$15.66B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,924,245** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.54%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$14.83M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.21M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **+1.36%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **47.2% (30,846 buys / 34,508 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **225.6 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **130.42x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.54%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.54%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$81.6391** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$56.5745** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-29.82%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.15x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$57.9647** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.11%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0004%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $14,829,446 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.54% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5413.8h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 130.42x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.11% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.21M | $53.72M | 2026-05-01 |
| PREDICT / SOL | pumpswap | $170.33K | $40.89M | 2026-12-11 |
| SirCat / SOL | pumpswap | $190.11K | $16.76M | 2026-12-12 |
| BEAT / SOL | pumpswap | $162.71K | $14.76M | 2026-12-12 |
| SOL / USDC | humidifi | $92.59K | $13.80M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 12: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 12: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair attempt 2 still had 1 issue(s); activating deterministic fallback:
-   -> MISSING_SECTIONS: Draft is missing required section heading(s): ## context & recent signals, ## risks and unknowns.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$57.9000` (raw: `57.9`) — `GET /coins/solana` (as of `2026-12-12T13:45:49+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$34.41B` (raw: `34411184402.0`) — `GET /coins/solana` (as of `2026-12-12T13:45:49+00:00`)
- **[F03]** Native SOL FDV (USD) = `$37.01B` (raw: `37011173752.0`) — `GET /coins/solana` (as of `2026-12-12T13:45:49+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$3.16B` (raw: `3161727128.0`) — `GET /coins/solana` (as of `2026-12-12T13:45:49+00:00`)
- **[F05]** Native SOL circulating supply = `594.24M SOL` (raw: `594235719.89`) — `GET /coins/solana` (as of `2026-12-12T13:45:49+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.26%` (raw: `-80.26`) — `GET /coins/solana` (as of `2026-12-12T13:45:49+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$57.9737` (raw: `57.9736812003`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-12T13:45:49+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.93B` (raw: `1934103554.11225`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-12T13:45:49+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$15.66B` (raw: `15664224145.553259`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-12T13:45:49+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-12T13:45:49+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-12T13:45:49+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,924,245` (raw: `3924245`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-12T13:45:49+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.54%` (raw: `59.539`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-12T13:45:49+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$14.83M` (raw: `14829446.35`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-12T13:45:49+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.21M` (raw: `14213702.53`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-12T13:45:49+00:00`)
- **[F16]** Primary pool 24h price change = `+1.36%` (raw: `1.36`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-12T13:45:49+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `47.2% (30,846 buys / 34,508 sells)` (raw: `47.2`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-12T13:45:49+00:00`)
- **[F18]** Primary pool age = `225.6 days` (raw: `5413.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-12T13:45:49+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `130.42x` (raw: `130.42`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-12T13:45:49+00:00`)
- **[F20]** Top 10 holders combined share = `59.54%` (raw: `59.54`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-12T13:45:49+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.54%` (raw: `59.54`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-12T13:45:49+00:00`)
- **[F22]** 30-day Native SOL high close = `$81.6391` (raw: `81.63905511698457`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-12T13:45:49+00:00`)
- **[F23]** 30-day Native SOL low close = `$56.5745` (raw: `56.5745236876818`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-12T13:45:49+00:00`)
- **[F24]** Drawdown from 30-day high = `-29.82%` (raw: `-29.82`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-12T13:45:49+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.15x` (raw: `3.15`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-12T13:45:49+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-12T13:45:49+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-12T13:45:49+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-12T13:45:50+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-12T13:45:50+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-12T13:45:50+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$57.9647` (raw: `57.964663`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-12T13:45:50+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.11%` (raw: `0.11`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-12T13:45:50+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0004%` (raw: `-0.0004`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-12T13:45:50+00:00`)
- **[I01]** CoinGecko AI Insight: Solana Activates SIMD-0433 for Automatic Account Resizing on Mainnet (posted `2026-12-12T12:56:27.893947Z`)
- **[I02]** CoinGecko AI Insight: Solana-Tracked ETFs See Significant Inflows (posted `2026-12-12T06:56:19.629757Z`)
- **[I03]** CoinGecko AI Insight: Solana DeFi Protocol Hylo Suffers $5.19M Exploit (posted `2026-12-12T06:56:19.596496Z`)
- **[I04]** CoinGecko AI Insight: Hylo Suspected of $5.22M Flash-Loan Exploit Involving 91,255 SOL (posted `2026-12-12T01:56:19.793950Z`)
- **[I05]** CoinGecko AI Insight: Solana Usage Grows for WSOP Paradise Buy-ins (posted `2026-12-11T19:57:37.592833Z`)
- **[N01]** News (Blockonomi): Hylo Exploit Triggers 10% Bounty After 9.86M hyUSD Pool Loss — https://blockonomi.com/hylo-exploit-triggers-10-bounty-after-9-86m-hyusd-pool-loss/
- **[N02]** News (Lookonchain): Solana Mainnet activates SIMD-0433, introducing automatic account scaling and rent refund mechanisms. — https://lookonchain.com/feeds/85524
- **[N03]** News (Crypto Briefing): Solana activates SIMD-0433 on mainnet, letting programs resize automatically — https://cryptobriefing.com/solana-activates-simd-0433-program-resizing/
- **[N04]** News (PANews (EN)): Solana activates SIMD-0433 on mainnet, enabling automatic account resizing during program upgrades with excess rent refunded — https://www.panewslab.com/en/articles/01a26a42-7f36-7750-b04e-ec31b07b7a43
- **[N05]** News (Coin Muhendisi): Grayscale Reveals: This Sector Could Grow 100-Fold! — https://coinmuhendisi.com/blog/grayscale-acikladi-bu-sektor-100-kat-buyuyebilir/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
