#!/usr/bin/env python3
import json
import os
import sys
import time
import urllib.request

CACHE_DIR = os.path.expanduser("~/.claude/cache")
CACHE_FILE = os.path.join(CACHE_DIR, "deepseek_balance.json")
API_URL = "https://api.deepseek.com/user/balance"
CACHE_TTL = 600

# Force UTF-8 on Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def fetch():
    api_key = os.environ.get("ANTHROPIC_AUTH_TOKEN", "").strip()
    if not api_key:
        return

    req = urllib.request.Request(API_URL)
    req.add_header("Accept", "application/json")
    req.add_header("Authorization", f"Bearer {api_key}")

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception:
        return

    infos = data.get("balance_infos", [])
    if not infos:
        return

    info = infos[0]
    os.makedirs(CACHE_DIR, exist_ok=True)
    result = {
        "total_balance": info.get("total_balance", "0"),
        "currency": info.get("currency", "CNY"),
        "updated_at": time.time(),
    }
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(result, f)


def show():
    try:
        with open(CACHE_FILE, encoding="utf-8") as f:
            cache = json.load(f)
    except Exception:
        return

    balance = cache.get("total_balance", "0")
    currency = cache.get("currency", "CNY")
    symbol = "¥" if currency == "CNY" else currency
    age = time.time() - cache.get("updated_at", 0)

    if age > CACHE_TTL:
        print(f"DeepSeek {symbol}{balance}")
    else:
        print(f"DeepSeek {symbol}{balance}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    if cmd == "fetch":
        fetch()
    else:
        show()
