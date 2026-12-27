# 10boot.com

10boot's main site, in the same style as the [Bootcamp clan site](https://github.com/ryanrunescapejones-jpg/bootcamp-website). It keeps the addresses the old Streamlabs site had.

## Making a change

1. Edit the wording and links in `src/build.py`. Pictures are in `src/assets`.
2. Commit to `main`. GitHub builds and publishes the site by itself.

New YouTube videos are added every six hours. The homepage and the Videos page list full videos only: Shorts, streams and Twitch clips are left out automatically, but keep their own pages so old links work. Twitch clips are not: add those to the top of `src/data/feed.json`.

The contact address is a repository variable named `CONTACT_EMAIL` (Settings, Secrets and variables, Actions, Variables). Without it, the site points people to Discord.

The Bossing Roadmap is unlisted: it is still at `/bossing-roadmap/`, but nothing links to it and search engines are asked to skip it. A comment in `src/build.py` says how to bring it back.

To preview on your own computer, run `python3 src/build.py`, then `python3 -m http.server -d site` and open http://localhost:8000.

The three "Start here" videos on the homepage are the `START_HERE` list near the top of `src/build.py`. Merch is out of the menu until it launches: the line above `NAV` in the same file says how to bring it back.

## Site switcher

The arrow beside the logo opens a menu of all three sites. It's `src/switcher.py`, and the file is identical in 10boot-website, bootcamp-website and guides-website, so change all three together. The menus only list their own site's pages. `GUIDES_OPEN` greys out Guides on the other two sites when it's `False`.

## Construction tape

The UNDER CONSTRUCTION tape above the header is `src/construction.py`, also identical in all three. To take it down, set `UNDER_CONSTRUCTION` to `False` in each.

## Keep these

- `slug` values in `src/data/feed.json` are the old shared video links. Changing one breaks links already posted.
- There are no tips or donations, on purpose. The old /tip/ address goes to the homepage.
- Visits per page are counted by GoatCounter: https://10boot.goatcounter.com. The Bootcamp site uses the same account.
