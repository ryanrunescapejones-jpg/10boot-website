// Click-to-play videos, New/Popular sorting, copy link, phone menu, and the Twitch player when the stream is live.
document.addEventListener('click', e => {
  const v = e.target.closest('a[data-embed]');
  if (v && !e.ctrlKey && !e.metaKey && !e.shiftKey) {
    e.preventDefault();
    const f = document.createElement('iframe');
    f.src = v.dataset.embed; f.title = v.dataset.title;
    f.allow = 'autoplay; encrypted-media; fullscreen; picture-in-picture'; f.allowFullscreen = true;
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    const box = document.createElement('div'); box.className = 'video'; box.append(f);
    v.replaceWith(box); f.focus();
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
const live = document.getElementById('live');
if (live && /10boot\.com$/.test(location.hostname)) {
  const s = document.createElement('script'); s.src = 'https://player.twitch.tv/js/embed/v1.js'; s.async = true;
  s.onload = () => {
    const probe = document.createElement('div'); probe.id = 'probe'; probe.setAttribute('aria-hidden', 'true'); document.body.append(probe);
    const p = new Twitch.Player('probe', { channel: '10boottv', width: 420, height: 320, muted: true, autoplay: false, parent: [location.hostname] });
    p.addEventListener(Twitch.Player.ONLINE, () => {
      if (!live.hidden) return;
      const q = 'parent=' + location.hostname;
      live.querySelector('.video').innerHTML = `<iframe title="10boot live on Twitch" allowfullscreen src="https://player.twitch.tv/?channel=10boottv&muted=true&${q}"></iframe>`;
      live.querySelector('.chatbox').innerHTML = `<iframe title="Twitch chat" height="430" src="https://www.twitch.tv/embed/10boottv/chat?darkpopout&${q}"></iframe>`;
      live.hidden = false; probe.remove();
    });
    setTimeout(() => probe.remove(), 30000);
  };
  document.head.append(s);
}
const bar=document.querySelector('.bar'),burger=bar.querySelector('.burger'),menu=o=>{bar.classList.toggle('open',o);burger.setAttribute('aria-expanded',o)};
document.addEventListener('click',e=>menu(burger.contains(e.target)&&!bar.classList.contains('open')));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&bar.classList.contains('open')){menu(false);burger.focus()}});
