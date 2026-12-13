# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-13T11:48:41+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `deterministic-fallback (verifier-rejected-llm)` | **Grounding Audit:** `DETERMINISTIC GROUNDED TEMPLATE (100% code-generated)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap/USDC-So11111111111111111111111111111111111111112)

## Bottom line
**Solana (SOL / WSOL) (SOL)** on Solana currently trades at $57.9243 [F07] with $1.69B [F08] in 24h DEX volume across $14.62M [F14] of top-pool liquidity. Dana's deterministic risk engine scores this token **0/100 (LOW) [RISK]** (Execution Guard: **ALLOW**) with 8/8 data arms active. Top 10 untagged wallets hold 59.38% [F21] of supply.

## Market, Liquidity & Holder Analysis
- **Market:** WSOL onchain Spot price (USD): **$57.9243** [F07]; WSOL onchain 24h DEX volume (USD): **$1.69B** [F08]; WSOL onchain Single-sided token reserve across pools: **$15.66B** [F09].
- **Liquidity & Pools:** Top 4 pools combined liquidity: **$14.62M** [F14]; Primary pool liquidity (orca): **$14.16M** [F15]; Primary pool 24h price change: **-0.67%** [F16]; Primary pool 24h buy transaction share: **49.8% (25,636 buys / 25,885 sells)** [F17]; Primary pool age: **226.5 days** [F18]; 24h Volume / Top-5 Liquidity ratio: **115.44x** [F19].
- **Holders:** Top 10 holders combined share: **59.38%** [F20]; Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets): **59.38%** [F21].
- **30-Day Price & Volume Behavior:** 30-day Native SOL high close: **$78.2566** [F22]; 30-day Native SOL low close: **$56.5745** [F23]; Drawdown from 30-day high: **-27.04%** [F24]; Peak-to-median daily volume ratio (lumpiness): **3.17x** [F25].
- **Solana On-Chain Security & Jupiter Quote:** On-chain token program standard: **SPL Token** [F28]; On-chain mintAuthority status: **Revoked (null)** [F29]; On-chain freezeAuthority status: **Revoked (null)** [F30]; Jupiter executable price for $1,000 USDC buy (metis): **$57.5348** [F31]; Jupiter quote vs CoinGecko spot price gap: **+0.01%** [F32]; Jupiter reported price impact ($1,000 buy): **-0.0004%** [F33].

## Context & Recent Signals
- **CoinGecko AI Insight [I01]:** Swiss Bank EFG Completes First Tokenized Trades on Solana — Swiss private bank EFG completed its first live tokenized trades on Solana. This was done with SBI Digital Markets and Fireblocks, testing two financial products.
- **CoinGecko AI Insight [I02]:** Hylo Offers Bounty After $9.86M Solana Exploit — Hylo reported a $9.86 million Solana exploit where an attacker manipulated hyloSOL pricing. The protocol offers a 10% bounty for fund recovery, requesting 90% back within 48 hours.
- **CoinGecko AI Insight [I03]:** Jaredfromsubway.eth Increases Solana Holdings — Jaredfromsubway.eth acquired 100,000 SOL, valued at approximately $5.44 million. This purchase increased their total Solana holdings to 300,000 SOL.
- **News [N01] (Lookonchain):** Accretion回应Hylo遭攻击事件：此前审计已发现相关漏洞，但错误评估其风险等级
- **News [N02] (Coindoo):** Crypto 2027 Outlook: 7 Chains Named for a 100x Tokenization Boom
- **News [N03] (Blockonomi):** Swiss EFG Bank Completes First Live Tokenized Trades on Solana

## Risks and Unknowns
- Filtered 16 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$57.5300** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$34.20B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$36.79B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$1.71B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **594.33M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.39%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$57.9243** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.69B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$15.66B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,926,685** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.38%** | Direct API |
| `[F14]` | liquidity | Top 4 pools combined liquidity | **$14.62M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.16M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-0.67%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **49.8% (25,636 buys / 25,885 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **226.5 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **115.44x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.38%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.38%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$78.2566** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$56.5745** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-27.04%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.17x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$57.5348** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.01%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0004%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $14,618,464 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.38% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5435.8h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 115.44x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.01% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.16M | $39.26M | 2026-05-01 |
| CURSE / SOL | pumpswap | $185.19K | $16.39M | 2026-12-13 |
| GTAVI / SOL | pumpswap | $177.70K | $15.43M | 2026-12-13 |
| SOL / USDC | humidifi | $92.17K | $14.31M | 2026-05-01 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier FAILED attempt 1 (2 issue(s)):
-   -> UNGROUNDED_NUMBER: Line 11: number '$100M' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
-   -> UNGROUNDED_NUMBER: Line 11: number '$1k' has no [Fxx], [Ixx], [Nxx], or [RISK] citation.
- Repair warning: gemini:gemini-3.6-flash -> The read operation timed out
- Repair attempt 2 still had 2 issue(s); activating deterministic fallback:
-   -> VALUE_MISMATCH: Line 11: claimed '$100M', does not match cited source(s): [RISK]=0/100.
-   -> VALUE_MISMATCH: Line 11: claimed '$1k', does not match cited source(s): [RISK]=0/100.

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$57.5300` (raw: `57.53`) — `GET /coins/solana` (as of `2026-12-13T11:48:41+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$34.20B` (raw: `34203172734.0`) — `GET /coins/solana` (as of `2026-12-13T11:48:41+00:00`)
- **[F03]** Native SOL FDV (USD) = `$36.79B` (raw: `36785284715.0`) — `GET /coins/solana` (as of `2026-12-13T11:48:41+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$1.71B` (raw: `1710327665.0`) — `GET /coins/solana` (as of `2026-12-13T11:48:41+00:00`)
- **[F05]** Native SOL circulating supply = `594.33M SOL` (raw: `594326964.79`) — `GET /coins/solana` (as of `2026-12-13T11:48:41+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.39%` (raw: `-80.39`) — `GET /coins/solana` (as of `2026-12-13T11:48:41+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$57.9243` (raw: `57.9242708961`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-13T11:48:42+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.69B` (raw: `1687625883.50858`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-13T11:48:42+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$15.66B` (raw: `15660618780.179619`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-13T11:48:42+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-13T11:48:42+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-13T11:48:42+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,926,685` (raw: `3926685`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-13T11:48:42+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.38%` (raw: `59.3832`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-13T11:48:42+00:00`)
- **[F14]** Top 4 pools combined liquidity = `$14.62M` (raw: `14618464.42`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 4 pools)` (as of `2026-12-13T11:48:42+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.16M` (raw: `14163411.2`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-13T11:48:42+00:00`)
- **[F16]** Primary pool 24h price change = `-0.67%` (raw: `-0.67`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-13T11:48:42+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `49.8% (25,636 buys / 25,885 sells)` (raw: `49.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-13T11:48:42+00:00`)
- **[F18]** Primary pool age = `226.5 days` (raw: `5435.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-13T11:48:42+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `115.44x` (raw: `115.44`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-13T11:48:41+00:00`)
- **[F20]** Top 10 holders combined share = `59.38%` (raw: `59.38`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-13T11:48:42+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.38%` (raw: `59.38`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-13T11:48:42+00:00`)
- **[F22]** 30-day Native SOL high close = `$78.2566` (raw: `78.25655860058717`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-13T11:48:42+00:00`)
- **[F23]** 30-day Native SOL low close = `$56.5745` (raw: `56.5745236876818`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-13T11:48:42+00:00`)
- **[F24]** Drawdown from 30-day high = `-27.04%` (raw: `-27.04`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-13T11:48:42+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.17x` (raw: `3.17`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-13T11:48:42+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-13T11:48:41+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-13T11:48:41+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:48:43+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:48:43+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-13T11:48:43+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$57.5348` (raw: `57.534807`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-13T11:48:43+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.01%` (raw: `0.01`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-13T11:48:43+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0004%` (raw: `-0.0004`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-13T11:48:43+00:00`)
- **[I01]** CoinGecko AI Insight: Swiss Bank EFG Completes First Tokenized Trades on Solana (posted `2026-12-13T08:56:14.904138Z`)
- **[I02]** CoinGecko AI Insight: Hylo Offers Bounty After $9.86M Solana Exploit (posted `2026-12-13T07:55:52.123597Z`)
- **[I03]** CoinGecko AI Insight: Jaredfromsubway.eth Increases Solana Holdings (posted `2026-12-12T23:55:49.429982Z`)
- **[I04]** CoinGecko AI Insight: Large Solana Transfer to Coinbase Institutional (posted `2026-12-12T23:55:49.409196Z`)
- **[I05]** CoinGecko AI Insight: Solana's Transaction Speed Trails Internet Computer by 4% (posted `2026-12-12T19:55:52.102768Z`)
- **[N01]** News (Lookonchain): Accretion回应Hylo遭攻击事件：此前审计已发现相关漏洞，但错误评估其风险等级 — https://lookonchain.com/feeds/85612
- **[N02]** News (Coindoo): Crypto 2027 Outlook: 7 Chains Named for a 100x Tokenization Boom — https://coindoo.com/crypto-2027-outlook-7-chains-named-for-a-100x-tokenization-boom/
- **[N03]** News (Blockonomi): Swiss EFG Bank Completes First Live Tokenized Trades on Solana — https://blockonomi.com/swiss-efg-bank-completes-first-live-tokenized-trades-on-solana/
- **[N04]** News (Coin Muhendisi): Is Altcoin Season Starting? Chart Hits 2-Year High — https://coinmuhendisi.com/blog/altcoin-sezonu-basliyor-mu-grafik-2-yilin-zirvesinde/
- **[N05]** News (Crypto.news): Swiss banking giant EFG completes first live tokenized trades on Solana with SBI and Fireblocks — https://crypto.news/efg-bank-first-tokenized-trades-solana-sbi-fireblocks/

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
