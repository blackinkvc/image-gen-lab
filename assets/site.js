/* image-gen-lab · 全站小工具
 *
 * 1) 本地预览时给 CSS 加时间戳，避免 Demonotes / 浏览器缓存住旧样式；
 * 2) 手机端把宽表收进可横滑容器，并让当前页 / 当前节自己滚进视野；
 * 3) 白天 / 黑夜主题切换（localStorage 记住，未手选时跟随系统）；
 * 4) 吸顶栏实测高度写进 --bar-h：锚点落位、scrollspy 下沿都靠它；
 * 5) 吸顶栏滚动阴影、页内目录 scrollspy、回到顶部、表格键盘可达；
 * 6) 右下角「刷新」按钮：先问服务器这个页面的 last-modified 比当前文档新不新，
 *    新就带 ?r= 强刷，不新就提示「已是最新」。file:// 或拿不到时间戳时直接强刷。
 *
 * 这个文件本身也带 defer 引入，不阻塞渲染。
 */
(function () {
  'use strict';

  var docEl = document.documentElement;

  var isLocal = location.protocol === 'file:' ||
    /^(127\.|0\.0\.0\.0$|localhost$|\[::1\])/.test(location.hostname) ||
    location.port === '7770' || location.port === '7771';

  var reduceMQ = window.matchMedia('(prefers-reduced-motion: reduce)');
  function reduced() { return !!(reduceMQ && reduceMQ.matches); }

  function scrollTop() { return window.pageYOffset || docEl.scrollTop || 0; }

  /* ---------- 1. 本地环境绕开样式缓存 ---------- */

  if (isLocal) {
    var stamp = String(Date.now());
    var links = document.querySelectorAll('link[rel="stylesheet"]');
    for (var i = 0; i < links.length; i++) {
      var href = links[i].getAttribute('href') || '';
      if (!href || /^https?:|^\/\//.test(href)) continue;
      links[i].setAttribute('href', href.split('?')[0] + '?v=' + stamp);
    }
  }

  /* ---------- 1.5 手机端：表格收进可横滑的容器 ----------
   *
   * 桌面表格本来铺满版心，手机上却会把整个页面撑宽（evo-x2 曾溢出 69px）。
   * 这里只在 ≤680px 时把裸 table 包进 .table-wrap，并给「真的滑得动」的表
   * 打上 is-scrollable / t-wide，交给 CSS 做首列吸附与右缘提示。
   * 回到桌面宽度再把自动加的容器拆掉，还原原始 DOM。
   *
   * 真滑得动的容器同时进 Tab 序（role=region + aria-label）：键盘用户不用
   * 摸到触控板也能横着看，读屏会念出这是哪张表。
   */

  var MQ = window.matchMedia('(max-width: 680px)');

  function tableLabel(table) {
    var head = null;
    var sec = table.closest ? table.closest('section') : null;
    if (sec) head = sec.querySelector('h2, h3');
    if (!head) head = document.querySelector('main h2');
    var text = head ? String(head.textContent).replace(/\s+/g, ' ').trim() : '';
    return (text ? text + '，' : '') + '表格，可横向滚动';
  }

  function markTable(box, table) {
    if (!box || !table) return;
    if (table.scrollWidth > box.clientWidth + 2) {
      box.classList.add('is-scrollable');
      table.classList.add('t-wide');
      box.setAttribute('tabindex', '0');
      box.setAttribute('role', 'region');
      box.setAttribute('aria-label', tableLabel(table));
    } else {
      box.classList.remove('is-scrollable');
      table.classList.remove('t-wide');
      box.removeAttribute('tabindex');
      box.removeAttribute('role');
      box.removeAttribute('aria-label');
    }
  }

  function setupTables() {
    var mobile = MQ.matches;
    var tables = document.querySelectorAll('table');
    for (var i = 0; i < tables.length; i++) {
      var t = tables[i];
      var box = t.parentElement;

      /* 页面自带的横滑容器（.lb-scroll 等）：不再套一层，否则双层滚动、
         外层永远 scrollLeft=0，窄屏直接把右半张表裁掉。只做标记。 */
      if (box && box.classList && box.classList.contains('lb-scroll')) {
        markTable(box, t);
        continue;
      }

      var auto = !!(box && box.classList && box.hasAttribute('data-auto-wrap'));

      if (!box || !box.classList.contains('table-wrap')) {
        if (!mobile) continue;
        box = document.createElement('div');
        box.className = 'table-wrap';
        box.setAttribute('data-auto-wrap', '');
        t.parentNode.insertBefore(box, t);
        box.appendChild(t);
      } else if (!mobile && auto) {
        var parent = box.parentElement;
        while (box.firstChild) parent.insertBefore(box.firstChild, box);
        parent.removeChild(box);
        continue;
      }

      if (!box.__bound) {
        box.__bound = true;
        (function (b, tb) {
          b.addEventListener('scroll', function () {
            if (b.scrollLeft > 8) b.classList.add('is-scrolled');
          }, { passive: true });
          window.addEventListener('resize', function () { markTable(b, tb); });
        })(box, t);
      }
      markTable(box, t);
    }
  }

  if (document.querySelector('table')) setupTables();
  if (MQ.addEventListener) {
    MQ.addEventListener('change', function () { setupTables(); });
  } else if (MQ.addListener) {
    MQ.addListener(function () { setupTables(); });
  }

  /* ---------- 1.6 手机端：让 chip 自己滚进视野 ----------
   *
   * 导航与页内目录在 ≤680px 都是一行横滑的 chips，当前项若是靠后的一项，
   * 打开页面时它在屏幕之外，看不到「我在哪」。按需把它滚到中间。
   * 右边界用 scrollWidth - clientWidth 收住，别把容器滚出白边。
   */

  function scrollChipIntoView(box, el) {
    if (!box || !el) return;
    if (box.scrollWidth <= box.clientWidth + 2) return;
    var b = box.getBoundingClientRect();
    var e = el.getBoundingClientRect();
    var left = box.scrollLeft + (e.left - b.left) - (box.clientWidth - e.width) / 2;
    var max = box.scrollWidth - box.clientWidth;
    box.scrollLeft = Math.min(max, Math.max(0, left));
  }

  var navCur = document.querySelector('.site-nav a[aria-current="page"]');
  var navBox = navCur && navCur.parentNode;

  function centerNav() {
    if (!navCur || !navBox || !MQ.matches) return;
    scrollChipIntoView(navBox, navCur);
  }

  centerNav();
  window.addEventListener('load', centerNav);
  if (MQ.addEventListener) MQ.addEventListener('change', centerNav);

  if (navBox) {
    navBox.addEventListener('focusin', function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a') : null;
      if (a) scrollChipIntoView(navBox, a);
    });
  }

  /* ---------- 2. 主题（白天 / 黑夜） ----------
   *
   * 首屏那一下由 <head> 里的内联脚本先写，避免白闪；这里负责交互与持久化。
   * data-theme-src='auto' 表示没手选过，跟随系统；手选后写 'manual'，不再跟随。
   */

  var THEME_KEY = 'igl.theme';
  var themeBtns = document.querySelectorAll('.theme-btn');
  var metaColor = document.getElementById('meta-theme-color');

  function currentTheme() {
    return docEl.getAttribute('data-theme') === 'light' ? 'light' : 'dark';
  }

  function readStoredTheme() {
    try {
      var v = localStorage.getItem(THEME_KEY);
      return (v === 'light' || v === 'dark') ? v : null;
    } catch (e) { return null; }
  }

  function storeTheme(t) {
    try { localStorage.setItem(THEME_KEY, t); } catch (e) { /* 隐私模式：忽略 */ }
  }

  function syncThemeUI() {
    var t = currentTheme();
    var label = t === 'dark' ? '深色模式（当前），按一下切到浅色'
      : '浅色模式（当前），按一下切到深色';
    for (var i = 0; i < themeBtns.length; i++) {
      /* aria-label 保持注入时的「深色模式」不动：切换按钮的可访问名要稳定，
         状态交给 aria-pressed，动作交给 title */
      themeBtns[i].setAttribute('aria-pressed', t === 'dark' ? 'true' : 'false');
      themeBtns[i].setAttribute('title', label);
    }
    if (metaColor) metaColor.setAttribute('content', t === 'light' ? '#f7f8fa' : '#0f1115');
  }

  function applyTheme(t, src) {
    docEl.setAttribute('data-theme', t);
    docEl.setAttribute('data-theme-src', src);
    syncThemeUI();
  }

  /* 切换是硬切：不加任何过渡，也不挂动画 class。
     只改 data-theme 这一个属性，颜色由 CSS 一次性全量重算，没有中间态。 */
  function setTheme(t, src) {
    applyTheme(t, src);
  }

  for (var bi = 0; bi < themeBtns.length; bi++) {
    themeBtns[bi].addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      storeTheme(next);
      setTheme(next, 'manual');
    });
  }

  syncThemeUI();

  /* 没手选过就跟系统走 */
  var lightMQ = window.matchMedia('(prefers-color-scheme: light)');
  function followSystem() {
    if (docEl.getAttribute('data-theme-src') !== 'auto') return;
    var t = lightMQ.matches ? 'light' : 'dark';
    if (t !== currentTheme()) setTheme(t, 'auto');
  }
  if (lightMQ.addEventListener) lightMQ.addEventListener('change', followSystem);
  else if (lightMQ.addListener) lightMQ.addListener(followSystem);

  /* 另一个标签页切了主题 */
  window.addEventListener('storage', function (e) {
    if (e.key !== THEME_KEY) return;
    if (e.newValue === 'light' || e.newValue === 'dark') setTheme(e.newValue, 'manual');
  });

  /* ---------- 3. 吸顶栏实测高度 → --bar-h ---------- */

  var sitebar = document.querySelector('.sitebar');

  function barH() {
    var v = parseFloat(window.getComputedStyle(docEl).getPropertyValue('--bar-h'));
    return isNaN(v) ? 56 : v;
  }

  /* 先读后写：读 sitebar 的真实高度，与「上一次写进去的值」比较。
     不要先 Math.round 再比 —— 某些缩放比下 borderBoxSize 是小数，
     取整后反复写同一个整数会白白震动。差值 > 1 才写。
     防回路：--bar-h 现在只被 scroll-margin-top 引用，不参与 .sitebar 自身高度计算。
     任何让它回流进吸顶栏高度的写法（padding/height 用 var(--bar-h)）都会变成
     「写值 → 高度变 → RO 再触发 → 再写值」的死循环。 */
  function setBarH() {
    if (!sitebar) return;
    var next = sitebar.getBoundingClientRect().height;
    if (!(next > 0)) return;
    var cur = parseFloat(docEl.style.getPropertyValue('--bar-h'));
    if (isNaN(cur) || Math.abs(next - cur) > 1) {
      docEl.style.setProperty('--bar-h', next + 'px');
    }
  }

  if (sitebar) {
    /* 同步先量一次：首屏锚点不依赖 RO 的异步首回调 —— RO 首回调在布局后才来，
       真等它就等于让锚点先落在 CSS 兜底值（桌面 56 / 手机 48）上再跳一下。 */
    setBarH();
    if (window.ResizeObserver) {
      /* 字体晚到导致导航折行、高度变化时 RO 会自己再触发一次，
         所以不要再另外挂 document.fonts.ready 去写 --bar-h（两条路径会重复写值）。 */
      new ResizeObserver(setBarH).observe(sitebar);
    }
    window.addEventListener('orientationchange', function () { setTimeout(setBarH, 150); });
  }

  /* ---------- 4. 吸顶栏滚动阴影（迟滞 8 / 4，只在状态变化时写 DOM） ---------- */

  var stuck = null;

  function updateStuck() {
    if (!sitebar) return;
    var y = scrollTop();
    var next = stuck;
    if (y > 8) next = true;
    else if (y < 4) next = false;
    if (next === null) next = false;
    if (next !== stuck) {
      stuck = next;
      sitebar.classList.toggle('is-stuck', stuck);
    }
  }

  /* ---------- 5. 页内目录 scrollspy ----------
   *
   * 目标取 document.getElementById(hash)，不是 .section —— evo-x2 里 anchors
   * 挂在 .sub-kicker 和表格上。选中规则：文档序最靠后、已经进入视口上沿线的那个；
   * 滚到页底强制选最后一个。
   */

  var tocBox = document.querySelector('.toc');
  var tocLinks = [];
  var tocTargets = [];
  var tocMarked = {};
  var tocCurrent = null;
  var tocWroteAt = 0;
  var tocTimer = null;

  function tocSetCurrent(a) {
    if (!a || a === tocCurrent) return;
    for (var i = 0; i < tocLinks.length; i++) {
      if (tocLinks[i] === a) tocLinks[i].setAttribute('aria-current', 'location');
      else tocLinks[i].removeAttribute('aria-current');
    }
    tocCurrent = a;
    if (MQ.matches && tocBox) scrollChipIntoView(tocBox, a);
  }

  function tocApply() {
    tocWroteAt = Date.now();
    var best = -1;
    for (var k in tocMarked) {
      if (tocMarked.hasOwnProperty(k) && tocMarked[k]) {
        var idx = parseInt(k, 10);
        if (idx > best) best = idx;
      }
    }
    var nearBottom = (scrollTop() + window.innerHeight) >= (docEl.scrollHeight - 4);
    if (nearBottom) best = tocTargets.length - 1;
    if (best < 0) return;                       /* 一个都没进线：保持现状 */
    var link = null;
    for (var j = 0; j < tocTargets.length; j++) {
      if (tocTargets[j].__ord === best) { link = tocTargets[j].__link; break; }
    }
    if (link) tocSetCurrent(link);
  }

  function tocRequestApply() {
    var wait = 100 - (Date.now() - tocWroteAt);
    if (wait <= 0) { tocApply(); return; }
    if (tocTimer) return;
    tocTimer = setTimeout(function () { tocTimer = null; tocApply(); }, wait);
  }

  if (tocBox) {
    var rawLinks = tocBox.querySelectorAll('a[href^="#"]');
    var seen = {};
    for (var ti = 0; ti < rawLinks.length; ti++) {
      var a = rawLinks[ti];
      var raw = (a.getAttribute('href') || '').slice(1);
      var id = raw;
      try { id = decodeURIComponent(raw); } catch (e) { id = raw; }
      if (!id || seen[id]) continue;            /* 同一节挂两个入口时只认第一个，别把标题写到后面那个上 */
      var target = document.getElementById(id);
      if (!target) continue;
      seen[id] = true;
      a.__ord = tocTargets.length;
      target.__ord = tocTargets.length;
      target.__link = a;
      tocLinks.push(a);
      tocTargets.push(target);
    }

    if (tocTargets.length && window.IntersectionObserver) {
      var io = new IntersectionObserver(function (entries) {
        for (var n = 0; n < entries.length; n++) {
          var en = entries[n];
          var ord = en.target.__ord;
          tocMarked[ord] = en.isIntersecting;
        }
        tocRequestApply();
      }, {
        rootMargin: '-' + (barH() + 12) + 'px 0px -55% 0px',
        threshold: 0
      });

      for (var tj = 0; tj < tocTargets.length; tj++) io.observe(tocTargets[tj]);

      /* 点目录立刻高亮，不等 IO 回调 */
      for (var tl = 0; tl < tocLinks.length; tl++) {
        (function (link) {
          link.addEventListener('click', function () { tocSetCurrent(link); });
          link.addEventListener('focusin', function () {
            if (MQ.matches && tocBox) scrollChipIntoView(tocBox, link);
          });
        })(tocLinks[tl]);
      }
      window.addEventListener('pageshow', tocRequestApply);
      tocRequestApply();
    }
  }

  /* ---------- 6. 回到顶部 ---------- */

  var topFab = null;
  var typing = false;

  function updateTopFab() {
    if (!topFab) return;
    var y = scrollTop();
    var on = !typing && y > Math.max(600, window.innerHeight * 1.5);
    if (on !== topFab.classList.contains('is-on')) {
      topFab.classList.toggle('is-on', on);
    }
  }

  if (document.body) {
    topFab = document.createElement('button');
    topFab.type = 'button';
    topFab.className = 'top-fab';
    topFab.textContent = '\u2191';
    topFab.setAttribute('aria-label', '回到顶部');
    topFab.setAttribute('title', '回到顶部');
    document.body.appendChild(topFab);

    topFab.addEventListener('click', function () {
      try {
        window.scrollTo({ top: 0, behavior: reduced() ? 'auto' : 'smooth' });
      } catch (e) {
        window.scrollTo(0, 0);
      }
      var main = document.getElementById('main');
      if (main && main.focus) {
        try { main.focus({ preventScroll: true }); } catch (e2) { main.focus(); }
      }
    });
  }

  /* ---------- 7. 滚动事件：一处 rAF 合帧，喂吸顶栏与回到顶部 ---------- */

  var rafPending = false;

  function onScrollFrame() {
    rafPending = false;
    updateStuck();
    updateTopFab();
  }

  window.addEventListener('scroll', function () {
    if (rafPending) return;
    rafPending = true;
    window.requestAnimationFrame(onScrollFrame);
  }, { passive: true });

  window.addEventListener('pageshow', function () {
    updateStuck();
    updateTopFab();
  });

  updateStuck();
  updateTopFab();
  window.addEventListener('load', function () {
    updateStuck();
    updateTopFab();
  });

  /* ---------- 2. 右下角刷新按钮 ----------
   * 注意：这里不再用 return 提前退出 —— 那会让写在后面的模块在有刷新按钮的
   * 页面上静默失效。刷新按钮已经存在时只跳过这一块，其余逻辑照常。
   */

  var refreshCheck = null;

  var existingFab = document.querySelector('.refresh-fab');
  if (document.body && !existingFab) {
    var fab = document.createElement('button');
    fab.type = 'button';
    fab.className = 'refresh-fab';
    fab.setAttribute('title', '重新读取磁盘上的最新页面 · Alt+R');
    fab.innerHTML = '<span class="rf-icon" aria-hidden="true">\u21bb</span><span class="rf-text">刷新</span>';
    fab.setAttribute('aria-label', '重新读取最新页面');
    document.body.appendChild(fab);

    var textEl = fab.querySelector('.rf-text');
    var busy = false;
    var timer = null;

    /* 当前文档的版本时间，写进 title，方便判断看的是不是磁盘那一版 */
    (function () {
      var d = new Date(document.lastModified);
      if (isNaN(d.getTime())) return;
      var p = function (n) { return String(n).padStart(2, '0'); };
      fab.title = '刷新（Alt+R）\n当前文档 ' + (d.getMonth() + 1) + '-' + p(d.getDate()) +
        ' ' + p(d.getHours()) + ':' + p(d.getMinutes()) + ':' + p(d.getSeconds());
    })();

    var say = function (msg) {
      textEl.textContent = msg;
      if (msg) fab.classList.add('msg');
    };

    var reset = function (msg, hold) {
      busy = false;
      fab.classList.remove('busy');
      if (timer) clearTimeout(timer);
      if (msg) {
        say(msg);
        timer = setTimeout(function () { textEl.textContent = '刷新'; fab.classList.remove('msg'); }, hold || 2800);
      } else {
        textEl.textContent = '刷新';
        fab.classList.remove('msg');
      }
    };

    var hardReload = function (reason) {
      var url;
      try {
        url = new URL(location.href);
        url.searchParams.set('r', String(Date.now()));
      } catch (e) {
        location.reload();
        return;
      }
      say(reason || '重载中…');
      location.replace(url.toString());
    };

    refreshCheck = function () {
      if (busy) return;
      busy = true;
      fab.classList.add('busy');
      say('检查中…');

      var done = false;
      var fallback = setTimeout(function () {
        if (done) return;
        done = true;
        hardReload('重载中…');
      }, 2500);

      fetch(location.href.split('#')[0], { method: 'HEAD', cache: 'no-store' })
        .then(function (res) {
          if (done) return;
          done = true;
          clearTimeout(fallback);
          if (!res.ok) { hardReload('重载中…'); return; }

          var lm = res.headers.get('last-modified');
          if (!lm) { hardReload('重载中…'); return; }

          var remote = new Date(lm).getTime();
          var local = new Date(document.lastModified).getTime();
          if (isNaN(remote) || isNaN(local) || remote > local + 1500) {
            hardReload('有新版本，重载中…');
            return;
          }
          var t = new Date(lm);
          var hh = String(t.getHours()).padStart(2, '0');
          var mm = String(t.getMinutes()).padStart(2, '0');
          var ss = String(t.getSeconds()).padStart(2, '0');
          reset('已是最新 ' + hh + ':' + mm + ':' + ss, 3200);
        })
        .catch(function () {
          if (done) return;
          done = true;
          clearTimeout(fallback);
          /* file://、快照预览、服务器不认 HEAD —— 一律按强刷处理 */
          hardReload('重载中…');
        });
    };

    fab.addEventListener('click', function (e) {
      e.preventDefault();
      if (refreshCheck) refreshCheck();
    });
  }

  /* Alt+R：认物理键位（key 在非拉丁键盘上可能不是 r），中文输入法组词时不触发 */
  document.addEventListener('keydown', function (e) {
    if (e.altKey && !e.ctrlKey && !e.metaKey && e.code === 'KeyR') {
      if (e.isComposing || e.repeat) return;
      if (!refreshCheck) return;
      e.preventDefault();
      refreshCheck();
    }
  });

  /* ---------- 8. 手机上别让悬浮按钮压住正在填的输入框 ----------
   * 刷新与回到顶部共用同一个判断：输入中两个都收起来。
   */

  function isTyping(el) {
    if (!el || !el.tagName) return false;
    var t = el.tagName.toLowerCase();
    return t === 'input' || t === 'textarea' || t === 'select' || el.isContentEditable;
  }

  document.addEventListener('focusin', function (e) {
    if (!isTyping(e.target)) return;
    typing = true;
    var f = document.querySelector('.refresh-fab');
    if (f) f.classList.add('is-hidden');
    updateTopFab();
  });
  document.addEventListener('focusout', function (e) {
    if (!isTyping(e.target)) return;
    typing = false;
    var f = document.querySelector('.refresh-fab');
    if (f) f.classList.remove('is-hidden');
    updateTopFab();
  });

  /* ---------- 9. 可展开的功能表：补上键盘停靠点与 aria 关联 ----------
   *
   * evo-x2 的内联脚本已经在管 aria-expanded / Enter，这里只补它漏掉的：
   * 行本身 tabindex=0（否则 .feat:focus-visible 永远出不来）、
   * aria-controls 指向下面那行展开区。没有内联脚本的页面则由这里代管点击。
   */

  function setupFeatRows() {
    var rows = document.querySelectorAll('.feat-table .feat');
    for (var i = 0; i < rows.length; i++) {
      (function (row, idx) {
        var more = row.nextElementSibling;
        if (!more || !more.classList.contains('feat-more')) return;

        if (!more.id) more.id = 'feat-more-' + (idx + 1);
        row.setAttribute('aria-controls', more.id);
        if (!row.hasAttribute('tabindex')) row.setAttribute('tabindex', '0');
        if (!row.hasAttribute('aria-expanded')) {
          row.setAttribute('aria-expanded', row.classList.contains('open') ? 'true' : 'false');
        }

        /* 内联脚本已经绑过（给了 role=button）就别重复绑，否则一次点击翻两次 */
        if (row.getAttribute('role') === 'button' || row.__featBound) return;
        row.__featBound = true;
        row.setAttribute('role', 'button');

        var flip = function () {
          var open = row.classList.toggle('open');
          more.classList.toggle('hidden', !open);
          row.setAttribute('aria-expanded', open ? 'true' : 'false');
        };
        row.addEventListener('click', function (e) {
          if (e.target.closest && e.target.closest('a')) return;
          flip();
        });
        row.addEventListener('keydown', function (e) {
          if (e.key !== 'Enter' && e.key !== ' ' && e.key !== 'Spacebar') return;
          if (e.target.closest && e.target.closest('a')) return;
          e.preventDefault();
          flip();
        });
      })(rows[i], i);
    }
  }

  if (document.querySelector('.feat-table .feat')) setupFeatRows();

  /* 字体晚到时 chips 宽度会变，滚一次把它们的位置校准。
     注意：这里只管 chip 滚动位置，**不写 --bar-h** —— 吸顶栏高度由 RO 自己再触发，
     两条路径同时写值会重复写。 */
  if (document.fonts && document.fonts.ready && document.fonts.ready.then) {
    document.fonts.ready.then(function () {
      centerNav();
      if (tocCurrent && tocBox) scrollChipIntoView(tocBox, tocCurrent);
    });
  }
})();
