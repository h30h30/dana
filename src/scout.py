from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from src.cg_client import CoinGeckoClient


# Exclude base/stable/wrapped infrastructure tokens so Scout focuses on actionable Solana tokens
EXCLUDED_MINTS = {
    "So11111111111111111111111111111111111111112",   # WSOL
    "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",  # USDC
    "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB",  # USDT
    "mSoLzYCxHdYgdzU16g5QSh3i5K3z3KZK7ytfqcJm7So",   # mSOL
    "J1toso1uCk3RLmjorhTtrVwY9HJ7X8V9yYac6Y7kGCPn",  # JitoSOL
    "bSo13r4TkiE4KumL71LsHTPpL2euBYLFx6h9HP3piy1",   # bSOL
    "7vfCXTUXx5WJV5JADk17DUJ4ksgau7utNKj4b963voxs",  # WETH
    "3NZ9JMVBmGAqocybic2c7LQCJScmgsAZ6vQqTDzcqmJh",  # WBTC
}


def _strip_net_prefix(raw_id: str | None) -> str | None:
    if not raw_id:
        return None
    if raw_id.startswith("solana_"):
        return raw_id[len("solana_") :]
    return raw_id


def discover_solana_candidates(
    client: CoinGeckoClient,
    sort: str = "h24_trending",
    min_liquidity_usd: int = 50000,
    min_volume_24h_usd: int = 100000,
    limit: int = 5,
    only_good_gt_score: bool = True,
) -> dict[str, Any]:
    params: dict[str, Any] = {
        "page": 1,
        "networks": "solana",
        "sort": sort,
        "reserve_in_usd_min": min_liquidity_usd,
        "h24_volume_usd_min": min_volume_24h_usd,
        "include": "base_token,quote_token,dex",
    }
    if only_good_gt_score:
        params["checks"] = "good_gt_score"

    res = client.get("/onchain/pools/megafilter", params=params, ttl_seconds=300)
    if not res["ok"]:
        return {"ok": False, "error": res["error"], "candidates": [], "as_of_utc": datetime.now(timezone.utc).isoformat()}

    payload = res["data"] or {}
    pools = payload.get("data") or []
    included = payload.get("included") or []
    token_meta: dict[str, dict[str, Any]] = {}
    for inc in included:
        if inc.get("type") == "token":
            token_meta[inc["id"]] = inc.get("attributes") or {}

    seen_mints: set[str] = set()
    candidates: list[dict[str, Any]] = []

    for pool in pools:
        attrs = pool.get("attributes") or {}
        rels = pool.get("relationships") or {}
        base_id = ((rels.get("base_token") or {}).get("data") or {}).get("id")
        quote_id = ((rels.get("quote_token") or {}).get("data") or {}).get("id")
        dex_id = ((rels.get("dex") or {}).get("data") or {}).get("id")

        base_mint = _strip_net_prefix(base_id)
        quote_mint = _strip_net_prefix(quote_id)

        # Pick the non-excluded side of the pool
        target_id = base_id
        target_mint = base_mint
        if not target_mint or target_mint in EXCLUDED_MINTS:
            target_id = quote_id
            target_mint = quote_mint

        if not target_mint or target_mint in EXCLUDED_MINTS or target_mint in seen_mints:
            continue
        seen_mints.add(target_mint)

        t_attrs = token_meta.get(target_id or "", {})
        reserve = float(attrs.get("reserve_in_usd") or 0.0)
        vol24 = float((attrs.get("volume_usd") or {}).get("h24") or 0.0)
        chg24 = float((attrs.get("price_change_percentage") or {}).get("h24") or 0.0)

        candidates.append({
            "mint": target_mint,
            "symbol": t_attrs.get("symbol") or (attrs.get("name") or "UNKNOWN").split("/")[0].strip(),
            "name": t_attrs.get("name") or attrs.get("name") or "Unknown",
            "pool_name": attrs.get("name"),
            "dex": dex_id,
            "reserve_usd": round(reserve, 2),
            "volume_24h_usd": round(vol24, 2),
            "price_change_24h_pct": round(chg24, 2),
            "pool_created_at": attrs.get("pool_created_at"),
        })
        if len(candidates) >= limit:
            break

    return {
        "ok": True,
        "as_of_utc": res["fetched_at"],
        "query": params,
        "total_pools_scanned": len(pools),
        "candidates": candidates,
    }
