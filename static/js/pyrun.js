(function () {
  var pyPromise = null;
  function getPy() {
    if (!pyPromise) {
      pyPromise = new Promise(function (res, rej) {
        var s = document.createElement('script');
        s.src = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js';
        s.onload = function () { loadPyodide().then(res, rej); };
        s.onerror = function () { pyPromise = null; rej(new Error('Python mühərriki yüklənmədi. İnternet bağlantısını yoxla.')); };
        document.head.appendChild(s);
      });
    }
    return pyPromise;
  }
  async function run(code, out, btn) {
    var buf = [];
    btn.disabled = true; out.className = 'py-out';
    out.textContent = 'Python yüklənir (ilk dəfə bir neçə saniyə çəkə bilər)...';
    try {
      var py = await getPy();
      py.setStdout({ batched: function (s) { buf.push(s); } });
      py.setStderr({ batched: function (s) { buf.push(s); } });
      out.textContent = 'İşləyir...';
      await py.runPythonAsync(code);
      out.textContent = buf.join('\n') || '(çıxış yoxdur)';
    } catch (e) {
      var msg = String(e && e.message ? e.message : e).split('\n').slice(-4).join('\n');
      out.className = 'py-out err';
      out.textContent = (buf.length ? buf.join('\n') + '\n' : '') + msg;
    }
    btn.disabled = false;
  }
  function wire(ta, btn, out) {
    ta.addEventListener('keydown', function (e) {
      if (e.key === 'Tab') {
        e.preventDefault();
        var a = ta.selectionStart;
        ta.value = ta.value.slice(0, a) + '    ' + ta.value.slice(ta.selectionEnd);
        ta.selectionStart = ta.selectionEnd = a + 4;
      } else if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
        e.preventDefault(); run(ta.value, out, btn);
      }
    });
    btn.addEventListener('click', function () { run(ta.value, out, btn); });
  }
  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('pre.py').forEach(function (pre) {
      var code = pre.textContent.replace(/\n$/, '');
      var box = document.createElement('div'); box.className = 'py-box';
      box.innerHTML = '<div class="py-bar"><span>Python: redaktə et və işlət</span><button type="button" class="py-run">▶ İşlət</button></div><textarea class="py-ed" spellcheck="false"></textarea><div class="py-out">Çıxış burada görünəcək. (Ctrl+Enter)</div>';
      var ta = box.querySelector('textarea'); ta.value = code;
      ta.rows = Math.min(Math.max(code.split('\n').length + 1, 4), 22);
      wire(ta, box.querySelector('button'), box.querySelector('.py-out'));
      pre.replaceWith(box);
    });
    var ed = document.getElementById('pg-editor');
    if (ed) {
      var data = JSON.parse(document.getElementById('pg-data').textContent);
      var sel = document.getElementById('pg-examples'), out = document.getElementById('pg-out'), btn = document.getElementById('pg-run');
      function load(i) { ed.value = data[i].code; }
      load(0); sel.addEventListener('change', function () { load(sel.value); });
      wire(ed, btn, out);
    }
  });
})();
