/* image-gen-lab · 全站小工具
 *
 * 1) 本地预览时给 CSS 加时间戳，避免 Demonotes / 浏览器缓存住旧样式；
 * 2) 右下角「刷新」按钮：先问服务器这个页面的 last-modified 比当前文档新不新，
 *    新就带 ?r= 强刷，不新就提示「已是最新」。file:// 或拿不到时间戳时直接强刷。
 *
 * 这个文件本身也带 defer 引入，不阻塞渲染。
 */
(function () {
  'use strict';

  var isLocal = location.protocol === 'file:' ||
    /^(127\.|0\.0\.0\.0$|localhost$|\[::1\])/.test(location.hostname) ||
    location.port === '7770' || location.port === '7771';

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

  /* ---------- 2. 右下角刷新按钮 ---------- */

  if (document.querySelector('.refresh-fab')) return;
  if (!document.body) return;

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

  function say(msg) {
    textEl.textContent = msg;
    if (msg) fab.classList.add('msg');
  }

  function reset(msg, hold) {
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
  }

  function hardReload(reason) {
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
  }

  function check() {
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
  }

  fab.addEventListener('click', function (e) {
    e.preventDefault();
    check();
  });

  document.addEventListener('keydown', function (e) {
    if (e.altKey && !e.ctrlKey && !e.metaKey && (e.key === 'r' || e.key === 'R')) {
      e.preventDefault();
      check();
    }
  });
})();
