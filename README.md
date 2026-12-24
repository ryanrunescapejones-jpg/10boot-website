# 10boot.com

10boot's main site, in the same style as the [Bootcamp clan site](https://github.com/ryanrunescapejones-jpg/bootcamp-website). It keeps the addresses the old Streamlabs site had.

## Making a change

1. Edit the wording and links in `src/build.py`. Pictures are in `src/assets`.
2. Commit to `main`. GitHub builds and publishes the site by itself.

New YouTube videos are added every six hours. Twitch clips are not: add those to the top of `src/data/feed.json`.

The contact address is a repository variable named `CONTACT_EMAIL` (Settings, Secrets and variables, Actions, Variables). Without it, the site points people to Discord.

To preview on your own computer, run `python3 src/build.py`, then `python3 -m http.server -d site` and open http://localhost:8000.

## Keep these

- `slug` values in `src/data/feed.json` are the old shared video links. Changing one breaks links already posted.
- The tip and merch buttons go to Streamlabs, which takes the payments.
