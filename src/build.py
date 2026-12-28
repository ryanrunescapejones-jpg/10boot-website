"""Builds 10boot.com into ../site. Run from any folder: python3 src/build.py (no extra packages needed).
Page wording is below. Videos are in data/feed.json. Links are written relative to each page, so the
site works at 10boot.com and at a preview address in a subfolder.
The contact address comes from the CONTACT_EMAIL setting; without it, pages point to Discord instead."""
import glob, hashlib, json, os, re, shutil
from html import escape as h
from urllib.parse import quote
import construction, counter, switcher
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SITE, OUT = 'https://10boot.com', '../site'
DISCORD = 'https://discord.com/invite/3hx3jBcs7Z'
NATURA_EU, NATURA_US = 'https://naturapineeurope.com/?ref=BOOT', 'https://naturapine.com/?ref=BOOT'
CC, AMAZON = 'https://creatorcrafted.com/?ref=10boot', 'https://www.amazon.co.uk/shop/10bootosrs'
CLAN = 'https://bootcamp.10boot.com/'
YT, TW = 'https://www.youtube.com/@10boot', 'https://www.twitch.tv/10boottv'
TT, IG = 'https://www.tiktok.com/@10bootosrs', 'https://www.instagram.com/10boot_osrs/'
PARENT = 'parent=10boot.com&amp;parent=www.10boot.com'  # Twitch only plays inside the sites named here
CONTACT = os.environ.get('CONTACT_EMAIL', '').strip()
DESC = 'Guides, tips and tricks, streams, a Discord community and an in-game clan. Old School RuneScape PvM content for the average dude.'
# The other two sites are in the switcher beside the logo (switcher.py), not in the menu. The logo is the Home link.
# Merch is out of the menu until it launches. To bring it back, add ('Merch', '/merch/') before Contact.
NAV = [('Videos', '/feed/'), ('Affiliates', '/affiliates/'), ('Contact', '/contact/')]
# The three "Start here" videos on the homepage: label, then the last part of the video's address on this site.
START_HERE = [
    ('New to the game', '57952708_the_only_new_player_guide_you_need_osrs'),
    ('Ready to boss', '57895821_the_only_bossing_ladder_you_need_noob_t'),
    ('Sorting your gear', '57936956_the_only_gear_progression_guide_you_need'),
]
FEED = sorted(json.load(open('data/feed.json')), key=lambda v: v['date'], reverse=True)
MONTHS = 'January February March April May June July August September October November December'.split()
day = lambda d: f"{int(d[8:])} {MONTHS[int(d[5:7]) - 1]} {d[:4]}"
shutil.rmtree(OUT, ignore_errors=True); shutil.copytree('assets', OUT + '/assets')
with open(OUT + '/assets/site.css', 'a', encoding='utf-8') as f: f.write(switcher.CSS + construction.CSS)
with open(OUT + '/assets/site.js', 'a', encoding='utf-8') as f: f.write(switcher.JS)
urls = []

LOGO = '<img class="me" src="/assets/avatar.webp" width="40" height="40" alt=""><b class="rs">10Boot OSRS</b>'
def save(path, html):
    f = OUT + (path + 'index.html' if path.endswith('/') else path)
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(html)

def write(path, title, body, desc=DESC, image=None, index=True, home=False, unlisted=False):
    head_title = title if '10boot' in title.lower() else f'{title} - 10boot'
    nav = ''.join(f'<li><a class="rs" href="{u}"{" aria-current=page" if u == path else ""}>{n}</a></li>' for n, u in NAV)
    html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{h(head_title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{h(desc)}">
<link rel="icon" href="/assets/favicon.png" type="image/png"><meta name="theme-color" content="#3a3329">
{f'<link rel="canonical" href="{SITE}{path}">' if index and not unlisted else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="10boot OSRS"><meta property="og:title" content="{h(head_title)}"><meta property="og:description" content="{h(desc)}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{image or SITE + '/assets/social.png'}"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/clan-style.css"><link rel="stylesheet" href="/assets/site.css"><script src="/assets/site.js" defer></script>
{counter.HTML}</head><body>
<a class="skip" href="#main">Skip to content</a>
{construction.HTML}<header class="bar"><div class="in">{switcher.html("10Boot", LOGO)}<button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><i></i></button><nav id="nav" aria-label="Main"><ul>{nav}</ul></nav><div class="watch"><a href="{TW}" aria-label="10Boot on Twitch" title="Twitch"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M11.571 4.714h1.715v5.143H11.57zm4.715 0H18v5.143h-1.714zM6 0L1.714 4.286v15.428h5.143V24l4.286-4.286h3.428L22.286 12V0zm14.571 11.143l-3.428 3.428h-3.429l-3 3v-3H6.857V1.714h13.714Z"/></svg></a><a href="{YT}" aria-label="10Boot on YouTube" title="YouTube"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg></a></div></div></header>
<main id="main">{body if home else f'<div class="in page">{body}</div>'}</main>
<footer><div class="in"><p><a href="{YT}">YouTube</a> &nbsp; <a href="{TW}">Twitch</a> &nbsp; <a href="{TT}">TikTok</a> &nbsp; <a href="{IG}">Instagram</a> &nbsp; <a href="{DISCORD}">Discord</a> &nbsp; <a href="/cloudbot/">Chat commands</a> &nbsp; <a href="{CLAN}">Clan stats and events</a></p>
<p>This is a fan-made site. Old School RuneScape and its item icons belong to Jagex, which does not run or endorse this site. Fonts are built from <a href="https://github.com/RuneStar/fonts">RuneStar fonts</a> (CC0). Colours follow the <a href="https://skelspanels.com/osrs/styleguide/">SkelsPanels OSRS Style Guide</a>.</p>{counter.FOOTER}</div></footer></body></html>'''
    if index:  # /links become relative; the 404 page can appear at any depth, so it keeps full ones
        up = '../' * path.count('/', 1) or './'
        html = re.sub(r'(href|src)="/(?!/)', lambda m: f'{m[1]}="{up}', html)
        if not unlisted: urls.append(SITE + path)
    save(path, html)

def redirect(path, to):
    rel = to if to.startswith('https://') else '../' * path.count('/', 1) + to.lstrip('/')
    save(path, f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>10boot</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={rel}"><p><a href="{rel}">Continue to 10boot.com</a></p></html>')

panel = lambda title, body: f'<section class="panel"><h2 class="title">{title}</h2><div class="body">{body}</div></section>'
btn = lambda text, url, cls='': f'<a class="btn rs {cls}" href="{url}">{text}</a>'
def player(vid, title, lazy=True):
    return f'<a class="video" href="https://www.youtube.com/watch?v={vid}" data-embed="https://www.youtube-nocookie.com/embed/{vid}?autoplay=1" data-title="{h(title)}" aria-label="Play {h(title)}"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt=""{" loading=lazy" if lazy else ""}><span class="play rs">Play</span></a>'
def cell(v):
    pic = f'<img src="https://i.ytimg.com/vi/{v["id"]}/mqdefault.jpg" alt="" loading="lazy">' if v['source'] == 'youtube' else '<span class="clip rs">Twitch clip</span>'
    views = f'{v["views"]:,} views, ' if v['views'] else ''
    return f'<a class="cell" href="/feed/{v["slug"]}/"><span class="video">{pic}</span><b>{h(v["title"])}</b><small>{views}{day(v["date"])}</small></a>'
card = lambda v, n, hidden=False: f'<li data-n="{n}" data-views="{v["views"]}"{" hidden" if hidden else ""}>{cell(v)}</li>'
SORT = '<div class="sort" role="group" aria-label="Sort videos"><button type="button" data-by="new" aria-pressed="true">New</button><button type="button" data-by="views" aria-pressed="false">Popular</button></div>'
SOON = '<div class="soon"><img src="/assets/bootcamp-sticker.webp" width="431" height="394" alt=""><div><p class="rs y">Coming soon</p><p>Clan merch is on its way. Join the Discord to hear about it first.</p>' + btn('Join Discord', DISCORD) + '</div></div>'
# The homepage and the Videos page list full videos only. Shorts, streams and clips keep their own pages, so old links work.
# update_feed.py sets each upload's kind: video, short or stream.
VIDEOS = [v for v in FEED if v.get('kind') == 'video']
# The most viewed videos must be on the home page for the Popular button, even when they are older.
HOME_VIDEOS = 4
top = {v['slug'] for v in sorted(VIDEOS, key=lambda v: -v['views'])[:HOME_VIDEOS]}
home_cards = ''.join(card(v, n, n >= HOME_VIDEOS) for n, v in enumerate(VIDEOS) if n < HOME_VIDEOS or v['slug'] in top)
LEARN = f'''<section class="panel learn" aria-labelledby="learn"><h2 class="title" id="learn">Learn new content</h2><div class="body"><p class="rs">If you're looking to learn new content, check out my videos or read my guides.</p>{btn('Watch my videos', '/feed/')}{btn('Read my guides', 'https://guides.10boot.com/')}</div></section>'''
by_slug = {v['slug']: v for v in FEED}
for label, slug in START_HERE:
    if slug not in by_slug: raise SystemExit(f'START_HERE: no video in data/feed.json has the slug "{slug}" ({label})')
start_cards = ''.join(f'<li><h3 class="rs">{h(label)}</h3>{cell(by_slug[slug])}</li>' for label, slug in START_HERE)

write('/', '10boot OSRS Community Hub', f'''<div class="hero"><div class="in"><div class="pitch"><h1>I'm 10boot!</h1>
<p>I help Old School RuneScape players get into PvM and bossing without the confusion, gatekeeping, or max-gear requirements people think they need.</p>
<nav class="menu links" aria-label="Find me on"><h2>Choose Option</h2><a class="rs" href="{YT}">Watch <span class="n">YouTube</span></a><a class="rs" href="{TW}">Follow <span class="s">Twitch</span></a><a class="rs" href="{DISCORD}">Join <span class="n">Discord</span></a><a class="rs" href="{CLAN}">Visit <span class="i">Bootcamp</span></a></nav></div>
{LEARN}</div></div>
<div class="in">{panel('Start here', f'<ul class="cards picks">{start_cards}</ul>')}
{panel('Latest videos', SORT + f'<ul class="cards" id="videos" data-show="{HOME_VIDEOS}">{home_cards}</ul>' + btn('View all videos', '/feed/'))}
<section class="panel" id="twitch"><h2 class="title">Follow me on Twitch</h2><div class="body prose"><p>I stream learner raids and learn new content on my own account. Learners welcome. Come hang out.</p>{btn('Follow on Twitch', TW)}</div>
<div class="stream"><a class="video" href="{TW}" data-embed="https://player.twitch.tv/?channel=10boottv&amp;{PARENT}" data-chat="https://www.twitch.tv/embed/10boottv/chat?darkpopout&amp;{PARENT}" data-title="10boot on Twitch" aria-label="Play the Twitch stream"><span class="clip rs"></span><span class="play rs">Play stream</span></a><p class="note">Pressing Play loads Twitch, which uses its own cookies.</p></div></section>
<section class="wide flip about discord"><a class="panel" href="{DISCORD}"><img class="photo pix" src="/assets/bootcamp-discord.webp" width="500" height="500" alt="Join the Bootcamp clan and Discord community" loading="lazy"></a>
<div class="panel"><h2 class="title">Join the Discord</h2><div class="body prose"><p>My Discord isn’t just a place to hang out. It’s a place to improve.</p><p>We have dedicated, experienced players that are keen to get you up to scratch and help build up our community! Whether you’re preparing for your first fire cape or learning raids, there are people ready to help.</p>
<p>We also have an active in-game clan, so you’re not stuck playing solo. You can find teams, learn group content, or just play alongside other people working toward the same goals.</p><p>The community is open to everyone. The focus is on helping each other improve without ego or gatekeeping.</p>
<div class="acts">{btn('Join Discord', DISCORD)}{btn('About The Bootcamp', CLAN + '#about-us', 'btn-inv')}</div></div></div></section>
<section class="wide flip about"><div class="panel"><img class="photo" src="/assets/portrait.webp" width="720" height="720" alt="10boot's character, with a moustache and a red jacket" loading="lazy"></div>
<div class="scroll-panel"><div class="body prose"><h2 style="color:var(--jred)">About me</h2><p>I make OSRS PvM guides covering boss mechanics, gear progression, upgrades on a budget, and practical tips that make difficult content feel achievable, even if you're not maxed and not rich.</p>
<p>Most of my content is aimed at beginner and mid-level players who want to learn boss mechanics, improve their fundamentals, and actually enjoy the game instead of feeling stuck or overwhelmed.</p>
<p>Thanks for checking me out!</p></div></div></section>
{panel('Merch', SOON)}</div>''', home=True)

# The privacy page for all three sites. Only the tiny footer link leads here. Update it, and PRIVACY_DATE, when a site
# starts collecting, storing or loading something new. The button works through the nocount cookie, see counter.py.
PRIVACY_DATE = '28 December 2026'
write_to = f'email <a href="mailto:{h(CONTACT)}">{h(CONTACT)}</a>' if CONTACT else f'message me on <a href="{DISCORD}">Discord</a>'
write('/privacy/', 'Privacy', f'''<h1>Privacy</h1><section class="panel"><div class="body prose">
<p>This covers 10boot.com, bootcamp.10boot.com and guides.10boot.com. I'm 10Boot, I run all three, and I decide what they do with your information. To ask about any of it, {write_to}.</p>
<h2>Visit counts</h2><p>I use <a href="https://www.goatcounter.com/privacy">GoatCounter</a> to see which pages people read, so I can make the sites better. It records the page, the site you came from, your browser and device type, screen size, language and country. It doesn't use cookies or store your IP address. I can't tell who you are from it.</p>
<p>You can opt out here. It covers all three sites in this browser, and saves one small cookie to remember your choice.</p>
<div class="acts"><button type="button" class="btn rs btn-inv" id="nocount">Stop counting my visits</button></div><p class="note" id="counted" role="status"></p>
<h2>Your OSRS username</h2><p>When you look up a name in My Bootcamp or the Boss Finder, your browser asks <a href="https://wiseoldman.net/">Wise Old Man</a> for that player's public stats. Wise Old Man may save the name and stats on its own site. I don't receive or keep them.</p>
<p>The name is remembered in your browser so you don't have to type it again. So are any bosses you tick in the Boss Finder. To clear them, press "Not you? Change name" in My Bootcamp and "Forget my name" in the Boss Finder.</p>
<h2>Clan members</h2><p>The Bootcamp site shows clan members' usernames, stats, achievements and competition results from Wise Old Man, as well as Discord events and who hosts them. Some clan photos show usernames too. This is there to show what the clan is up to.</p>
<p>If you'd rather not be on the site, {write_to} and I'll take you off. The site's files are public on GitHub, so older versions can still be seen there.</p>
<h2>Other companies</h2><ul><li>GitHub hosts the sites and <a href="https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages">logs visitors' IP addresses</a> for security.</li>
<li>Video pictures come from YouTube, so Google sees your IP address when they load. The YouTube and Twitch players only load when you press Play. After that, they can use their own cookies.</li>
<li>Links to shops, Discord and other sites take you to places with their own privacy policies. Shops can tell that you came from my affiliate links.</li></ul>
<p>Some of these companies are outside the UK, including in the US.</p>
<h2>If you contact me</h2><p>I use your message and contact details to reply, and keep them only as long as I need them for that.</p>
<h2>Your rights</h2><p>I rely on "legitimate interests" under UK data protection law for the visit counts, clan pages and replies. That means running and improving the sites without getting in the way of your privacy. You can ask for a copy of what I hold about you, ask me to correct or delete it, or object to me using it.</p>
<p>To make a complaint, {write_to}. I'll confirm I've got it within 30 days, look into it and tell you the outcome. You can also complain to the <a href="https://ico.org.uk/make-a-complaint/">Information Commissioner's Office</a>.</p>
<p class="note">Updated {PRIVACY_DATE}.</p></div></section>
<script>{{const b=document.getElementById('nocount'),off=()=>/(^|; )nocount=1/.test(document.cookie),home=/(^|\\.)10boot\\.com$/.test(location.hostname)?';domain=10boot.com':'',
draw=()=>{{b.textContent=off()?'Count my visits again':'Stop counting my visits';document.getElementById('counted').textContent=off()?'Your visits aren\\'t being counted.':''}};
b.onclick=()=>{{document.cookie='nocount=1;path=/;SameSite=Lax;Secure;max-age='+(off()?0:31536000)+home;draw()}};draw()}}</script>''', 'What 10boot.com, Bootcamp and 10Boot Guides do with your information.', unlisted=True)

ROAD = [('Scurrius', 'agJ_R6m0o3k', ['The first real boss on any PvMer’s journey. A great introduction to prayer and movement mechanics. If you’re just getting started, even if you have some high stats already, Scurrius is worth learning!']),
('Moons of Peril', '9CvOElrLTbQ', ['A great introduction to more advanced movement mechanics, a decent money maker, and basically essential content for any ironman in 2026.', 'Check out the Moons of Peril. This is a great step up from Scurrius. It allows you to focus on movement and really develop your skills, no prayer switching required!']),
('Royal Titans', 'vaBPjsuP81M', ['The titans are your first real go at gear switching. My guide includes a minimal switch set up, but as you get more familiar with this boss, bringing bigger switches will get you faster kills.', 'These are also a crucial step for ironmen, unlocking some awesome prayers: Deadeye and Mystic Vigour. They’re even useful on main accounts. The upgraded prayers, Rigour and Augury, from Chambers of Xeric, are super expensive!']),
('Tombs of Amascut', 's-4y_0rO6r4', ['The ultimate learner raid. Deaths are free. You can gradually make it more difficult by slowly adding invocations. You get to choose which boss you fight first.', 'All of these things mean you can crank up the invocations slowly and before you know it you’ll be tackling expert mode raids. You’re in the endgame now!'])]
# Unlisted for now: nothing links here and search engines are asked to skip it.
# To bring it back, add it to NAV and remove unlisted=True.
write('/bossing-roadmap/', 'Bossing Roadmap', '''<h1>Bossing Roadmap</h1><p class="lede">Ready to take your OSRS PvM to the next level? This roadmap will guide you through everything you need to know to get prepped for endgame content. Each guide focuses on practical tips, gear setups, and strategies to help you confidently tackle bosses, whether you’re just starting out or looking to step up your game.</p>
''' + ''.join(f'<section class="panel"><h2 class="title">{i}. {n}</h2><div class="body wide flip"><div class="prose">{"".join(f"<p>{p}</p>" for p in ps)}</div>{player(v, n + " guide")}</div></section>' for i, (n, v, ps) in enumerate(ROAD, 1)), 'Four OSRS bosses to learn in order, from Scurrius to Tombs of Amascut, with a video guide for each.', unlisted=True)

write('/affiliates/', 'Affiliates', f'''<h1>Affiliates</h1><p class="lede">Purchasing from my affiliate links massively helps support the channel. I appreciate it!</p>
<section class="panel aff"><span class="ad">Ad</span><a class="shot" href="{CC}" tabindex="-1" aria-hidden="true"><img class="photo" src="/assets/creator-crafted.webp" width="500" height="500" alt=""></a>
<div class="prose"><h2>Creator Crafted</h2><p class="lede">Awesome OSRS merch made by the community.</p>
<div class="code"><span><small>10% discount code</small><b class="rs">10BOOT</b></span><button type="button" class="btn rs btn-inv" data-copy="10BOOT">Copy code</button></div>{btn('Shop Creator Crafted', CC)}</div></section>
<section class="panel aff rev"><span class="ad">Ad</span><div class="prose"><h2>Natura Pine</h2><p class="lede">Flavoured toothpicks made from natural birch wood.</p>
<div class="code"><span><small>10% discount code</small><b class="rs">Boot</b></span><button type="button" class="btn rs btn-inv" data-copy="Boot">Copy code</button></div><div class="acts">{btn('Shop UK and EU', NATURA_EU)}{btn('Shop US', NATURA_US)}</div></div>
<a class="shot pine" href="{NATURA_EU}" tabindex="-1" aria-hidden="true"><img class="photo" src="/assets/natura-pine.webp" width="1000" height="760" alt=""></a></section>
<section class="panel aff"><span class="ad">Ad</span><a class="shot white" href="{AMAZON}" tabindex="-1" aria-hidden="true"><img class="photo" src="/assets/amazon.webp" width="900" height="506" alt=""></a>
<div class="prose"><h2>My setup on Amazon</h2><p class="lede">Take a look at the peripherals and streaming equipment I use.</p>
<nav class="menu" aria-label="Amazon links"><h3>Choose Option</h3><a class="rs" href="{AMAZON}">Browse <span class="i">My Amazon shop</span></a><a class="rs" href="https://amzn.to/4aPQKcp">View <span class="i">Gaming peripherals</span></a></nav></div></section>
<p class="note">These are affiliate links, so I may earn a commission when you buy through them.</p>''', 'Creator Crafted OSRS merch and Natura Pine toothpicks with 10% off, and the peripherals and streaming equipment 10boot uses.')

reach = f'''<p class="lede">For business enquiries and sponsorship, please contact me via email.</p><p><a href="mailto:{h(CONTACT)}">{h(CONTACT)}</a></p>{btn('Send an email', 'mailto:' + h(CONTACT))}''' if CONTACT else f'<p class="lede">For business enquiries and sponsorship, please message me on Discord.</p>{btn("Join Discord", DISCORD)}'
write('/contact/', 'Contact', f'''<h1>Contact</h1><section class="panel"><div class="body prose">{reach}<p style="margin-top:16px">For help with a boss, or just to chat, <a href="{DISCORD}">come and find us on Discord</a>.</p></div></section>''', 'Contact 10boot about business enquiries and sponsorship.')

write('/merch/', 'Merch', f'<h1>Merch</h1><section class="panel"><div class="body">{SOON}</div></section>', 'Bootcamp clan merch is coming soon.')

CMDS = [('!discord', f'Join the Discord for an awesome community of players. If you’re a noob, grandmaster, or anything in-between, come say hi. <a class="plain" href="{DISCORD}">Join Discord</a>'), ('!youtube', f'Check me out on YouTube for mid-game friendly boss guides, tips and tricks, and more! <a class="plain" href="{YT}">10boot on YouTube</a>'), ('!links', 'Check out all my links on my webpage, <a class="plain" href="/">10boot.com</a>.'), ('!twitch', f'The community is way more active on Twitch. Come hang out. <a class="plain" href="{TW}">10boottv on Twitch</a>'), ('!raffle', 'Join the active raffle.'), ('!quote', 'Trigger a random or specific quote.'), ('!join', 'Join the queue.'), ('!leave', 'Leave the queue.'), ('!vote', 'Register your vote.'), ('!bet', 'Register your bet.'), ('!mybet', 'Check what you have bet on.'), ('!merch', 'Get a link to the merch store.'), ('!redeem', 'Redeem items from the loyalty store through chat.')]
write('/cloudbot/', 'Chat commands', f'<h1>Chat commands</h1><p class="lede">Type these in <a class="plain" href="{TW}">Twitch chat</a> while I’m live.</p><section class="panel"><div class="body"><table><thead><tr><th class="rs" scope="col">Command</th><th class="rs" scope="col">What it does</th></tr></thead><tbody>' + ''.join(f'<tr><td>{c}</td><td>{t}</td></tr>' for c, t in CMDS) + '</tbody></table></div></section>', 'Commands you can use in 10boot’s Twitch chat.')

all_videos = SORT + '<ul class="cards" id="videos">' + ''.join(card(v, n) for n, v in enumerate(VIDEOS)) + '</ul>'
write('/feed/', 'Videos', f'<h1>Videos</h1><section class="panel"><div class="body">{all_videos}</div></section>', 'Every full-length 10boot OSRS video.')
for n, v in enumerate(FEED):
    yt = v['source'] == 'youtube'; link = quote(f'{SITE}/feed/{v["slug"]}/', ''); t = v['title']; img = None
    if yt:
        media, src, img = player(v['id'], t, False), f'https://www.youtube.com/watch?v={v["id"]}', f'https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg'
    else:
        src = f'{TW}/clip/{v["id"]}'
        media = f'<a class="video" href="{src}" data-embed="https://clips.twitch.tv/embed?clip={v["id"]}&amp;parent=10boot.com&amp;parent=www.10boot.com&amp;autoplay=true" data-title="{h(t)}" aria-label="Play {h(t)}"><span class="clip rs"></span><span class="play rs">Play clip</span></a>'
    share = [('X', f'https://x.com/intent/post?url={link}&amp;text={quote(t)}'), ('Facebook', f'https://www.facebook.com/sharer/sharer.php?u={link}'), ('Reddit', f'https://www.reddit.com/submit?url={link}&amp;title={quote(t)}')]
    near = [(l, FEED[i]) for l, i in (('Newer', n - 1), ('Older', n + 1)) if 0 <= i < len(FEED)]
    seen = f"{v['views']:,} views, " if v['views'] else ''
    write(f'/feed/{v["slug"]}/', t, f'''<section class="panel"><div class="body">{media}<h1 class="vt">{h(t)}</h1><p class="note">{seen}{day(v['date'])}</p>
<div class="acts">{btn('Watch on ' + ('YouTube' if yt else 'Twitch'), src)}<button type="button" class="btn rs btn-inv" data-copy>Copy link</button>{''.join(btn('Share on ' + a, u, 'btn-inv') for a, u in share)}</div></div></section>
<nav class="pn" aria-label="More videos" style="margin-top:24px">{''.join(f'<a class="plain" href="/feed/{w["slug"]}/">{l}: {h(w["title"])}</a>' for l, w in near)}<a class="plain" href="/feed/">All videos</a></nav>''', f'{t}. An OSRS {"video" if yt else "clip"} by 10boot.', img)

redirect('/home/', '/'); redirect('/merch/5670542/', '/merch/'); redirect('/the-bootcamp/', CLAN + '#about-us'); redirect('/chatbot/', '/cloudbot/'); redirect('/tip/', '/')
write('/404.html', 'Page not found', f'''<h1>Nothing interesting happens.</h1><p class="lede">That page isn’t here any more. These might be what you were after.</p><section class="panel"><div class="body acts">{btn('Home', '/')}{btn('Videos', '/feed/')}{btn('Join Discord', DISCORD)}</div></section>
<script>{{const here=location.pathname.replace(/\\/+$/,''),p=here.toLowerCase(),m=p.match(/^\\/10boottv1?(\\/.*)?$/);if(m)location.replace((m[1]||'')+'/');else if(p!==here)location.replace(p+'/')}}</script>''', index=False)
# Browsers keep files for 10 minutes, so a new page could be shown with an old style file.
# Each address carries a fingerprint of the file, so a changed file is always fetched again.
def stamp(path, pattern):
    def one(m):
        f = OUT + m[2] if m[2].startswith('/') else os.path.join(os.path.dirname(path), m[2])
        return f'{m[1]}{m[2]}?v={hashlib.md5(open(f, "rb").read()).hexdigest()[:8]}{m[3]}'
    text = open(path, encoding='utf-8').read()
    open(path, 'w', encoding='utf-8').write(re.sub(pattern, one, text))
for f in glob.glob(OUT + '/**/*.css', recursive=True): stamp(f, r'(url\()([^)?:]+\.(?:png|webp))(\))')
for f in glob.glob(OUT + '/**/*.html', recursive=True): stamp(f, r'((?:href|src)=")([^"?:]+\.(?:css|js))(")')
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nDisallow:\nSitemap: {SITE}/sitemap.xml\n')
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>\n')
print(f'Built {len(urls)} pages')
