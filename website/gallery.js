/* Page gallery shared by index.html (marketing review) and dev.html (/dev, body data-mode="dev").
   The page list lives in /pages.json (format: CLAUDE.md, Deploy checklist).
   Thumbnails come from tools/index-thumbs.py, run by .github/workflows/thumbs.yml on every push. */
(function () {
  const STATUS = {
    review:   { label: 'รอรีวิว',     cls: 'st-review' },
    changes:  { label: 'กำลังแก้',    cls: 'st-changes' },
    approved: { label: 'อนุมัติแล้ว', cls: 'st-approved' },
    live:     { label: 'ขึ้นจริงแล้ว', cls: 'st-live' }
  };
  const TYPE = { landing: 'Landing page', system: 'หน้าระบบ' };
  const MONTHS = ['ม.ค.','ก.พ.','มี.ค.','เม.ย.','พ.ค.','มิ.ย.','ก.ค.','ส.ค.','ก.ย.','ต.ค.','พ.ย.','ธ.ค.'];
  const NEW_DAYS = 3;
  const DEV = document.body.dataset.mode === 'dev';
  const ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg>';

  const $ = id => document.getElementById(id);
  const root = $('pages'), chipsEl = $('chips'), sortEl = $('sort');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const parse = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
  const fmt = s => { const d = parse(s); return d.getDate() + ' ' + MONTHS[d.getMonth()] + ' ' + d.getFullYear(); };
  const isNew = s => (Date.now() - parse(s).getTime()) / 864e5 < NEW_DAYS;
  const main = p => p.th || p.en;
  const slug = p => main(p).replace('/pages/', '').replace('.html', '').replace(/\//g, '-');
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  let PAGES = [], GALLERY = [];
  const state = { status: 'all', sort: store.get('rv-sort') === 'name' ? 'name' : 'date', device: 'desktop' };

  function badge(st) {
    const s = STATUS[st];
    return s ? '<span class="badge ' + s.cls + '">' + s.label + '</span>' : '';
  }

  function card(p) {
    const s = slug(p);
    const langs = [p.th && 'TH', p.en && 'EN'].filter(Boolean);
    return '<article class="card">' +
      '<div class="shot">' +
        '<span class="shot-none">ยังไม่มีภาพตัวอย่าง</span>' +
        '<img src="/asset/index-thumbs/' + s + '.webp?v=' + encodeURIComponent(p.thumbVersion || p.updated) + '" width="960" height="720" loading="lazy" decoding="async" alt="" onerror="this.parentNode.classList.add(\'is-missing\');this.remove()">' +
        '<span class="tags">' + badge(p.status) + (isNew(p.updated) ? '<span class="badge badge-new">ใหม่</span>' : '') + '</span>' +
        '<span class="shot-ov" aria-hidden="true"><span class="shot-ov-name">เปิดดูหน้านี้</span><span class="shot-ov-go">' + ARROW + '</span></span>' +
      '</div>' +
      '<div class="meta">' +
        '<h3 class="card-name">' + esc(p.name) + '</h3>' +
        '<div class="card-row"><span>' + (TYPE[p.type] || '') + '</span>' +
          '<span class="langs">' + langs.map(l => '<span class="lang">' + l + '</span>').join('') + '</span>' +
          '<span>อัปเดต ' + fmt(p.updated) + '</span></div>' +
        (p.change ? '<p class="card-change">' + esc(p.change) + '</p>' : '') +
        (DEV ? '<p class="card-path">' + [p.th, p.en].filter(Boolean).map(x => esc(x.replace('/pages/', ''))).join('<br>') + '</p>' : '') +
      '</div>' +
      '<a class="card-link" href="#' + s + '" data-slug="' + s + '"><span class="visually-hidden">เปิดดู ' + esc(p.name) + '</span></a>' +
    '</article>';
  }

  function renderChips() {
    const count = st => GALLERY.filter(p => st === 'all' || p.status === st).length;
    chipsEl.innerHTML = ['all', ...Object.keys(STATUS)].map(st => {
      const n = count(st);
      return '<button type="button" class="chip" data-status="' + st + '" aria-pressed="' + (state.status === st) + '"' + (n || st === 'all' ? '' : ' disabled') + '>' +
        (st === 'all' ? 'ทั้งหมด' : STATUS[st].label) + '<span class="chip-n">' + n + '</span></button>';
    }).join('');
  }

  function render() {
    let list = GALLERY.filter(p => state.status === 'all' || p.status === state.status);
    if (state.sort === 'name') list.sort((a, b) => a.name.localeCompare(b.name, 'th'));
    else list.sort((a, b) => b.updated.localeCompare(a.updated) || a.name.localeCompare(b.name, 'th'));
    root.innerHTML = list.length ? '<div class="grid">' + list.map(card).join('') + '</div>'
      : '<p class="empty">ไม่มีหน้าในสถานะนี้</p>';
    renderChips();
  }

  chipsEl.addEventListener('click', e => {
    const b = e.target.closest('.chip');
    if (!b || b.disabled) return;
    state.status = b.dataset.status;
    render();
  });
  sortEl.addEventListener('change', () => { state.sort = sortEl.value; store.set('rv-sort', state.sort); render(); });

  /* Viewer */
  const viewer = $('viewer'), vFrame = $('vFrame'), vTitle = $('vTitle'), vStatus = $('vStatus');
  const vLang = $('vLang'), vSub = $('vSub'), vDevice = $('vDevice'), vNew = $('vNew'), vClose = $('vClose');
  const bySlug = s => PAGES.find(p => slug(p) === s);
  const parentOf = p => p.parent ? PAGES.find(x => main(x) === p.parent) || p : p;
  let cur = null, curLang = 'th', returnSlug = null, pushed = false;

  // In Mobile mode hide the page's scrollbar (phones overlay it), so the page gets the full 390px.
  function sizeFrame() {
    try {
      const doc = vFrame.contentDocument;
      let s = doc.getElementById('rv-phone');
      if (state.device === 'mobile' && !s) {
        s = doc.createElement('style');
        s.id = 'rv-phone';
        s.textContent = 'html{scrollbar-width:none}html::-webkit-scrollbar{display:none}';
        doc.head.appendChild(s);
      } else if (state.device !== 'mobile' && s) s.remove();
    } catch (_) {}
  }
  function setDevice(d) {
    state.device = d;
    viewer.classList.toggle('is-mobile', d === 'mobile');
    vDevice.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.device === d));
    sizeFrame();
  }
  function show(p, lang) {
    curLang = (lang === 'en' && p.en) || !p.th ? 'en' : 'th';
    const href = curLang === 'en' ? p.en : p.th;
    if (vFrame.getAttribute('src') !== href) vFrame.src = href;
    cur = p;
    const parent = parentOf(p);
    const kids = PAGES.filter(x => x.parent === main(parent));
    vSub.hidden = !kids.length;
    vSub.innerHTML = kids.length ? [parent, ...kids].map(x =>
      '<button type="button" data-page="' + slug(x) + '" aria-pressed="' + (x === p) + '">' + esc(x.sub || 'หน้าหลัก') + '</button>').join('') : '';
    vTitle.textContent = parent.name;
    vStatus.className = 'badge vbadge ' + (STATUS[p.status] ? STATUS[p.status].cls : '');
    vStatus.textContent = STATUS[p.status] ? STATUS[p.status].label : '';
    vFrame.title = p.name + ' (' + curLang.toUpperCase() + ')';
    vNew.href = href;
    vLang.hidden = !(p.th && p.en);
    vLang.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.lang === curLang));
    if (viewer.hidden) {
      viewer.hidden = false;
      document.body.classList.add('is-viewing');
      vClose.focus();
    }
  }
  function hide() {
    if (viewer.hidden) return;
    viewer.hidden = true;
    document.body.classList.remove('is-viewing');
    vFrame.removeAttribute('src');
    cur = null;
    const link = returnSlug && root.querySelector('.card-link[data-slug="' + returnSlug + '"]');
    if (link) link.focus();
  }
  const hashOf = (p, lang) => '#' + slug(p) + (lang === 'en' ? '/en' : '');
  function fromHash() {
    const [s, l] = location.hash.slice(1).split('/');
    const p = s && bySlug(s);
    if (p) { returnSlug = slug(parentOf(p)); show(p, l); } else hide();
  }
  function close() {
    if (pushed) { pushed = false; history.back(); return; }
    history.replaceState(null, '', location.pathname + location.search);
    hide();
  }

  root.addEventListener('click', e => {
    const a = e.target.closest('.card-link');
    if (!a || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    returnSlug = a.dataset.slug;
    const p = bySlug(returnSlug);
    history.pushState(null, '', hashOf(p, 'th'));
    pushed = true;
    show(p, 'th');
  });
  vSub.addEventListener('click', e => {
    const b = e.target.closest('[data-page]');
    if (!b) return;
    const p = bySlug(b.dataset.page);
    history.replaceState(null, '', hashOf(p, curLang));
    show(p, curLang);
  });
  vLang.addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b || !cur || b.dataset.lang === curLang) return;
    history.replaceState(null, '', hashOf(cur, b.dataset.lang));
    show(cur, b.dataset.lang);
  });
  vDevice.addEventListener('click', e => { const b = e.target.closest('button'); if (b) setDevice(b.dataset.device); });
  vClose.addEventListener('click', close);
  const onKey = e => { if (e.key === 'Escape' && !viewer.hidden) close(); };
  document.addEventListener('keydown', onKey);
  vFrame.addEventListener('load', () => {
    try { vFrame.contentWindow.addEventListener('keydown', onKey); } catch (_) {}
    sizeFrame();
  });
  window.addEventListener('popstate', () => { pushed = false; fromHash(); });

  fetch('/pages.json', { cache: 'no-cache' }).then(r => r.json()).then(list => {
    PAGES = list;
    GALLERY = PAGES.filter(p => !p.parent);
    sortEl.value = state.sort;
    const waiting = GALLERY.filter(p => p.status === 'review').length;
    const withEn = GALLERY.filter(p => p.th && p.en).length;
    $('summary').textContent = DEV
      ? 'ทั้งหมด ' + GALLERY.length + ' หน้า, มีทั้ง TH และ EN ' + withEn + ' หน้า. การ์ดแสดงไฟล์ของแต่ละหน้าใน website/pages/'
      : 'ทั้งหมด ' + GALLERY.length + ' หน้า' + (waiting ? ', รอรีวิว ' + waiting + ' หน้า' : '') + '. กดการ์ดเพื่อเปิดดู แล้วสลับ คอมพิวเตอร์ / มือถือ และ TH / EN ได้ที่แถบด้านบน';
    render();
    fromHash();
  }).catch(() => { $('summary').textContent = 'โหลดรายการหน้าไม่สำเร็จ ลองรีเฟรชอีกครั้ง'; });
})();
