(() => {
  const root = document.documentElement;
  const dark = () => root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  const btn = document.getElementById('theme');
  const label = () => { btn.textContent = dark() ? btn.dataset.light : btn.dataset.dark; };
  btn.hidden = false;
  btn.addEventListener('click', () => {
    root.dataset.theme = dark() ? 'light' : 'dark';
    try { localStorage.setItem('theme', root.dataset.theme); } catch {}
    label();
  });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', label);
  label();

  // Copiar el número de cédula
  const copy = document.getElementById('copy');
  if (copy && navigator.clipboard) {
    const text = copy.textContent;
    copy.hidden = false;
    copy.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(document.getElementById('license').textContent); } catch { return; }
      copy.textContent = copy.dataset.done;
      setTimeout(() => { copy.textContent = text; }, 2000);
    });
  }

  // Líneas entre herramientas: cada nodo declara a cuáles alimenta en data-to
  const flow = document.querySelector('.flow'), svg = flow.querySelector('svg'), edges = [];
  flow.querySelectorAll('[data-to]').forEach(a => a.dataset.to.split(' ').forEach(id => {
    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    svg.append(path);
    edges.push({ a, b: document.getElementById(id), path });
  }));
  const draw = () => {
    const o = flow.getBoundingClientRect();
    edges.forEach(({ a, b, path }) => {
      const p = a.getBoundingClientRect(), q = b.getBoundingClientRect();
      const x1 = p.right - o.left, y1 = p.top + p.height / 2 - o.top, x2 = q.left - o.left, y2 = q.top + q.height / 2 - o.top, m = (x1 + x2) / 2;
      path.setAttribute('d', `M${x1} ${y1}C${m} ${y1} ${m} ${y2} ${x2} ${y2}`);
    });
  };
  new ResizeObserver(draw).observe(flow);
  document.fonts?.ready.then(draw);

  // Al señalar una herramienta se marca todo su recorrido, hacia atrás y hacia adelante
  const mark = node => {
    const on = new Set();
    const walk = (n, from, to) => edges.forEach(e => { if (e[from] === n) { on.add(e); walk(e[to], from, to); } });
    if (node) { walk(node, 'a', 'b'); walk(node, 'b', 'a'); }
    edges.forEach(e => e.path.classList.toggle('on', on.has(e)));
    flow.querySelectorAll('.node').forEach(n => n.classList.toggle('on', n === node || [...on].some(e => e.a === n || e.b === n)));
  };
  flow.querySelectorAll('.node').forEach(n => {
    n.addEventListener('pointerenter', () => mark(n));
    n.addEventListener('pointerleave', () => mark(null));
  });
})();
