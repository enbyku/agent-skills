#!/usr/bin/env python3
"""X を探す側の自前道具。読む側は x-post-reader。

送信先は3か所だけ。ログイン・クッキー・トークンは一切使わない。
  search : search.yahoo.co.jp（リアルタイム検索）へ検索語を送る
  trends : trends24.in と getdaytrends.com を読むだけ（検索語なし）
  watch  : search + trends の結果を手元の状態ファイルへ記録する
"""
import argparse
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                    "Chrome/120 Safari/537.36"}
STATE = os.path.expanduser("~/.x_search_state.json")


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def strip_tags(fragment):
    text = re.sub(r"<!--.*?-->", "", fragment, flags=re.S)
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


# --- search: Yahoo!リアルタイム検索 -------------------------------------

def parse_search(page):
    """投稿ブロックごとに (id, author, text, likes, rt, reply, time) を取る。"""
    posts = []
    blocks = re.split(r'class="Tweet_TweetContainer__', page)[1:]
    for block in blocks:
        m = re.search(r'x\.com/([A-Za-z0-9_]+)/status/(\d+)', block)
        if not m:
            continue
        author, post_id = m.group(1), m.group(2)
        body = re.search(r'class="Tweet_body__[^"]*">(.*?)</p>', block, re.S)
        stats = re.search(r'reply:(\d+);retweet:(\d+);like:(\d+)', block)
        when = re.search(r'class="Tweet_time__[^"]*"><a[^>]*>([^<]+)</a>', block)
        posts.append({
            "id": post_id,
            "author": author,
            "url": f"https://x.com/{author}/status/{post_id}",
            "text": strip_tags(body.group(1)) if body else "",
            "likes": int(stats.group(3)) if stats else None,
            "retweets": int(stats.group(2)) if stats else None,
            "replies": int(stats.group(1)) if stats else None,
            "time": when.group(1).strip() if when else "",
        })
    seen, unique = set(), []
    for p in posts:
        if p["id"] not in seen:
            seen.add(p["id"])
            unique.append(p)
    return unique


def search(query, count=10):
    url = "https://search.yahoo.co.jp/realtime/search?p=" + urllib.parse.quote(query)
    return parse_search(fetch(url))[:count]


# --- trends: trends24 + getdaytrends の2系統 ----------------------------

def parse_trends24(page):
    """最新スナップショット（最初のリスト）だけを (name, 投稿数) で返す。"""
    first = page.split("trend-card__list", 1)
    chunk = first[1].split("</ol>", 1)[0] if len(first) > 1 else page
    out = []
    for name, count in re.findall(
            r'href="https://twitter\.com/search[^"]*"[^>]*>([^<]+)</a>'
            r'(?:<span class=tweet-count data-count="?(\d*)"?)?', chunk):
        name = html.unescape(name).strip()
        if name:
            out.append((name, int(count) if count else None))
    return out


def parse_getdaytrends(page):
    out = []
    for name, count in re.findall(
            r'href="/japan/trend/[^"]*"[^>]*>([^<]+)</a>'
            r'(?:<div class="desc"><span[^>]*>([\d.]+[KM]?) tweets</span>)?', page):
        name = html.unescape(name).strip()
        if name and name not in [n for n, _ in out]:
            out.append((name, count or None))
    return out


def trends(region="japan", count=30, save=True):
    """順位・投稿数に、前回スナップショットとの差（変動・新規入り）を付ける。"""
    a = parse_trends24(fetch(f"https://trends24.in/{region}/"))
    try:
        b = parse_getdaytrends(fetch(f"https://getdaytrends.com/{region}/"))
    except Exception:
        b = []
    rank_b = {name: i + 1 for i, (name, _) in enumerate(b)}
    state = load_state()
    prev = {row["name"]: row for row in state.get("_trends", {}).get(region, [])}
    rows = []
    for i, (name, posts) in enumerate(a[:count]):
        old = prev.get(name)
        rows.append({
            "rank": i + 1, "name": name, "posts": posts,
            "rank_other": rank_b.get(name),
            "rank_delta": (old["rank"] - (i + 1)) if old else None,
            "is_new": old is None and bool(prev),
        })
    dropped = [name for name in prev if name not in {r["name"] for r in rows}]
    if save:
        state.setdefault("_trends", {})[region] = [
            {"rank": r["rank"], "name": r["name"], "posts": r["posts"]} for r in rows]
        save_state(state)
    return {"rows": rows, "dropped": dropped, "has_prev": bool(prev)}


# --- watch: 状態ファイルへ記録し、前回との差を出す ------------------------

def load_state():
    try:
        with open(STATE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_state(state):
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=1)


def watch(keywords):
    state = load_state()
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    trend_names = [t["name"] for t in trends(count=50, save=False)["rows"]]
    results = []
    for kw in keywords:
        hits = search(kw, count=50)
        entry = {
            "at": now,
            "hits": len(hits),
            "likes_sum": sum(p["likes"] or 0 for p in hits),
            "trend_rank": (trend_names.index(kw) + 1) if kw in trend_names else None,
            "newest_id": hits[0]["id"] if hits else None,
        }
        prev = state.get(kw, {}).get("last")
        state.setdefault(kw, {"history": []})
        state[kw]["history"].append(entry)
        state[kw]["last"] = entry
        results.append({"keyword": kw, "now": entry, "prev": prev})
        time.sleep(1)
    save_state(state)
    return results


# --- media: 投稿・アカウント・キーワードの画像/動画列挙と保存 --------------

POST_RE = re.compile(r"(?:x|twitter)\.com/([A-Za-z0-9_]+)/status/(\d+)")
MEDIA_HOSTS = ("pbs.twimg.com", "video.twimg.com")


def post_media(author, post_id):
    """fxtwitter 経由で1投稿のメディアURLを取る（x-post-reader と同じ経路）。"""
    req = urllib.request.Request(
        f"https://api.fxtwitter.com/{author}/status/{post_id}",
        headers={"User-Agent": "curl/8.0", "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=25) as r:
        tweet = json.loads(r.read().decode("utf-8")).get("tweet") or {}
    out = []
    for m in (tweet.get("media") or {}).get("all") or []:
        out.append({"type": m.get("type"), "url": m.get("url"),
                    "width": m.get("width"), "height": m.get("height"),
                    "duration": m.get("duration"),
                    "post_url": f"https://x.com/{author}/status/{post_id}",
                    "author": author, "post_id": post_id})
    return out


def media(target, count=10):
    """target は投稿URL / @アカウント / キーワード。"""
    m = POST_RE.search(target)
    if m:
        return post_media(m.group(1), m.group(2))
    if target.startswith("@"):
        handle = target[1:]
        req = urllib.request.Request(
            f"https://api.fxtwitter.com/2/profile/{handle}/media?count={count}",
            headers={"User-Agent": "curl/8.0", "Accept": "*/*"})
        with urllib.request.urlopen(req, timeout=25) as r:
            results = json.loads(r.read().decode("utf-8")).get("results") or []
        out = []
        for post in results:
            for m in (post.get("media") or {}).get("all") or []:
                out.append({"type": m.get("type"), "url": m.get("url"),
                            "width": m.get("width"), "height": m.get("height"),
                            "duration": m.get("duration"),
                            "post_url": post.get("url"),
                            "author": handle, "post_id": post.get("id")})
        return out
    else:
        posts = search(target, count=count)
    out = []
    for p in posts:
        try:
            out.extend(post_media(p["author"], p["id"]))
        except Exception as e:
            print(f"skip {p['url']}: {e}", file=sys.stderr)
        time.sleep(0.5)
    return out


def download(items, dest):
    os.makedirs(dest, exist_ok=True)
    saved = []
    for i, item in enumerate(items):
        url = item["url"] or ""
        host = urllib.parse.urlparse(url).hostname or ""
        if host not in MEDIA_HOSTS:
            print(f"skip non-twimg host: {url}", file=sys.stderr)
            continue
        ext = os.path.splitext(urllib.parse.urlparse(url).path)[1] or ".bin"
        name = f"{item['author']}_{item['post_id']}_{i}{ext}"
        path = os.path.join(dest, name)
        if os.path.exists(path):
            saved.append((path, os.path.getsize(path), "exists"))
            continue
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
            while chunk := r.read(1 << 16):
                f.write(chunk)
        saved.append((path, os.path.getsize(path), "saved"))
    return saved


# --- CLI ------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="キーワードでX投稿を探す（Yahooリアルタイム検索）")
    s.add_argument("query")
    s.add_argument("--count", type=int, default=10)
    t = sub.add_parser("trends", help="日本のトレンド（2系統照合）")
    t.add_argument("--region", default="japan")
    t.add_argument("--count", type=int, default=30)
    w = sub.add_parser("watch", help="キーワードの件数・いいね合計・トレンド順位を記録し差分を出す")
    w.add_argument("keywords", nargs="+")
    md = sub.add_parser("media", help="投稿URL/@アカウント/キーワードの画像・動画URL列挙と保存")
    md.add_argument("target")
    md.add_argument("--count", type=int, default=10, help="対象投稿数（URL指定時は無効）")
    md.add_argument("--download", metavar="DIR", help="保存先ディレクトリ")
    for p in (s, t, w, md):
        p.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    if args.cmd == "search":
        posts = search(args.query, args.count)
        if args.json:
            print(json.dumps(posts, ensure_ascii=False, indent=1))
        else:
            print(f"「{args.query}」 {len(posts)}件")
            for p in posts:
                print(f"- @{p['author']} {p['time']} ♥{p['likes']} RT{p['retweets']}"
                      f" 返信{p['replies']}\n  {p['text'][:140]}\n  {p['url']}")
    elif args.cmd == "trends":
        result = trends(args.region, args.count)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=1))
        else:
            for r in result["rows"]:
                posts = f" {r['posts']:,}投稿" if r["posts"] else ""
                if r["is_new"]:
                    delta = " NEW"
                elif r["rank_delta"]:
                    delta = f" {'↑' if r['rank_delta'] > 0 else '↓'}{abs(r['rank_delta'])}"
                else:
                    delta = ""
                other = f"（他系統 {r['rank_other']}位）" if r["rank_other"] else ""
                print(f"{r['rank']:>3}. {r['name']}{posts}{delta}{other}")
            if result["dropped"]:
                print("圏外へ: " + "、".join(result["dropped"]))
    elif args.cmd == "watch":
        rows = watch(args.keywords)
        if args.json:
            print(json.dumps(rows, ensure_ascii=False, indent=1))
        else:
            for r in rows:
                now, prev = r["now"], r["prev"]
                diff = ""
                if prev:
                    diff = (f" 前回比 件数{now['hits']-prev['hits']:+d}"
                            f" ♥合計{now['likes_sum']-prev['likes_sum']:+d}")
                rank = f" トレンド{now['trend_rank']}位" if now["trend_rank"] else ""
                print(f"{r['keyword']}: {now['hits']}件 ♥合計{now['likes_sum']}{rank}{diff}")
    elif args.cmd == "media":
        items = media(args.target, args.count)
        saved = download(items, args.download) if args.download else []
        if args.json:
            print(json.dumps({"media": items,
                              "saved": [s[0] for s in saved]},
                             ensure_ascii=False, indent=1))
        else:
            print(f"メディア {len(items)}件")
            for it in items:
                size = f" {it['width']}x{it['height']}" if it["width"] else ""
                dur = f" {it['duration']}秒" if it["duration"] else ""
                print(f"- {it['type']}{size}{dur} @{it['author']}\n  {it['url']}")
            for path, size, how in saved:
                print(f"{how}: {path} ({size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
