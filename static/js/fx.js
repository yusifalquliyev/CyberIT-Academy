(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = document.documentElement;

  // scroll progress + navbar shadow
  var bar = document.createElement('div'); bar.className = 'scroll-bar'; document.body.appendChild(bar);
  var nav = document.querySelector('.navbar');
  function onScroll() {
    var h = document.documentElement, max = (h.scrollHeight - h.clientHeight) || 1;
    bar.style.transform = 'scaleX(' + Math.min(1, Math.max(0, h.scrollTop / max)) + ')';
    if (nav) nav.classList.toggle('scrolled', h.scrollTop > 10);
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // counters
  var counters = [].slice.call(document.querySelectorAll('[data-count]'));
  function runCounter(el) {
    var end = parseInt(el.getAttribute('data-count'), 10) || 0;
    if (reduce || end === 0) { el.textContent = end; return; }
    var t0 = null;
    function step(t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / 1300), e = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(end * e);
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var cio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { runCounter(e.target); cio.unobserve(e.target); } });
    }, { threshold: .4 });
    counters.forEach(function (c) { cio.observe(c); });
  } else { counters.forEach(runCounter); }

  // rotating typing words
  document.querySelectorAll('.rot[data-words]').forEach(function (el) {
    var words = el.getAttribute('data-words').split(','), wi = 0, ci = 0, del = false;
    if (reduce) { el.textContent = words[0]; return; }
    (function tick() {
      var w = words[wi];
      el.textContent = w.slice(0, ci);
      if (!del && ci < w.length) { ci++; setTimeout(tick, 90); }
      else if (!del) { del = true; setTimeout(tick, 1400); }
      else if (ci > 0) { ci--; setTimeout(tick, 45); }
      else { del = false; wi = (wi + 1) % words.length; setTimeout(tick, 250); }
    })();
  });

  if (reduce) return;
  root.classList.add('js');

  // scroll reveal
  var sel = '.section > h2, .page-hero > *, .course-card, .sec-card, .lab-card, .path-card, .sec-panel, .step, .plan, .stats-strip > div, .py-teaser, .cta-box, details, .node, .stage, .lesson-list li, .sub-item';
  var els = [].slice.call(document.querySelectorAll(sel));
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target, d = el._d || 0;
        setTimeout(function () { el.classList.add('in'); }, d);
        setTimeout(function () { el.classList.remove('reveal', 'in'); }, 1300 + d);
        io.unobserve(el);
      });
    }, { threshold: .1 });
    els.forEach(function (el, i) { el.classList.add('reveal'); el._d = (i % 4) * 80; io.observe(el); });
  }

  // 3D tilt
  document.querySelectorAll('.course-card, .sec-card, .lab-card, .path-card').forEach(function (c) {
    c.addEventListener('mousemove', function (e) {
      var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      c.style.transform = 'perspective(900px) rotateX(' + (-y * 6) + 'deg) rotateY(' + (x * 8) + 'deg) translateY(-6px)';
    });
    c.addEventListener('mouseleave', function () { c.style.transform = ''; });
  });

  // hero network canvas
  var cv = document.getElementById('net');
  if (cv && cv.getContext) {
    var ctx = cv.getContext('2d'), W = 0, H = 0, pts = [], mouse = { x: -999, y: -999 }, run = true, dpr = Math.min(window.devicePixelRatio || 1, 2);
    function size() {
      var r = cv.getBoundingClientRect(); W = r.width; H = r.height;
      cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.max(24, Math.min(80, Math.round(W / 16))); pts = [];
      for (var i = 0; i < n; i++) pts.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .5, vy: (Math.random() - .5) * .5 });
    }
    size(); window.addEventListener('resize', size);
    cv.parentNode.addEventListener('mousemove', function (e) { var r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
    cv.parentNode.addEventListener('mouseleave', function () { mouse.x = mouse.y = -999; });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { run = es[0].isIntersecting; if (run) frame(); }).observe(cv);
    function frame() {
      if (!run) return;
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i]; p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > W) p.vx *= -1; if (p.y < 0 || p.y > H) p.vy *= -1;
        ctx.beginPath(); ctx.arc(p.x, p.y, 1.8, 0, 6.283); ctx.fillStyle = 'rgba(53,232,154,.8)'; ctx.fill();
        for (var j = i + 1; j < pts.length; j++) {
          var q = pts[j], dx = p.x - q.x, dy = p.y - q.y, d = Math.sqrt(dx * dx + dy * dy);
          if (d < 130) { ctx.strokeStyle = 'rgba(53,232,154,' + (.28 * (1 - d / 130)) + ')'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke(); }
        }
        var mx = p.x - mouse.x, my = p.y - mouse.y, md = Math.sqrt(mx * mx + my * my);
        if (md < 160) { ctx.strokeStyle = 'rgba(56,189,248,' + (.5 * (1 - md / 160)) + ')'; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(mouse.x, mouse.y); ctx.stroke(); }
      }
      requestAnimationFrame(frame);
    }
    frame();
  }
})();
