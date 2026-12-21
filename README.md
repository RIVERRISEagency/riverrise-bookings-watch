# watch.riverrisebookings.com: prospect sales video pages

One page per prospect at https://watch.riverrisebookings.com/<slug>/ with their tailored
30-second sales video. Pages are noindex and robots.txt blocks crawlers.
Hosting: GitHub Pages from the public repo riverrise-bookings-watch under the
RIVERRISE BOOKINGS GitHub account (custom domain via site/CNAME and a DNS CNAME
"watch" pointing to <account>.github.io).

## Slug
The prospect's domain without www, lowercased, with everything but a-z and 0-9 removed.
boulderbasinoutfitters.com -> boulderbasinoutfitterscom

## Make one prospect's page (tested in the cloud, Dec 21 2026: about 90 s per video)
1. Renderer, once per session:
   mkdir -p /tmp/sv && unzip -q -o /mnt/project-files/sales-video.zip -d /tmp/sv
   cp /mnt/project-files/sales-video-bg.mp4 /tmp/sv/sales-video/bg.mp4
2. Write a spec JSON for the prospect (see /tmp/sv/sales-video/README.md and the
   examples in prospects/). Exactly 6 scenes, chosen from how they book today.
   Their name as text only, never another company's name.
3. Render:  cd /tmp/sv/sales-video && WORKERS=4 node make.mjs spec.json out/<slug>.mp4
4. Page:    python3 -I /mnt/project-files/watch-site/tools/add_prospect.py <repo checkout> \
              --slug <slug> --business "<name>" --line "<tag line>" \
              --video out/<slug>.mp4 --cover out/<slug>-cover.jpg
5. Commit and push the repo (normal push, never force). The page is live a minute later.
   Check that https://watch.riverrisebookings.com/<slug>/ returns 200 before using the link.

## Size
Each page is about 3.5 MB (540x960 web copy). Pages Sites are limited to 1 GB, so remove
pages for prospects older than about 60 days that never replied (normal commit).
