(function () {
  const chart = document.getElementById('decision-risk');
  const svg = chart.querySelector('svg');
  const accuracy = chart.querySelector('#accuracy');
  const count = chart.querySelector('#decisions');
  const rates = [90, 95, 99];
  const risk = (rate, n) => 1 - (rate / 100) ** n;

  function mark(tag, attrs, label) {
    const el = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (const key in attrs) el.setAttribute(key, attrs[key]);
    if (label !== undefined) el.textContent = label;
    svg.appendChild(el);
  }

  function draw() {
    const selected = rates[accuracy.valueAsNumber];
    const n = count.valueAsNumber;
    const percent = 100 * risk(selected, n);
    const first = Math.floor(Math.log(0.5) / Math.log(selected / 100)) + 1;
    const value = percent >= 99.95 ? '>99.9%' : percent.toFixed(Math.abs(percent - 50) < 0.05 ? 2 : 1) + '%';
    chart.style.setProperty('--selected', 'var(--curve' + selected + ')');
    accuracy.setAttribute('aria-valuetext', selected + ' percent');
    chart.querySelector('label[for="accuracy"] b').textContent = selected + '%';
    chart.querySelector('label[for="decisions"] b').textContent = n;
    chart.querySelector('output').textContent = value;
    chart.querySelector('.threshold').textContent = 'At ' + selected + '% accuracy, the chance first exceeds 50% at ' + first + ' independent decisions.';

    const right = svg.clientWidth - 52;
    const bottom = svg.clientHeight - 44;
    const x = i => 40 + (right - 40) * i / 100;
    const y = p => bottom - (bottom - 16) * p;
    const axis = {fill: 'var(--muted)', 'font-size': 12};
    svg.replaceChildren();
    for (const tick of [0, 25, 50, 75, 100]) {
      const yy = y(tick / 100);
      const half = tick === 50;
      mark('line', {x1: x(0), x2: right, y1: yy, y2: yy, stroke: half ? 'var(--muted)' : 'var(--grid)', 'stroke-dasharray': half ? '5 4' : 'none'});
      mark('text', {...axis, x: 33, y: yy + 4, 'text-anchor': 'end', 'font-weight': half ? 700 : 400}, tick + '%');
      mark('text', {...axis, x: x(tick), y: bottom + 18, 'text-anchor': 'middle'}, tick);
    }
    mark('text', {...axis, x: x(50), y: bottom + 39, 'text-anchor': 'middle'}, 'Number of decisions');

    for (const rate of rates) {
      const color = 'var(--curve' + rate + ')';
      const active = rate === selected;
      const points = Array.from({length: 101}, (_, i) => x(i) + ',' + y(risk(rate, i))).join(' ');
      const end = y(risk(rate, 100));
      const label = rate === 95 ? end + 20 : end;
      mark('polyline', {points, fill: 'none', stroke: color, 'stroke-width': active ? 3.5 : 1.8, 'stroke-dasharray': active ? 'none' : '5 3'});
      mark('line', {x1: right, y1: end, x2: right + 12, y2: label, stroke: color});
      mark('text', {x: right + 15, y: label + 4, fill: color, 'font-size': 13, 'font-weight': active ? 750 : 500}, rate + '%');
    }
    const yy = y(risk(selected, n));
    mark('line', {x1: x(n), x2: x(n), y1: yy, y2: bottom, stroke: 'var(--selected)', 'stroke-dasharray': '3 3'});
    mark('circle', {cx: x(n), cy: yy, r: 5.5, fill: 'var(--selected)', stroke: 'var(--paper)', 'stroke-width': 2});
  }

  const panel = chart.querySelector('.interactive');
  accuracy.addEventListener('input', draw);
  count.addEventListener('input', draw);
  panel.hidden = false;
  draw();
  if (window.ResizeObserver) new ResizeObserver(draw).observe(svg);
  else window.addEventListener('resize', draw);
  chart.querySelector('figcaption').hidden = true;
})();
