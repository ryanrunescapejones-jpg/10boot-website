// Click-to-play videos and Twitch stream, New/Popular sorting, copy link and phone menu. Nothing loads from Twitch before a click.
document.addEventListener('click', e => {
  const v = e.target.closest('a[data-embed]');
  if (v && !e.ctrlKey && !e.metaKey && !e.shiftKey) {
    e.preventDefault();
    const f = document.createElement('iframe');
    f.src = v.dataset.embed; f.title = v.dataset.title;
    f.allow = 'autoplay; encrypted-media; fullscreen; picture-in-picture'; f.allowFullscreen = true;
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    const box = document.createElement('div'); box.className = 'video'; box.append(f);
    if (v.dataset.chat) {
      const chat = document.createElement('iframe'); chat.src = v.dataset.chat; chat.title = 'Twitch chat'; chat.height = 430;
      const wide = document.createElement('div'), side = document.createElement('div');
      wide.className = 'wide'; side.className = 'chatbox'; side.append(chat); wide.append(box, side); v.replaceWith(wide);
    } else v.replaceWith(box);
    f.focus();
  }
  const s = e.target.closest('.sort button');
  if (s) {
    const list = document.getElementById('videos'), max = +list.dataset.show || Infinity;
    s.parentElement.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b === s));
    [...list.children].sort((a, b) => s.dataset.by === 'views' ? b.dataset.views - a.dataset.views : a.dataset.n - b.dataset.n)
      .forEach((li, i) => { li.hidden = i >= max; list.append(li); });
  }
  const c = e.target.closest('[data-copy]');
  if (c) {
    const label = c.dataset.label ||= c.textContent;
    navigator.clipboard?.writeText(c.dataset.copy || location.href.split('#')[0]).then(() => { c.textContent = 'Copied'; setTimeout(() => c.textContent = label, 2500); });
  }
});
const bar=document.querySelector('.bar'),burger=bar.querySelector('.burger'),menu=o=>{bar.classList.toggle('open',o);burger.setAttribute('aria-expanded',o)};
document.addEventListener('click',e=>menu(burger.contains(e.target)&&!bar.classList.contains('open')));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&bar.classList.contains('open')){menu(false);burger.focus()}});
