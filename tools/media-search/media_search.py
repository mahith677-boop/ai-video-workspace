#!/usr/bin/env python3
"""Search and download free SFX and music for edits.

Sources
  openverse  Openverse API (no key needed). Sound effects (incl. Freesound's library)
             and music (Jamendo, ccMixter, Wikimedia...). Default source.
  freesound  Freesound API v2. Needs a Freesound API key: either saved as a network
             secret for freesound.org in this environment, or exported as FREESOUND_API_KEY.

Examples
  python tools/media-search/media_search.py search "whoosh" --type sfx
  python tools/media-search/media_search.py search "upbeat phonk" --type music --max-sec 180
  python tools/media-search/media_search.py search "pop" --source freesound
  python tools/media-search/media_search.py download 3            # result #3 of the last search
  python tools/media-search/media_search.py download 1 2 5 --name whoosh_fast

Downloads go to assets/sfx/ or assets/music/, and every file is logged with its
license and attribution in that folder's LICENSES.md.
By default only licenses that allow commercial use are returned (CC0, CC BY, CC BY-SA, PDM).
"""
import argparse, json, os, re, sys, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = Path(__file__).resolve().parent / ".last_search.json"
UA = "video-workspace-media-search/1.0"
COMMERCIAL_OK = {"cc0", "by", "by-sa", "pdm"}


def get_json(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def search_openverse(q, kind, n, max_sec, allow_nc):
    params = {"q": q, "page_size": n, "category": "sound_effect" if kind == "sfx" else "music"}
    if not allow_nc:
        params["license_type"] = "commercial"
    if max_sec:
        params["length"] = "short" if max_sec <= 30 else ("medium" if max_sec <= 120 else "long")
    data = get_json("https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode(params))
    out = []
    for r in data.get("results", []):
        dur = (r.get("duration") or 0) / 1000
        if max_sec and dur and dur > max_sec:
            continue
        out.append({
            "title": r.get("title") or "untitled", "creator": r.get("creator") or "unknown",
            "license": f"CC {r.get('license','').upper()} {r.get('license_version') or ''}".strip(),
            "license_url": r.get("license_url"), "source": f"openverse/{r.get('source')}",
            "page": r.get("foreign_landing_url"), "url": r.get("url"),
            "ext": r.get("filetype") or "mp3", "duration": round(dur, 1), "kind": kind,
            "attribution": r.get("attribution"),
        })
    return out


def search_freesound(q, kind, n, max_sec, allow_nc):
    key = os.environ.get("FREESOUND_API_KEY")
    headers = {"Authorization": f"Token {key}"} if key else {}
    flt = []
    if max_sec:
        flt.append(f"duration:[0 TO {max_sec}]")
    if not allow_nc:
        flt.append('license:("Creative Commons 0" OR "Attribution")')
    params = {"query": q, "page_size": n, "filter": " ".join(flt),
              "fields": "id,name,username,license,duration,previews,url"}
    data = get_json("https://freesound.org/apiv2/search/text/?" + urllib.parse.urlencode(params), headers)
    out = []
    for r in data.get("results", []):
        lic = r.get("license", "")
        short = "CC0" if "zero" in lic else ("CC BY-NC" if "nc" in lic.lower() else "CC BY")
        out.append({
            "title": r["name"], "creator": r["username"], "license": short, "license_url": lic,
            "source": "freesound", "page": r["url"], "url": r["previews"]["preview-hq-mp3"],
            "ext": "mp3", "duration": round(r.get("duration", 0), 1), "kind": kind,
            "attribution": f'"{r["name"]}" by {r["username"]} ({short}) via Freesound: {r["url"]}',
        })
    return out


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40] or "audio"


def cmd_search(a):
    args = (a.query, a.type, a.limit, a.max_sec, a.allow_noncommercial)
    if a.source == "freesound":
        res = search_freesound(*args)
    else:
        try:
            res = search_openverse(*args)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            print("Openverse rate limit reached (anonymous quota is shared). Falling back to Freesound...\n")
            res = search_freesound(*args)
    CACHE.write_text(json.dumps(res, indent=1))
    if not res:
        print("No results. Try other words, or --source freesound.")
    for i, r in enumerate(res, 1):
        print(f"{i:>2}. {r['title'][:50]:<50} {r['duration']:>6}s  {r['license']:<12} {r['creator'][:20]}")
    print(f"\n{len(res)} results saved. Download with: media_search.py download <numbers>")


def cmd_download(a):
    res = json.loads(CACHE.read_text())
    for n in a.numbers:
        r = res[n - 1]
        folder = ROOT / "assets" / ("sfx" if r["kind"] == "sfx" else "music")
        base = slug(a.name or r["title"])
        dest = folder / f"{base}_{slug(r['creator'])[:15]}.{r['ext']}"
        i = 2
        while dest.exists():
            dest = folder / f"{base}_{slug(r['creator'])[:15]}_{i}.{r['ext']}"; i += 1
        req = urllib.request.Request(r["url"], headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as resp, open(dest, "wb") as f:
            f.write(resp.read())
        lic = folder / "LICENSES.md"
        if not lic.exists():
            lic.write_text("# Licenses\n\n| File | Title | Creator | License | Source |\n|---|---|---|---|---|\n")
        with open(lic, "a") as f:
            f.write(f"| `{dest.name}` | {r['title']} | {r['creator']} | [{r['license']}]({r['license_url']}) | [{r['source']}]({r['page']}) |\n")
        print(f"Saved {dest.relative_to(ROOT)}  ({r['license']}, {r['creator']})")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("search"); s.add_argument("query")
    s.add_argument("--type", choices=["sfx", "music"], default="sfx")
    s.add_argument("--source", choices=["openverse", "freesound"], default="openverse")
    s.add_argument("--limit", type=int, default=15)
    s.add_argument("--max-sec", type=float)
    s.add_argument("--allow-noncommercial", action="store_true")
    s.set_defaults(fn=cmd_search)
    d = sp.add_parser("download"); d.add_argument("numbers", type=int, nargs="+")
    d.add_argument("--name"); d.set_defaults(fn=cmd_download)
    a = p.parse_args()
    try:
        a.fn(a)
    except urllib.error.HTTPError as e:
        sys.exit(f"Request failed: HTTP {e.code} {e.reason} ({e.url})")
    except urllib.error.URLError as e:
        sys.exit(f"Could not reach the source: {e.reason}")


if __name__ == "__main__":
    main()
