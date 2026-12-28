#!/usr/bin/env python3
"""Dong dau phien ban. BAT BUOC chay ngay truoc moi lan commit co sua index.html.

  python3 phat-hanh.py             tang so ban web, ghi ngay gio Viet Nam vao index.html va phien-ban.json
  python3 phat-hanh.py --kiem      bao loi (ma 1) neu index.html da sua ma chua dong dau
  python3 phat-hanh.py --vba SO LUC   ghi so ban VBA moi nhat (dong-dau-vba.py tu goi)
"""
import datetime, hashlib, json, os, re, sys

GOC = os.path.dirname(os.path.abspath(__file__))
HTML, TEP = os.path.join(GOC, "index.html"), os.path.join(GOC, "phien-ban.json")


def gio_vn():
    vn = datetime.timezone(datetime.timedelta(hours=7))
    return datetime.datetime.now(vn).strftime("%d/%m/%Y %H:%M")


def tang(ban):
    p = ban.split(".")
    return ".".join(p[:-1] + [str(int(p[-1]) + 1)])


def doc():
    with open(HTML, encoding="utf-8", newline="") as f:
        return f.read()


def ma(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def thay(mau, moi, s):
    s, n = re.subn(mau, lambda m: m.group(1) + moi + m.group(2), s)
    if n != 1:
        sys.exit("LOI: khong tim thay dung 1 cho ghi phien ban: " + mau)
    return s


def main(a):
    pb = json.load(open(TEP, encoding="utf-8"))
    s = doc()
    khop = ma(s) == pb["web"].get("ma")
    if a[:1] == ["--kiem"]:
        print("Ban web %s, %s: %s" % (pb["web"]["ban"], pb["web"]["luc"], "da dong dau" if khop else "CHUA DONG DAU, chay phat-hanh.py"))
        return 0 if khop else 1
    if a[:1] == ["--vba"]:
        pb["vba"] = {"ban": a[1], "luc": a[2]}
    elif a:
        sys.exit(__doc__)
    elif khop:
        print("index.html khong doi, giu ban", pb["web"]["ban"])
        return 0
    else:
        ban, luc = tang(pb["web"]["ban"]), gio_vn()
        s = thay(r'(<script id="phienBan" type="application/json">)[^<]*(</script>)', json.dumps({"ban": ban, "luc": luc}), s)
        s = thay(r"(<title>[^<]*\(bản )[^)<]*(\)</title>)", ban + ", " + luc, s)
        s = thay(r'(<button type="button" id="pbNut"[^>]*>)[^<]*(</button>)', "Bản " + ban + " · " + luc, s)
        with open(HTML, "w", encoding="utf-8", newline="") as f:
            f.write(s)
        pb["web"] = {"ban": ban, "luc": luc, "ma": ma(s)}
    with open(TEP, "w", encoding="utf-8") as f:
        json.dump(pb, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(json.dumps(pb, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
