from __future__ import annotations

import json
import os
import sys
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer

from dotenv import load_dotenv

from src.telegram_bot import DanaTelegramBot


START_TIME_UTC = datetime.now(timezone.utc).isoformat(timespec="seconds")


class HealthHandler(BaseHTTPRequestHandler):
    def _send_ok(self, send_body: bool = True) -> None:
        payload = json.dumps(
            {
                "status": "ok",
                "agent": "dana-solana-telegram-bot",
                "started_at_utc": START_TIME_UTC,
            }
        ).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        if send_body:
            self.wfile.write(payload)

    def do_GET(self) -> None:
        self._send_ok(send_body=True)

    def do_HEAD(self) -> None:
        self._send_ok(send_body=False)

    def log_message(self, format: str, *args) -> None:
        # Keep cloud logs clean (only Dana bot logs are printed)
        return


def start_health_server(port: int) -> None:
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    print(f"[Dana Cloud] Health server listening on 0.0.0.0:{port} (/health)")
    server.serve_forever()


def main() -> None:
    load_dotenv()

    port = int(os.getenv("PORT", "8080"))
    threading.Thread(target=start_health_server, args=(port,), daemon=True).start()

    token = (
        os.getenv("TELEGRAM_BOT_TOKEN")
        or os.getenv("TELEGRAM_TOKEN")
        or os.getenv("BOT_TOKEN")
        or ""
    ).strip()

    if not token:
        print("[Dana Cloud] ERROR: Missing TELEGRAM_BOT_TOKEN environment variable.", file=sys.stderr)
        sys.exit(1)

    chat_id = (os.getenv("TELEGRAM_CHAT_ID") or "").strip() or None
    auto_scout_min = int(os.getenv("AUTO_SCOUT_MINUTES", "0"))
    move_thresh = float(os.getenv("AUTO_MOVE_THRESHOLD_PCT", "15.0"))

    bot = DanaTelegramBot(token=token, default_chat_id=chat_id)
    bot.run_forever(
        auto_scout_minutes=auto_scout_min,
        move_threshold_pct=move_thresh,
        use_llm=True,
    )


if __name__ == "__main__":
    main()
