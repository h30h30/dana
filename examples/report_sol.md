# Dana Research Memo: Solana (SOL / WSOL) (SOL) on Solana

> **As of:** `2026-12-22T18:46:57+00:00` | **Mint:** `So11111111111111111111111111111111111111112` | **Arms Active:** `8/8` | **Risk:** `0/100 (LOW)` | **Execution Guard:** `ALLOW`  
> **Writer:** `gemini:gemini-3.5-flash-lite` | **Grounding Audit:** `VERIFIED (35/35 numeric claims grounded)` | **Data Attribution:** Powered by [CoinGecko API](https://www.coingecko.com/en/api)

> **PRE-TRADE GUARD: ALLOW** — Live Jupiter quote verified on Solana. [Open Swap on Jupiter](https://jup.ag/swap?sell=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v&buy=So11111111111111111111111111111111111111112)

## Bottom line
Solana (SOL / WSOL) [meta] is trading at a native global spot price of $57.3700 [F01] with a market cap of $34.19B [F02], a fully diluted valuation of $36.69B [F03], and a circulating supply of 595.97M SOL [F05]. The asset carries a low risk score of zero out of one hundred [RISK] with an execution guard status of ALLOW [RISK], backed by robust GeckoTerminal metadata scoring 89.6 out of one hundred [F10]. On-chain parameters show that both the mintAuthority [F29] and freezeAuthority [F30] are revoked. No coverage gaps were logged beyond the explicitly stated unknowns.

## Market, Liquidity & Holder Analysis
Native global trading volume across CEX and DEX platforms reached $2.28B [F04] over the twenty-four-hour window. On-chain WSOL trades at a spot price of $56.9839 [F07] with a corresponding twenty-four-hour DEX volume of $1.84B [F08] and a single-sided token reserve across pools of $4.15B [F09]. Combined top-five pool liquidity stands at $20.38M [F14], anchored by an orca primary pool holding $14.69M [F15] in liquidity, which has been active for 235.8 days [F18] and exhibited a twenty-four-hour price change of -0.10% [F16] alongside a buy transaction share of 46.5% [F17] spanning 34,560 buys versus 39,824 sells [F17]. The twenty-four-hour volume-to-liquidity ratio is 90.39x [F19]. Across token wrapper architecture, there are 3,971,402 [F12] WSOL wrapped token accounts. The top ten holders combined control 59.74% [F20] of supply, matching the untagged concentration share of 59.74% [F21] when excluding zero labeled CEX, LP, or vault wallets [F21]. Over a thirty-day horizon, native SOL recorded a high close of $72.4762 [F22] and a low close of $54.1654 [F23], registering a drawdown of -20.00% [F24] from its thirty-day peak and a peak-to-median daily volume lumpiness ratio of 3.80x [F25]. Relative to all-time highs, the asset sits at a drawdown of -80.44% [F06]. Executable router checks via Jupiter indicate a price of $57.3870 [F31] for a one-thousand-dollar USDC buy on metis with a minimal price impact of -0.0003% [F33], generating a price gap of +0.03% [F32] relative to CoinGecko spot.

## Context & Recent Signals
Ecosystem context is populated by five matched CoinGecko AI insights [F26] and five matched news items [F27]. Key fundamental network developments include the real-estate tokenization platform Stake migrating over two million users across one hundred seventy countries to Solana [I01], and Payward (Kraken's parent company) choosing Solana to initially issue tokens for its xPO private equity platform [I02]. Furthermore, Solana established a record by processing 46.72 billion non-vote transactions in 2026, representing a 40.5% increase year-over-year [I03], while the Solana Foundation partnered with South Korean telecom Stage Five for Web3 mobile services [I05]. Derivative markets reflect strong positioning, with 679 out of 800 Phantom users holding $7.7 million in long SOL positions on Hyperliquid [I04]. Recent news coverage highlights delays of eight leveraged crypto ETFs for assets including Solana to 2027 by Themes ETF Trust [N02], alongside recovery and compensation updates from Lavarage following a platform exploit [N03, N05] and market speculation surrounding Bybit listings [N04].

## Risks and Unknowns
The evaluation logged zero risk points [RISK] across all tested parameters, resulting in a low risk level [RISK] and an ALLOW execution guard [RISK]. All individual rules passed successfully, including liquidity depth [RISK], holder concentration [RISK], pool age [RISK], volume-to-liquidity ratio [RISK], GeckoTerminal scoring [RISK], authority statuses [RISK], and Jupiter routing alignment [RISK]. The documented unknowns and data filters comprise: filtered fifteen anomalous DEX pool(s) with anomalous reserve and volume ratios exceeding one hundred million dollars in spoofed total value locked or under one thousand dollars in drained liquidity; and the top-holders data reflecting Wrapped SOL DEX and protocol custody accounts rather than native L1 validator or wallet supply distribution.

### Logged Unknowns & Coverage Boundaries (System Audit)
- Filtered 15 anomalous DEX pool(s) with anomalous reserve/volume ratios (>$100M spoofed TVL or <$1k drained liquidity).
- Top-holders data reflects Wrapped SOL (WSOL) DEX/protocol custody accounts, not native L1 SOL validator/wallet supply distribution.

## 1. Verified Snapshot (Code-Rendered)

| ID | Arm | Metric | Value | Source Type |
| :--- | :--- | :--- | :--- | :--- |
| `[F01]` | native_sol | Native SOL global spot price (USD) | **$57.3700** | Direct API |
| `[F02]` | native_sol | Native SOL global market cap (USD) | **$34.19B** | Direct API |
| `[F03]` | native_sol | Native SOL FDV (USD) | **$36.69B** | Direct API |
| `[F04]` | native_sol | Native SOL 24h global volume (CEX+DEX) | **$2.28B** | Direct API |
| `[F05]` | native_sol | Native SOL circulating supply | **595.97M SOL** | Direct API |
| `[F06]` | native_sol | Native SOL drawdown from all-time high | **-80.44%** | Direct API |
| `[F07]` | market | WSOL onchain Spot price (USD) | **$56.9839** | Direct API |
| `[F08]` | market | WSOL onchain 24h DEX volume (USD) | **$1.84B** | Direct API |
| `[F09]` | market | WSOL onchain Single-sided token reserve across pools | **$4.15B** | Direct API |
| `[F10]` | metadata | GeckoTerminal (GT) score | **89.6/100** | Direct API |
| `[F11]` | metadata | GT verified metadata | **Yes** | Direct API |
| `[F12]` | metadata | WSOL wrapped token accounts (excludes native SOL wallets) | **3,971,402** | Direct API |
| `[F13]` | metadata | Top 10 holders share (all wallet types) | **59.74%** | Direct API |
| `[F14]` | liquidity | Top 5 pools combined liquidity | **$20.38M** | Calculated |
| `[F15]` | liquidity | Primary pool liquidity (orca) | **$14.69M** | Direct API |
| `[F16]` | liquidity | Primary pool 24h price change | **-0.10%** | Direct API |
| `[F17]` | liquidity | Primary pool 24h buy transaction share | **46.5% (34,560 buys / 39,824 sells)** | Calculated |
| `[F18]` | liquidity | Primary pool age | **235.8 days** | Calculated |
| `[F19]` | liquidity | 24h Volume / Top-5 Liquidity ratio | **90.39x** | Calculated |
| `[F20]` | holders | Top 10 holders combined share | **59.74%** | Calculated |
| `[F21]` | holders | Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) | **59.74%** | Calculated |
| `[F22]` | ohlcv | 30-day Native SOL high close | **$72.4762** | Calculated |
| `[F23]` | ohlcv | 30-day Native SOL low close | **$54.1654** | Calculated |
| `[F24]` | ohlcv | Drawdown from 30-day high | **-20.00%** | Calculated |
| `[F25]` | ohlcv | Peak-to-median daily volume ratio (lumpiness) | **3.80x** | Calculated |
| `[F26]` | context | Matched CoinGecko AI insights | **5** | Direct API |
| `[F27]` | context | Matched CoinGecko news articles | **5** | Direct API |
| `[F28]` | solana | On-chain token program standard | **SPL Token** | Direct API |
| `[F29]` | solana | On-chain mintAuthority status | **Revoked (null)** | Direct API |
| `[F30]` | solana | On-chain freezeAuthority status | **Revoked (null)** | Direct API |
| `[F31]` | solana | Jupiter executable price for $1,000 USDC buy (metis) | **$57.3870** | Calculated |
| `[F32]` | solana | Jupiter quote vs CoinGecko spot price gap | **+0.03%** | Calculated |
| `[F33]` | solana | Jupiter reported price impact ($1,000 buy) | **-0.0003%** | Direct API |

## 2. Rule-Based Risk Card — 0/100 (LOW) | Guard: ALLOW

Ruleset version: `2.0` (defined transparently in `config/risk_rules.yaml`, zero LLM scoring).

| Rule | Status | Actual | Threshold | Points |
| :--- | :---: | :--- | :--- | :---: |
| liquidity_depth | **PASS** | $20,382,139 | >= $250,000 | +0 |
| holder_concentration_wsol | **PASS** | 59.74% (WSOL pools) | Exempt (Native SOL wrapper) | +0 |
| young_top_pool | **PASS** | 5658.8h | < 72.0h | +0 |
| vol_liq_ratio_wsol | **PASS** | 90.39x (all WSOL pools) | Exempt (Native quote asset) | +0 |
| low_gt_score | **PASS** | 89.6 | < 50.0 | +0 |
| active_mint_authority | **PASS** | Revoked | Revoked (null) | +0 |
| active_freeze_authority | **PASS** | Revoked | Revoked (null) | +0 |
| jupiter_price_gap | **PASS** | +0.03% (impact -0.00%) | <= 1.5% | +0 |

## 3. Top Solana Liquidity Pools

| Pool | DEX | Liquidity (USD) | 24h Volume | Created (UTC) |
| :--- | :--- | :---: | :---: | :--- |
| SOL / USDC | orca | $14.69M | $63.06M | 2026-05-01 |
| FIGHT / SOL | pumpswap | $181.34K | $19.39M | 2026-12-22 |
| SOL / USDC | raydium-clmm | $5.14M | $12.91M | 2026-05-01 |
| CSM / SOL | pumpswap | $239.66K | $12.68M | 2026-12-21 |
| SOLC / SOL | pumpswap | $131.53K | $12.51M | 2026-12-21 |

## 4. Agent Execution & Verifier Trace

- Draft 1 generated by gemini:gemini-3.5-flash-lite.
- Verifier PASSED on attempt 1 (35/35 numbers grounded).

## Sources & Audit Footnotes

- **[F01]** Native SOL global spot price (USD) = `$57.3700` (raw: `57.37`) — `GET /coins/solana` (as of `2026-12-22T18:46:57+00:00`)
- **[F02]** Native SOL global market cap (USD) = `$34.19B` (raw: `34185417885.0`) — `GET /coins/solana` (as of `2026-12-22T18:46:57+00:00`)
- **[F03]** Native SOL FDV (USD) = `$36.69B` (raw: `36692609828.0`) — `GET /coins/solana` (as of `2026-12-22T18:46:57+00:00`)
- **[F04]** Native SOL 24h global volume (CEX+DEX) = `$2.28B` (raw: `2277115645.0`) — `GET /coins/solana` (as of `2026-12-22T18:46:57+00:00`)
- **[F05]** Native SOL circulating supply = `595.97M SOL` (raw: `595967851.36`) — `GET /coins/solana` (as of `2026-12-22T18:46:57+00:00`)
- **[F06]** Native SOL drawdown from all-time high = `-80.44%` (raw: `-80.44`) — `GET /coins/solana` (as of `2026-12-22T18:46:57+00:00`)
- **[F07]** WSOL onchain Spot price (USD) = `$56.9839` (raw: `56.9838537849`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-22T18:46:57+00:00`)
- **[F08]** WSOL onchain 24h DEX volume (USD) = `$1.84B` (raw: `1842401187.43775`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-22T18:46:57+00:00`)
- **[F09]** WSOL onchain Single-sided token reserve across pools = `$4.15B` (raw: `4152291031.0904913`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112` (as of `2026-12-22T18:46:57+00:00`)
- **[F10]** GeckoTerminal (GT) score = `89.6/100` (raw: `89.6`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-22T18:46:57+00:00`)
- **[F11]** GT verified metadata = `Yes` (raw: `True`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-22T18:46:57+00:00`)
- **[F12]** WSOL wrapped token accounts (excludes native SOL wallets) = `3,971,402` (raw: `3971402`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-22T18:46:57+00:00`)
- **[F13]** Top 10 holders share (all wallet types) = `59.74%` (raw: `59.7393`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info` (as of `2026-12-22T18:46:57+00:00`)
- **[F14]** Top 5 pools combined liquidity = `$20.38M` (raw: `20382138.57`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `sum(reserve_in_usd of top 5 pools)` (as of `2026-12-22T18:46:57+00:00`)
- **[F15]** Primary pool liquidity (orca) = `$14.69M` (raw: `14693379.44`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-22T18:46:57+00:00`)
- **[F16]** Primary pool 24h price change = `-0.10%` (raw: `-0.1`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` (as of `2026-12-22T18:46:57+00:00`)
- **[F17]** Primary pool 24h buy transaction share = `46.5% (34,560 buys / 39,824 sells)` (raw: `46.5`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `buys / (buys + sells) * 100` (as of `2026-12-22T18:46:57+00:00`)
- **[F18]** Primary pool age = `235.8 days` (raw: `5658.8`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools` | Formula: `now_utc - pool_created_at` (as of `2026-12-22T18:46:57+00:00`)
- **[F19]** 24h Volume / Top-5 Liquidity ratio = `90.39x` (raw: `90.39`) — `Calculated from F14 and 24h volume` | Formula: `volume_24h_usd / top5_liquidity_usd` (as of `2026-12-22T18:46:57+00:00`)
- **[F20]** Top 10 holders combined share = `59.74%` (raw: `59.74`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of ranks 1..10)` (as of `2026-12-22T18:46:57+00:00`)
- **[F21]** Top 10 untagged wallets share (excluding 0 labeled CEX/LP/vault wallets) = `59.74%` (raw: `59.74`) — `GET /onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders` | Formula: `sum(percentage of top 10 wallets without known CEX/LP/vault labels)` (as of `2026-12-22T18:46:57+00:00`)
- **[F22]** 30-day Native SOL high close = `$72.4762` (raw: `72.47616947817869`) — `GET /coins/solana/market_chart` | Formula: `max(daily_close)` (as of `2026-12-22T18:46:57+00:00`)
- **[F23]** 30-day Native SOL low close = `$54.1654` (raw: `54.165406884194795`) — `GET /coins/solana/market_chart` | Formula: `min(daily_close)` (as of `2026-12-22T18:46:57+00:00`)
- **[F24]** Drawdown from 30-day high = `-20.00%` (raw: `-20.0`) — `GET /coins/solana/market_chart` | Formula: `(latest_close - period_high) / period_high * 100` (as of `2026-12-22T18:46:57+00:00`)
- **[F25]** Peak-to-median daily volume ratio (lumpiness) = `3.80x` (raw: `3.8`) — `GET /coins/solana/market_chart` | Formula: `max(daily_vol) / median(daily_vol)` (as of `2026-12-22T18:46:57+00:00`)
- **[F26]** Matched CoinGecko AI insights = `5` (raw: `5`) — `GET /insights?coin_id=solana` (as of `2026-12-22T18:46:57+00:00`)
- **[F27]** Matched CoinGecko news articles = `5` (raw: `5`) — `GET /news?coin_id=solana` (as of `2026-12-22T18:46:57+00:00`)
- **[F28]** On-chain token program standard = `SPL Token` (raw: `SPL Token`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T18:46:58+00:00`)
- **[F29]** On-chain mintAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T18:46:58+00:00`)
- **[F30]** On-chain freezeAuthority status = `Revoked (null)` (raw: `False`) — `Solana RPC getAccountInfo (jsonParsed)` (as of `2026-12-22T18:46:58+00:00`)
- **[F31]** Jupiter executable price for $1,000 USDC buy (metis) = `$57.3870` (raw: `57.387013`) — `GET https://api.jup.ag/swap/v2/order` | Formula: `1000_usdc / (outAmount / 10^decimals)` (as of `2026-12-22T18:46:58+00:00`)
- **[F32]** Jupiter quote vs CoinGecko spot price gap = `+0.03%` (raw: `0.03`) — `Calculated from F31 and F01` | Formula: `(jupiter_exec_price - cg_spot_price) / cg_spot_price * 100` (as of `2026-12-22T18:46:58+00:00`)
- **[F33]** Jupiter reported price impact ($1,000 buy) = `-0.0003%` (raw: `-0.0003`) — `GET https://api.jup.ag/swap/v2/order` (as of `2026-12-22T18:46:58+00:00`)
- **[I01]** CoinGecko AI Insight: Real-Estate Platform Stake Moves 2M Users to Solana (posted `2026-12-22T14:56:19.123544Z`)
- **[I02]** CoinGecko AI Insight: Kraken's xPO Platform to Issue Tokens on Solana Blockchain (posted `2026-12-22T14:56:19.099157Z`)
- **[I03]** CoinGecko AI Insight: Solana Sets Record with 46.72 Billion Non-Vote Transactions in 2026 (posted `2026-12-22T14:56:19.073183Z`)
- **[I04]** CoinGecko AI Insight: Phantom Users Heavily Long SOL on Hyperliquid (posted `2026-12-22T14:56:19.047652Z`)
- **[I05]** CoinGecko AI Insight: Solana Foundation Partners with Stage Five for Web3 Mobile Services (posted `2026-12-22T14:56:19.021810Z`)
- **[N01]** News (CoinGecko): How to Get Solana Wallet Balances, Trades, Transfers and PnL — https://www.coingecko.com/learn/get-solana-wallet-balances-trades-transfers-pnl
- **[N02]** News (COINTURK NEWS): Themes ETF Trust delays 8 leveraged crypto ETFs for XRP, BTC, ETH, SOL to 2027 — https://en.coin-turk.com/themes-etf-trust-delays-8-leveraged-crypto-etfs-for-xrp-btc-eth-sol-to-2027/?utm_source=rss&utm_medium=rss&utm_campaign=themes-etf-trust-delays-8-leveraged-crypto-etfs-for-xrp-btc-eth-sol-to-2027
- **[N03]** News (Crypto.news): Lavarage promises 100% withdrawals after $260,000 exploit. Who gets paid first? — https://crypto.news/lavarage-recovery-plan-sol-usdc-withdrawals/
- **[N04]** News (Crypto.news): Bybit posted a tempura cat. Why did MIHAO traders see a listing hint? — https://crypto.news/bybit-tempura-cat-mihao-listing-speculation/
- **[N05]** News (PANews (EN)): Lavarage announces compensation plan: affected stakers can withdraw full pre-exploit balances — https://www.panewslab.com/en/articles/01a29e79-50ec-7243-985f-191ab78c410a

---
*Data powered by [CoinGecko API](https://www.coingecko.com/en/api). On-chain security verified via Solana Mainnet RPC; live swap quotes via Jupiter. Not financial advice; DYOR.*
