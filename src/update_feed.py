"""Adds new YouTube videos to data/feed.json, refreshes view counts, and sorts videos by kind.
YouTube's public feed lists the 15 newest uploads. Exits without changes if it can't be read.
Each YouTube video gets a kind: video, short or stream. The site's Latest and Popular lists show
only kind "video", so a video that couldn't be checked yet stays out until a later run."""
import json, os, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CHANNEL = 'KsNr9yx9iMZQFt0VG3u4eA'
URL = 'https://www.youtube.com/feeds/videos.xml?channel_id=UC' + CHANNEL
# YouTube keeps automatic playlists of full videos and Shorts, newest and most viewed. They are not documented.
# There is none for streams on this channel, so check() finds those.
LISTS = {'UULF': 'video', 'UULP': 'video', 'UUSH': 'short', 'UUPS': 'short'}
A, Y, M = '{http://www.w3.org/2005/Atom}', '{http://www.youtube.com/xml/schemas/2015}', '{http://search.yahoo.com/mrss/}'

def merge(xml, feed):
    known = {v['id']: v for v in feed}; new = []
    for e in ET.fromstring(xml).findall(A + 'entry'):
        vid, title = e.findtext(Y + 'videoId'), e.findtext(A + 'title')
        stats = e.find(f'.//{M}statistics'); views = int(stats.get('views', 0)) if stats is not None else 0
        if vid in known:
            known[vid]['views'] = max(views, known[vid]['views']); known[vid]['title'] = title
        else:
            slug = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')[:50].strip('-')
            new.append(dict(source='youtube', id=vid, date=e.findtext(A + 'published')[:10], views=views, title=title, slug=f'{vid}-{slug}'))
    return new

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'en'}), timeout=20)

def check(vid):
    """Kind of one video from its own pages, or None if YouTube doesn't say."""
    try:
        if '/shorts/' in get('https://www.youtube.com/shorts/' + vid).geturl(): return 'short'
        live = re.search(r'"isLiveContent":(true|false)', get('https://www.youtube.com/watch?v=' + vid).read().decode('utf-8', 'replace'))
        return live and ('stream' if live[1] == 'true' else 'video')
    except Exception:
        return None

def sort_kinds(feed):
    """Fills in missing kinds. Returns how many were added."""
    kinds = {}
    for prefix, kind in LISTS.items():
        try:
            xml = get('https://www.youtube.com/feeds/videos.xml?playlist_id=' + prefix + CHANNEL).read()
            merge(xml, feed)  # for the view counts
            found = [e.findtext(Y + 'videoId') for e in ET.fromstring(xml).findall(A + 'entry')]
            kinds.update(dict.fromkeys(found, kind)); print(prefix, kind, len(found))
        except Exception as e:
            print(f'::warning::Could not read the {kind} list {prefix}:', e)
    todo = [v for v in feed if v['source'] == 'youtube' and not v.get('kind')]
    with ThreadPoolExecutor(4) as pool:
        for v, kind in zip(todo, pool.map(lambda v: kinds.get(v['id']) or check(v['id']), todo)):
            if kind: v['kind'] = kind
            print(kind, 'list' if v['id'] in kinds else 'page', v['id'], v['title'])
    return sum('kind' in v for v in todo)

if __name__ == '__main__':
    feed = json.load(open('data/feed.json'))
    try:
        new = merge(urllib.request.urlopen(URL, timeout=30).read(), feed)
    except Exception as e:
        print('::warning::Could not read the YouTube feed, keeping the saved videos:', e); sys.exit()
    feed = new + feed
    sorted_now = sort_kinds(feed)
    json.dump(feed, open('data/feed.json', 'w'), ensure_ascii=False, indent=0)
    if new or sorted_now: open('../.new-videos', 'w').write('yes')
    print(len(new), 'new videos')
