"""Adds new YouTube videos to data/feed.json and refreshes recent view counts.
YouTube's public feed lists the 15 newest uploads. Exits without changes if it can't be read."""
import json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET
os.chdir(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://www.youtube.com/feeds/videos.xml?channel_id=UCKsNr9yx9iMZQFt0VG3u4eA'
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

if __name__ == '__main__':
    feed = json.load(open('data/feed.json'))
    try:
        new = merge(urllib.request.urlopen(URL, timeout=30).read(), feed)
    except Exception as e:
        print('::warning::Could not read the YouTube feed, keeping the saved videos:', e); sys.exit()
    json.dump(new + feed, open('data/feed.json', 'w'), ensure_ascii=False, indent=0)
    if new: open('../.new-videos', 'w').write('yes')
    print(len(new), 'new videos')
