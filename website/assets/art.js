// Parametric line drawings. The trefoil is an illustration, independent of paper data.
(() => {
  const { cos, sin, exp, PI } = Math;
  const turn = 2 * PI;
  const knot = document.querySelector('#knot');
  const rotate = document.querySelector('#rotate');
  const ctx = knot.getContext('2d');
  let angle = 0, playing = false, visible = true, frame, last;

  function setup(canvas, width, height) {
    const factor = Math.min(3, Math.max(2, devicePixelRatio));
    canvas.width = Math.round(canvas.clientWidth * factor);
    canvas.height = Math.round(canvas.clientHeight * factor);
    const context = canvas.getContext('2d');
    context.setTransform(canvas.width / width, 0, 0, canvas.height / height, 0, 0);
    return context;
  }

  // Each curve winds twice around the vertical axis and three times through the tube.
  const curves = Array.from({length: 106}, (_, j) => {
    const points = [];
    for (let k = 0; k <= 480; k++) {
      const u = turn * k / 480, v = turn * j / 106 + 3 * u;
      const r = 1.69 + 0.77 * cos(3 * u) + 0.55 * cos(v);
      const x = r * cos(2 * u), y = r * sin(2 * u), z = 1.28 * sin(3 * u) + 0.60 * sin(v);
      points.push([x, y * cos(.32) + z * sin(.32), z * cos(.32) - y * sin(.32)]);
    }
    return points;
  });

  function draw() {
    ctx.clearRect(0, 0, 620, 460);
    ctx.save();
    ctx.translate(310, 230);
    const ca = cos(angle), sa = sin(angle);
    const tilt = 0.65, ct = cos(tilt), st = sin(tilt);
    const paths = [];
    let left = Infinity, right = -Infinity, top = Infinity, bottom = -Infinity;
    for (const curve of curves) {
      const path = new Path2D();
      for (const [x, y, z] of curve) {
        const px = x * ca + z * sa;
        const a = px * ct + y * st, b = y * ct - px * st;
        left = Math.min(left, a); right = Math.max(right, a);
        top = Math.min(top, b); bottom = Math.max(bottom, b);
        path.lineTo(a, b);
      }
      paths.push(path);
    }
    const scale = Math.min(1, 1.4 / (knot.clientWidth / knot.clientHeight));
    ctx.scale(539 * scale / (right - left), 392 / (bottom - top));
    ctx.translate(-(left + right) / 2, -(top + bottom) / 2);
    const ink = ctx.createLinearGradient(left, bottom, right, top);
    ink.addColorStop(0, 'rgba(78,133,243,.65)');
    ink.addColorStop(.33, 'rgba(25,69,204,.78)');
    ink.addColorStop(.65, 'rgba(30,58,178,.89)');
    ink.addColorStop(.98, 'rgba(73,120,246,.66)');
    ctx.lineWidth = .0072;
    ctx.strokeStyle = ink;
    for (const path of paths) ctx.stroke(path);
    ctx.restore();
  }

  function loop(time) {
    if (last) angle += Math.min(time - last, 75) * .00031;
    last = time;
    draw();
    frame = requestAnimationFrame(loop);
  }
  function animate() {
    cancelAnimationFrame(frame);
    last = undefined;
    if (playing && visible && !document.hidden) frame = requestAnimationFrame(loop);
  }
  rotate.hidden = false;
  rotate.onclick = () => {
    playing = !playing;
    rotate.querySelector('use').setAttribute('href', playing ? '#i-pause' : '#i-play');
    rotate.title = playing ? 'Pause rotation' : 'Rotate illustration';
    rotate.setAttribute('aria-label', rotate.title);
    animate();
  };
  new IntersectionObserver(([entry]) => {visible = entry.isIntersecting; animate()}).observe(knot);
  document.addEventListener('visibilitychange', animate);
  new ResizeObserver(() => {setup(knot, 620, 460); draw()}).observe(knot);

  function thumbnail(canvas) {
    const {series, seed} = canvas.dataset;
    const c = setup(canvas, 230, 155);
    c.strokeStyle = getComputedStyle(canvas).color;
    c.lineWidth = .84;
    c.globalAlpha = .8;
    c.translate(115, 78);
    const wide = canvas.clientWidth / canvas.clientHeight > 2;
    if (wide) c.scale(.81, 1);
    function lines(n, polar, project) {
      for (let j = 0; j < n; j++) {
        c.beginPath();
        for (let k = 0; k <= 168; k++) {
          const t = k / 168, v = j / (n - 1);
          c.lineTo(...project(polar ? t * turn : t * 2 - 1, v * 2 - 1));
        }
        c.stroke();
      }
    }
    if (series === 'QIN') {
      c.rotate(-.23);
      lines(49, true, (t, v) => {
        const x = 78 * v + 20 * sin(t + 4 * v);
        const w = 1 + .33 * cos(4 * v);
        return [x, 31 * w * cos(t) + 14 * sin(4 * v + t)];
      });
    } else if (series === 'GEO' && seed % 3 === 2) {
      const surface = (u, v) => [64 * u + 56 * v, 28 * v - 22 * u - 77 * exp(-2.7 * (u*u + v*v)) + 22];
      lines(32, false, surface);
      lines(32, false, (u, v) => surface(v, u));
    } else if (series === 'GEO' && seed % 3 === 0) {
      lines(38, true, (u, v) => [89 * cos(u + v), 49 * sin(2 * u) + 14 * v]);
    } else if (series === 'GEO') {
      const shape = (u,v) => [76 * u + 38 * v, 32 * v - 30 * u + 31 * (u*u - v*v)];
      lines(30, false, shape);
      lines(30, false, (u,v) => shape(v,u));
    } else {
      lines(44, false, (u, v) => [125 * u, 32 * v + 43 * cos((+seed % 5 + 2) * PI * u + 3*v) * exp(-2.4 * u*u)]);
    }
  }
  const observer = new ResizeObserver(entries => {
    for (const {target} of entries) if (target.clientWidth) thumbnail(target);
  });
  document.querySelectorAll('.cover canvas').forEach(canvas => observer.observe(canvas));
})();
