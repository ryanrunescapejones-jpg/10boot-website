# 10boot.com

10boot's main site, in the same style as the [Bootcamp clan site](https://github.com/ryanrunescapejones-jpg/bootcamp-website). It keeps the addresses the old Streamlabs site had.

## Making a change

1. Edit the wording and links in `src/build.py`. Pictures are in `src/assets`.
2. Commit to `main`. GitHub builds and publishes the site by itself.

New YouTube videos are added every six hours. The homepage and the Videos page list full videos only: Shorts, streams and Twitch clips are left out automatically, but keep their own pages so old links work. Twitch clips are not: add those to the top of `src/data/feed.json`.

The contact address is a repository variable named `CONTACT_EMAIL` (Settings, Secrets and variables, Actions, Variables). Without it, the site points people to Discord.

The Bossing Roadmap is unlisted: it is still at `/bossing-roadmap/`, but nothing links to it and search engines are asked to skip it. A comment in `src/build.py` says how to bring it back.

To preview on your own computer, run `python3 src/build.py`, then `python3 -m http.server -d site` and open http://localhost:8000.

The three "Start here" videos on the homepage are the `START_HERE` list near the top of `src/build.py`. Merch is out of the menu and off the homepage until it launches: the comment above `NAV` in the same file says how to bring it back.

## Site switcher

The arrow beside the logo opens a menu of all three sites. It's `src/switcher.py`, and the file is identical in 10boot-website, bootcamp-website and guides-website, so change all three together. The menus only list their own site's pages. `GUIDES_OPEN` greys out Guides on the other two sites when it's `False`.

## Construction tape

The UNDER CONSTRUCTION tape above the header is `src/construction.py`, the same in all three except for `UNDER_CONSTRUCTION`, which turns it on or off for that site. It's only up on the guides site.

## Visit counts and privacy

`src/counter.py` holds the GoatCounter snippet and the tiny Privacy link in the footer. It's identical in 10boot-website, bootcamp-website and guides-website, so change all three together. The privacy page for all three sites is https://10boot.com/privacy/, written in `src/build.py` of 10boot-website. Update it when a site starts collecting, storing or loading something new.

## Keep these

- `slug` values in `src/data/feed.json` are the old shared video links. Changing one breaks links already posted.
- There are no tips or donations, on purpose. The old /tip/ address goes to the homepage.
- Visits per page are counted by GoatCounter: https://10boot.goatcounter.com. The Bootcamp site uses the same account.
