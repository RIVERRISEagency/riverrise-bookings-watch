#!/usr/bin/env python3
"""Add one prospect's sales video page to the watch.riverrisebookings.com site.

Usage:
  python3 -I add_prospect.py SITE_DIR --slug boulderbasinoutfitters \
      --business "Boulder Basin Outfitters" --video path/to/video.mp4 \
      --cover path/to/cover.jpg [--line "Pack trips and hunts, Cody, Wyoming"]

Writes SITE_DIR/<slug>/index.html, a 540x960 web copy of the video (video.mp4) and cover.jpg, and prints the page URL.
The slug is the prospect's domain without www, lowercased, with everything but
a-z and 0-9 removed (boulderbasinoutfitters.com -> boulderbasinoutfitterscom).
"""
import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

BASE = "https://watch.riverrisebookings.com"
SALES = "406.730.6693"
SALES_TEL = "+14067306693"

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Made for {biz} | RIVERRISE BOOKINGS</title>
<meta name="description" content="A short video showing how {biz} could take bookings and payments online with RIVERRISE BOOKINGS.">
<meta property="og:title" content="Made for {biz}">
<meta property="og:description" content="Guests book and pay on your own site, with no booking fees.">
<meta property="og:image" content="{base}/{slug}/cover.jpg">
<meta property="og:url" content="{base}/{slug}/">
<meta property="og:type" content="video.other">
<link rel="stylesheet" href="../assets/watch.css">
</head>
<body>
<header class="hd"><div class="hd-in"><a class="logo" href="https://riverrisebookings.com/" aria-label="RIVERRISE BOOKINGS"><span class="logo-r">RIVER</span><span class="logo-s">RISE</span><span class="logo-b">BOOKINGS</span></a></div></header>
<main class="main">
  <div class="vid"><video src="video.mp4" poster="cover.jpg" controls playsinline preload="metadata"></video></div>
  <div>
    <p class="eyebrow">{line}</p>
    <h1>Made for <span>{biz}</span></h1>
    <p class="lead">We put this short video together to show how {biz} could take bookings on its own website, with deposits, balances and waivers handled online.</p>
    <p class="note">RIVERRISE BOOKINGS has no booking fees. Card processing still applies. The trips and prices in the video are examples.</p>
    <div class="cta">
      <a class="btn btn-p" href="https://riverrisebookings.com/demo/">Book a free demo</a>
      <a class="btn btn-s" href="https://demo.riverrisebookings.com/#book" target="_blank" rel="noopener">Try the booking window</a>
    </div>
    <p class="call">Questions? Call or text sales at <a href="tel:{tel}">{sales}</a>.</p>
  </div>
</main>
<footer class="ft"><div class="ft-in">RIVERRISE BOOKINGS &middot; 233 E Main St, Bozeman, MT 59715 &middot; <a href="https://riverrisebookings.com/">riverrisebookings.com</a></div></footer>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("site_dir")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--business", required=True)
    ap.add_argument("--video", required=True)
    ap.add_argument("--cover", required=True)
    ap.add_argument("--line", default="A short video for you")
    a = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9]{3,80}", a.slug):
        sys.exit("slug must be 3-80 characters of a-z and 0-9")
    site = Path(a.site_dir)
    out = site / a.slug
    out.mkdir(parents=True, exist_ok=True)
    # Web copy: 540x960, about 3 MB for 30 s, so pages load fast and the site stays small.
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", a.video,
                    "-vf", "scale=540:960:flags=lanczos", "-c:v", "libx264",
                    "-profile:v", "high", "-preset", "slow", "-crf", "26",
                    "-maxrate", "900k", "-bufsize", "1800k", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart",
                    str(out / "video.mp4")], check=True)
    shutil.copyfile(a.cover, out / "cover.jpg")
    page = PAGE.format(
        biz=html.escape(a.business.strip(), quote=True),
        line=html.escape(a.line.strip(), quote=True),
        slug=a.slug, base=BASE, sales=SALES, tel=SALES_TEL,
    )
    (out / "index.html").write_text(page, encoding="utf-8")
    print(f"{BASE}/{a.slug}/")


if __name__ == "__main__":
    main()
