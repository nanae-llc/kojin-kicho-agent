#!/usr/bin/env python3
"""資料台帳（data/ledger/YYYY-MM.csv）を扱う小さな道具。標準ライブラリだけで動く。

使い方:
  python3 tools/ledger.py add 2027-01 --date 2027-01-05 --kind 領収書 --partner 文具店 --amount 1980 --file archive/2027-01/20270105_文具店_1980.jpg
  python3 tools/ledger.py list 2027-01 [--status 未記帳]
  python3 tools/ledger.py update 2027-01 3 --status 記帳済 --deal 123456789
  python3 tools/ledger.py summary 2027-01
"""
import argparse, csv, os, sys

FIELDS = ["no", "date", "kind", "partner", "amount", "file", "source", "status", "deal_id", "memo"]
STATUSES = ["未記帳", "記帳済", "対象外", "確認待ち"]
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "ledger")


def path(month):
    return os.path.join(ROOT, f"{month}.csv")


def load(month):
    p = path(month)
    if not os.path.exists(p):
        return []
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(month, rows):
    os.makedirs(ROOT, exist_ok=True)
    with open(path(month), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("month")
    for k in ["date", "kind", "partner", "amount", "file", "source", "memo"]:
        a.add_argument("--" + k, default="")
    l = sub.add_parser("list"); l.add_argument("month"); l.add_argument("--status", choices=STATUSES)
    u = sub.add_parser("update"); u.add_argument("month"); u.add_argument("no")
    u.add_argument("--status", choices=STATUSES); u.add_argument("--deal", default=None); u.add_argument("--memo", default=None)
    s = sub.add_parser("summary"); s.add_argument("month")
    x = ap.parse_args()

    rows = load(x.month)
    if x.cmd == "add":
        dup = [r for r in rows if r["date"] == x.date and r["amount"] == x.amount and r["partner"] == x.partner]
        if dup:
            print(f"同じ日付・相手先・金額の資料があります（No.{dup[0]['no']}）。重複の可能性があるので追加していません。", file=sys.stderr)
            sys.exit(2)
        no = str(max([int(r["no"]) for r in rows] + [0]) + 1)
        rows.append({"no": no, "date": x.date, "kind": x.kind, "partner": x.partner, "amount": x.amount,
                     "file": x.file, "source": x.source, "status": "未記帳", "deal_id": "", "memo": x.memo})
        save(x.month, rows); print(f"No.{no} を追加しました")
    elif x.cmd == "list":
        w = csv.DictWriter(sys.stdout, fieldnames=FIELDS); w.writeheader()
        w.writerows([r for r in rows if not x.status or r["status"] == x.status])
    elif x.cmd == "update":
        hit = [r for r in rows if r["no"] == x.no]
        if not hit:
            sys.exit(f"No.{x.no} が見つかりません")
        r = hit[0]
        if x.status: r["status"] = x.status
        if x.deal is not None: r["deal_id"] = x.deal
        if x.memo is not None: r["memo"] = x.memo
        save(x.month, rows); print(f"No.{x.no} を更新しました")
    elif x.cmd == "summary":
        for st in STATUSES:
            print(f"{st}: {sum(1 for r in rows if r['status'] == st)}件")


if __name__ == "__main__":
    main()
