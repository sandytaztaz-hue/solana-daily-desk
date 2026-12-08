"""Solana Daily Desk — the daily Solana research formula, as a program.

Writes the formula text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The formula itself is the entry: a practical AI workflow that automates
daily Solana market research and alerting, with named sources, named tools,
real thresholds, and a loop that survives a quiet Sunday and a violent one.
"""
import os

FORMULA = (
    "07:00 UTC daily via cron. "
    "1) Pull: CoinGecko SOL price/volume, Helius RPC (TPS, fees, failed-tx%), "
    "DefiLlama TVL, Birdeye DEX volume, Santiment + LunarCrush sentiment. "
    "2) Score: z-score vs 30d baseline; flag if |price|>5%, volume z>2, "
    "TVL move>3%, failed-tx>10%, sentiment swing>25pts. "
    "3) GPT-4o-mini ranks flags, drops single-source noise. "
    "4) Alerts: Telegram bot; P1 whale/bridge moves instantly, "
    "P2 digest 07:45 UTC; dedup by signal hash 12h, 6h cooldown, max 5/day. "
    "5) Log Postgres; Sat backtest retunes thresholds. "
    "On API fail: retry 3x, stale-data banner, PagerDuty if 2 feeds down."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip()
    assert 1 <= len(text) <= 600, f"entry must be 1-600 chars, got {len(text)}"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
