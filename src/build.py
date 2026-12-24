"""Builds 10boot.com into ../site. Run from any folder: python3 src/build.py (no extra packages needed).
Page wording is below. Videos are in data/feed.json. Links are written relative to each page, so the
site works at 10boot.com and at a preview address in a subfolder.
The contact address comes from the CONTACT_EMAIL setting; without it, pages point to Discord instead."""
import json, os, re, shutil
from html import escape as h
from urllib.parse import quote
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SITE, OUT = 'https://10boot.com', '../site'
DISCORD = 'https://discord.com/invite/3hx3jBcs7Z'
STREAMLABS = 'https://streamlabs.com/10boottv1'
CC, AMAZON = 'https://creatorcrafted.com/?ref=10boot', 'https://www.amazon.co.uk/shop/10bootosrs'
CLAN = 'https://bootcamp.10boot.com/'
YT, TW = 'https://www.youtube.com/@10boot', 'https://www.twitch.tv/10boottv'
TT, IG = 'https://www.tiktok.com/@10bootosrs', 'https://www.instagram.com/10boot_osrs/'
CONTACT = os.environ.get('CONTACT_EMAIL', '').strip()
DESC = 'Guides, tips and tricks, streams, a Discord community and an in-game clan. Old School RuneScape PvM content for the average dude.'
NAV = [('Home', '/'), ('The Bootcamp', '/the-bootcamp/'), ('Bossing Roadmap', '/bossing-roadmap/'), ('Videos', '/feed/'), ('Affiliates', '/affiliates/'), ('Merch', '/merch/'), ('Contact', '/contact/')]
FEED = sorted(json.load(open('data/feed.json')), key=lambda v: v['date'], reverse=True)
MONTHS = 'January February March April May June July August September October November December'.split()
day = lambda d: f"{int(d[8:])} {MONTHS[int(d[5:7]) - 1]} {d[:4]}"
shutil.rmtree(OUT, ignore_errors=True); shutil.copytree('assets', OUT + '/assets')
urls = []

def save(path, html):
    f = OUT + (path + 'index.html' if path.endswith('/') else path)
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(html)

def write(path, title, body, desc=DESC, image=None, index=True, home=False):
    head_title = title if '10boot' in title.lower() else f'{title} - 10boot'
    nav = ''.join(f'<li><a class="rs" href="{u}"{" aria-current=page" if u == path else ""}>{n}</a></li>' for n, u in NAV)
    html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{h(head_title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{h(desc)}">
<link rel="icon" href="/assets/favicon.png" type="image/png"><meta name="theme-color" content="#3a3329">
{f'<link rel="canonical" href="{SITE}{path}">' if index else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="10boot OSRS"><meta property="og:title" content="{h(head_title)}"><meta property="og:description" content="{h(desc)}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{image or SITE + '/assets/social.png'}"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/clan-style.css"><link rel="stylesheet" href="/assets/site.css"><script src="/assets/site.js" defer></script></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><div class="in"><a href="/"><img class="me" src="/assets/avatar.webp" width="40" height="40" alt=""><b class="rs">10Boot OSRS</b></a><button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><i></i></button><nav id="nav" aria-label="Main"><ul>{nav}</ul></nav></div></header>
<main id="main">{body if home else f'<div class="in page">{body}</div>'}</main>
<footer><div class="in"><p><a href="{YT}">YouTube</a> &nbsp; <a href="{TW}">Twitch</a> &nbsp; <a href="{TT}">TikTok</a> &nbsp; <a href="{IG}">Instagram</a> &nbsp; <a href="{DISCORD}">Discord</a> &nbsp; <a href="/cloudbot/">Chat commands</a> &nbsp; <a href="{CLAN}">Clan stats and events</a></p>
<p>This is a fan-made site. Old School RuneScape and its item icons belong to Jagex, which does not run or endorse this site. Fonts are built from <a href="https://github.com/RuneStar/fonts">RuneStar fonts</a> (CC0). Colours follow the <a href="https://skelspanels.com/osrs/styleguide/">SkelsPanels OSRS Style Guide</a>.</p></div></footer></body></html>'''
    if index:  # /links become relative; the 404 page can appear at any depth, so it keeps full ones
        up = '../' * path.count('/', 1) or './'
        html = re.sub(r'(href|src)="/(?!/)', lambda m: f'{m[1]}="{up}', html)
        urls.append(SITE + path)
    save(path, html)

def redirect(path, to):
    rel = '../' * path.count('/', 1) + to.lstrip('/')
    save(path, f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>10boot</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={rel}"><p><a href="{rel}">Continue to 10boot.com</a></p></html>')

panel = lambda title, body: f'<section class="panel"><h2 class="title">{title}</h2><div class="body">{body}</div></section>'
btn = lambda text, url, cls='': f'<a class="btn rs {cls}" href="{url}">{text}</a>'
def player(vid, title, lazy=True):
    return f'<a class="video" href="https://www.youtube.com/watch?v={vid}" data-embed="https://www.youtube-nocookie.com/embed/{vid}?autoplay=1" data-title="{h(title)}" aria-label="Play {h(title)}"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt=""{" loading=lazy" if lazy else ""}><span class="play rs">Play</span></a>'
def card(v, n, hidden=False):
    pic = f'<img src="https://i.ytimg.com/vi/{v["id"]}/mqdefault.jpg" alt="" loading="lazy">' if v['source'] == 'youtube' else '<span class="clip rs">Twitch clip</span>'
    views = f'{v["views"]:,} views, ' if v['views'] else ''
    return f'<li data-n="{n}" data-views="{v["views"]}"{" hidden" if hidden else ""}><a class="cell" href="/feed/{v["slug"]}/"><span class="video">{pic}</span><b>{h(v["title"])}</b><small>{views}{day(v["date"])}</small></a></li>'
SORT = '<div class="sort" role="group" aria-label="Sort videos"><button type="button" data-by="new" aria-pressed="true">New</button><button type="button" data-by="views" aria-pressed="false">Popular</button></div>'
STICKER = '<div class="stick"><img class="photo" src="/assets/bootcamp-sticker.webp" width="431" height="394" alt="Holographic sticker of a pair of brown boots above the word Bootcamp"><div class="prose">{}</div></div>'
# The most viewed videos must be on the home page for the Popular button, even when they are older.
top = {v['slug'] for v in sorted(FEED, key=lambda v: -v['views'])[:12]}
home_cards = ''.join(card(v, n, n >= 12) for n, v in enumerate(FEED) if n < 12 or v['slug'] in top)
sponsor = f'please contact <a href="mailto:{h(CONTACT)}">{h(CONTACT)}</a>' if CONTACT else f'please <a href="{DISCORD}">message me on Discord</a>'

write('/', '10boot OSRS Community Hub', f'''<div class="hero"><div class="in"><div class="pitch"><h1>I'm 10boot!</h1>
<p>I help Old School RuneScape players get into PvM and bossing without the confusion, gatekeeping, or max-gear requirements people think they need.</p>
<nav class="menu links" aria-label="Find me on"><h2>Choose Option</h2><a class="rs" href="{YT}">Watch <span class="n">YouTube</span></a><a class="rs" href="{TW}">Follow <span class="s">Twitch</span></a><a class="rs" href="{TT}">Follow <span class="i">TikTok</span></a><a class="rs" href="{IG}">Follow <span class="i">Instagram</span></a><a class="rs" href="{DISCORD}">Join <span class="n">Discord</span></a></nav></div></div></div>
<div class="in"><section class="panel live" id="live" hidden><h2 class="title">Live now on Twitch</h2><div class="body"><div class="wide"><div class="video"></div><div class="chatbox"></div></div></div></section>
<section class="wide"><div class="panel"><h2 class="title">Start here</h2><div class="body">{player('veT6AKzX0nU', 'Give Me 13 Minutes - You’ll See OSRS PvM Differently', False)}<p style="margin-top:12px">Give Me 13 Minutes - You’ll See OSRS PvM Differently</p></div></div>
<div class="scroll-panel"><div class="body prose"><h2 style="color:var(--jred)">About me</h2><p>Most of my content is aimed at beginner and mid-level players who want to learn boss mechanics, improve their fundamentals, and actually enjoy the game instead of feeling stuck or overwhelmed.</p>
<p>I make OSRS PvM guides covering boss mechanics, gear progression, upgrades on a budget, and practical tips that make difficult content feel achievable, even if you’re not maxed and not rich.</p>
<p>My goal is to explain things in the simplest, most accessible way possible so you can improve faster, build confidence, and start taking on content you might not have thought was possible before.</p><p>Thanks for checking me out!</p></div></div></section>
{panel('Latest videos', SORT + f'<ul class="cards" id="videos" data-show="12">{home_cards}</ul>' + btn('View all videos', '/feed/'))}
<section class="wide flip"><a class="panel" href="{DISCORD}"><img class="photo pix" src="/assets/bootcamp-discord.webp" width="500" height="500" alt="Join the Bootcamp clan and Discord community" loading="lazy"></a>
<div class="panel"><h2 class="title">Join the Discord</h2><div class="body prose"><p>My Discord isn’t just a place to hang out. It’s a place to improve.</p><p>We have dedicated, experienced players that are keen to get you up to scratch and help build up our community! Whether you’re preparing for your first fire cape or learning raids, there are people ready to help.</p>
<p>We also have an active in-game clan, so you’re not stuck playing solo. You can find teams, learn group content, or just play alongside other people working toward the same goals.</p><p>The community is open to everyone. The focus is on helping each other improve without ego or gatekeeping.</p>
<div class="acts">{btn('Join Discord', DISCORD)}{btn('About The Bootcamp', '/the-bootcamp/', 'btn-inv')}</div></div></div></section>
<section class="wide"><div class="panel"><h2 class="title">Affiliate links</h2><div class="body prose"><p>Purchasing from my affiliate links massively helps support the channel. I appreciate it!</p>
<div class="acts">{btn('Gaming peripherals', 'https://amzn.to/4aPQKcp')}{btn('Creator Crafted', CC)}</div><p>Use the code <b>10BOOT</b> for 10% off at Creator Crafted.</p><p>If you're interested in sponsoring me, {sponsor}.</p></div></div>
<a class="panel" href="{CC}"><img class="photo" src="/assets/creator-crafted-code.webp" width="500" height="500" alt="Creator Crafted, 10% discount code 10BOOT" loading="lazy"></a></section>
{panel('Merch', STICKER.format(f'<h2>Bootcamp Clan Sticker</h2><p>A holographic vinyl sticker of the clan boots, $6.10.</p>{btn("See the sticker", "/merch/5670542/")}'))}</div>''', home=True)

GALLERY = [('nightmare', 'The gang at Nightmare', 640, 347), ('gwd', 'Big GWD Sesh', 640, 382), ('inferno', 'WhyteLotus Inferno!', 640, 438), ('fashionscape', 'Fashionscape Competition', 640, 373), ('hueycoatl', 'Hueycoatl Mass', 640, 382), ('hardest-boss', "OSRS's Hardest Boss", 640, 295), ('woodcutting', '99 Woodcutting Party!', 640, 382)]
pics = ''.join(f'<figure><a href="/assets/gallery-{s}.webp"><img class="photo" src="/assets/gallery-{s}-small.webp" width="{w}" height="{t}" alt="{h(c)}" loading="lazy"></a><figcaption>{h(c)}</figcaption></figure>' for s, c, w, t in GALLERY)
write('/the-bootcamp/', 'The Bootcamp', f'''<div class="panel"><img class="photo pix" src="/assets/welcome-to-the-bootcamp.webp" width="601" height="338" alt="Welcome to The Bootcamp"></div>
<section class="wide" style="margin-top:28px"><div class="panel"><div class="body prose"><h1>Your friendly OSRS PvM hub</h1><p class="lede">Looking to get into group PvM without the elitism, toxicity, or intimidation? You’ve found the right place. The Bootcamp is all about helping players of all skill levels experience the real fun of Old School RuneScape bossing; learning together, and having a good time while doing it.</p>
<div class="acts">{btn('Join our Discord', DISCORD)}{btn('Clan stats and events', CLAN, 'btn-inv')}</div>
<h2>Who we are</h2><p>We’re a community built for anyone that wants to get stuck in. Whether you’re new to PvM or just want a friendly crew to tackle bosses with, The Bootcamp is designed to be accessible, supportive, and fun. No gatekeeping, no judgment, just a place to grow your OSRS skills at your own pace.</p>
<h2>What we offer</h2><ul><li><b>Beginner-friendly raids and bossing events.</b> Our “Teachers” are volunteers who guide you through content without carrying you or making you feel silly for asking questions.</li><li><b>Active Discord community.</b> Get tips, share your achievements, or just hang out while playing. Everyone’s welcome.</li><li><b>Support for all levels.</b> Whether you’re after your first Fire Cape or learning to solo Theatre of Blood, we celebrate all milestones.</li></ul>
<h2>How to get started</h2><ul><li>Verify on our Discord so you’re ready to access all channels.</li><li>Introduce yourself in the introductions channel. Tell us who you are, your OSRS story, and what you’re excited to learn.</li><li>Set your roles to get notified about events, raids, and updates.</li><li>Jump in, ask questions, and get involved!</li></ul>
<h2>Our philosophy</h2><ul><li>Be kind, willing to learn, and willing to help others!</li><li>Respect everyone’s journey. Some achievements are small, some are huge, but they all matter.</li><li>Watch guides or prep before events so we can make the most of our time together.</li><li>Above all: have fun!</li></ul>
<h2>Why join?</h2><ul><li>Learn PvM in a safe, friendly environment without judgment.</li><li>Gain access to a network of players who actually want to help you improve.</li><li>Participate in events, raids, and community challenges with zero elitism.</li><li>Connect with people who genuinely enjoy Old School RuneScape, from casual gamers to endgame grandmasters.</li></ul>
<p>We’re here to make PvM approachable, rewarding, and fun. If you’ve been waiting for a community that actually cares about helping you learn and grow, The Bootcamp is your crew.</p><p>Join us today and experience OSRS PvM the way it was meant to be: friendly, fun, and totally stress-free.</p>{btn('Click here to join!', DISCORD)}</div></div>
<div class="panel"><h2 class="title">Clan photos</h2><div class="body gal">{pics}</div></div></section>''', 'A friendly Old School RuneScape PvM community for every skill level. Beginner raids, bossing events and an active Discord, with no gatekeeping.', SITE + '/assets/welcome-to-the-bootcamp.webp')

ROAD = [('Scurrius', 'agJ_R6m0o3k', ['The first real boss on any PvMer’s journey. A great introduction to prayer and movement mechanics. If you’re just getting started, even if you have some high stats already, Scurrius is worth learning!']),
('Moons of Peril', '9CvOElrLTbQ', ['A great introduction to more advanced movement mechanics, a decent money maker, and basically essential content for any ironman in 2026.', 'Check out the Moons of Peril. This is a great step up from Scurrius. It allows you to focus on movement and really develop your skills, no prayer switching required!']),
('Royal Titans', 'vaBPjsuP81M', ['The titans are your first real go at gear switching. My guide includes a minimal switch set up, but as you get more familiar with this boss, bringing bigger switches will get you faster kills.', 'These are also a crucial step for ironmen, unlocking some awesome prayers: Deadeye and Mystic Vigour. They’re even useful on main accounts. The upgraded prayers, Rigour and Augury, from Chambers of Xeric, are super expensive!']),
('Tombs of Amascut', 's-4y_0rO6r4', ['The ultimate learner raid. Deaths are free. You can gradually make it more difficult by slowly adding invocations. You get to choose which boss you fight first.', 'All of these things mean you can crank up the invocations slowly and before you know it you’ll be tackling expert mode raids. You’re in the endgame now!'])]
write('/bossing-roadmap/', 'Bossing Roadmap', '''<h1>Bossing Roadmap</h1><p class="lede">Ready to take your OSRS PvM to the next level? This roadmap will guide you through everything you need to know to get prepped for endgame content. Each guide focuses on practical tips, gear setups, and strategies to help you confidently tackle bosses, whether you’re just starting out or looking to step up your game.</p>
''' + ''.join(f'<section class="panel"><h2 class="title">{i}. {n}</h2><div class="body wide flip"><div class="prose">{"".join(f"<p>{p}</p>" for p in ps)}</div>{player(v, n + " guide")}</div></section>' for i, (n, v, ps) in enumerate(ROAD, 1)), 'Four OSRS bosses to learn in order, from Scurrius to Tombs of Amascut, with a video guide for each.')

write('/affiliates/', 'Affiliates', f'''<h1>Affiliates</h1><p class="lede">Purchasing from my affiliate links massively helps support the channel. I appreciate it!</p>
<section class="two"><div class="panel"><h2 class="title">Creator Crafted</h2><div class="body prose"><a href="{CC}"><img class="photo" src="/assets/creator-crafted-code.webp" width="500" height="500" alt="Creator Crafted, 10% discount code 10BOOT"></a><p style="margin-top:12px">Awesome OSRS merch made by the community. Use the code <b>10BOOT</b> for 10% off.</p>{btn('Shop Creator Crafted', CC)}</div></div>
<div class="panel"><h2 class="title">Amazon</h2><div class="body prose"><a href="{AMAZON}"><img class="photo" src="/assets/amazon.webp" width="900" height="506" alt="Amazon"></a><p style="margin-top:12px">Take a look at the peripherals and streaming equipment I use.</p><div class="acts">{btn('See my Amazon shop', AMAZON)}{btn('Gaming peripherals', 'https://amzn.to/4aPQKcp', 'btn-inv')}</div></div></div></section>''', 'Creator Crafted OSRS merch with 10% off, and the peripherals and streaming equipment 10boot uses.')

reach = f'''<p class="lede">For business enquiries and sponsorship, please contact me via email.</p><p><a href="mailto:{h(CONTACT)}">{h(CONTACT)}</a></p>{btn('Send an email', 'mailto:' + h(CONTACT))}''' if CONTACT else f'<p class="lede">For business enquiries and sponsorship, please message me on Discord.</p>{btn("Join Discord", DISCORD)}'
write('/contact/', 'Contact', f'''<h1>Contact</h1><section class="panel"><div class="body prose">{reach}<p style="margin-top:16px">For help with a boss, or just to chat, <a href="{DISCORD}">come and find us on Discord</a>.</p></div></section>''', 'Contact 10boot about business enquiries and sponsorship.')

write('/merch/', 'Merch', f'<h1>Merch</h1><section class="panel"><div class="body">{STICKER.format("<h2>Bootcamp Clan Sticker</h2><p>$6.10</p>" + btn("See the sticker", "/merch/5670542/"))}</div></section>', 'Bootcamp clan merch.')
write('/merch/5670542/', 'Bootcamp Clan Sticker', f'''<h1>Bootcamp Clan Sticker</h1><section class="panel"><div class="body">{STICKER.format(f"""<p class="rs y">$6.10</p><p>Add some sparkle to your life with these holographic stickers. Made from high-quality vinyl, they’re easy to peel and stick, and their adhesive backing ensures long-lasting durability. The unique holographic effect catches the light in a mesmerizing way, making them the ultimate eye-catcher.</p>
<ul><li>Size: 3″×3″</li><li>Hot-embossed, which creates a deep 3D pattern</li><li>Durable vinyl, suitable for indoor use only</li><li>Fast and easy bubble-free application</li></ul>{btn("Buy on Streamlabs", STREAMLABS + "/merch/5670542")}""")}</div></section>''', 'A holographic 3 inch vinyl sticker of the Bootcamp clan boots.', SITE + '/assets/bootcamp-sticker.webp')
write('/tip/', 'Tip', f'''<h1>Leave a tip</h1><section class="panel"><div class="body prose"><p class="lede">Tips help support the channel. Thank you!</p><p>Payments are handled by Streamlabs, through PayPal.</p>{btn('Tip on Streamlabs', STREAMLABS + '/tip')}</div></section>''', 'Support 10boot with a tip through Streamlabs.')

CMDS = [('!discord', f'Join the Discord for an awesome community of players. If you’re a noob, grandmaster, or anything in-between, come say hi. <a class="plain" href="{DISCORD}">Join Discord</a>'), ('!youtube', f'Check me out on YouTube for mid-game friendly boss guides, tips and tricks, and more! <a class="plain" href="{YT}">10boot on YouTube</a>'), ('!links', 'Check out all my links on my webpage, <a class="plain" href="/">10boot.com</a>.'), ('!twitch', f'The community is way more active on Twitch. Come hang out. <a class="plain" href="{TW}">10boottv on Twitch</a>'), ('!raffle', 'Join the active raffle.'), ('!quote', 'Trigger a random or specific quote.'), ('!join', 'Join the queue.'), ('!leave', 'Leave the queue.'), ('!vote', 'Register your vote.'), ('!bet', 'Register your bet.'), ('!mybet', 'Check what you have bet on.'), ('!merch', 'Get a link to the merch store.'), ('!redeem', 'Redeem items from the loyalty store through chat.')]
write('/cloudbot/', 'Chat commands', f'<h1>Chat commands</h1><p class="lede">Type these in <a class="plain" href="{TW}">Twitch chat</a> while I’m live.</p><section class="panel"><div class="body"><table><thead><tr><th class="rs" scope="col">Command</th><th class="rs" scope="col">What it does</th></tr></thead><tbody>' + ''.join(f'<tr><td>{c}</td><td>{t}</td></tr>' for c, t in CMDS) + '</tbody></table></div></section>', 'Commands you can use in 10boot’s Twitch chat.')

write('/feed/', 'Videos and clips', f'<h1>Videos and clips</h1><section class="panel"><div class="body">{SORT}<ul class="cards" id="videos">{"".join(card(v, n) for n, v in enumerate(FEED))}</ul></div></section>', 'Every 10boot OSRS video, stream and clip.')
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

redirect('/home/', '/'); redirect('/chatbot/', '/cloudbot/')
write('/404.html', 'Page not found', f'''<h1>Nothing interesting happens.</h1><p class="lede">That page isn’t here any more. These might be what you were after.</p><section class="panel"><div class="body acts">{btn('Home', '/')}{btn('Videos', '/feed/')}{btn('Join Discord', DISCORD)}</div></section>
<script>{{const here=location.pathname.replace(/\\/+$/,''),p=here.toLowerCase(),m=p.match(/^\\/10boottv1?(\\/.*)?$/);if(m)location.replace((m[1]||'')+'/');else if(p!==here)location.replace(p+'/')}}</script>''', index=False)
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nDisallow:\nSitemap: {SITE}/sitemap.xml\n')
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>\n')
print(f'Built {len(urls)} pages')
