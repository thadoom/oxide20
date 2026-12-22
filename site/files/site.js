// The page works without this file: here is what moves. The numbers of the scene are those of the game (home/night.rs).
"use strict";
document.documentElement.classList.add("js");
const $ = (q, from = document) => from.querySelector(q), $$ = (q, from = document) => [...from.querySelectorAll(q)];
const calm = matchMedia("(prefers-reduced-motion: reduce)");
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));

/** A menu: a torn strip runs under the line in hand, and `moved` hears which one it is. */
function lines(box, big, moved) {
  const strip = $(".strip", box), all = $$("a, button", box);
  let now;
  const hold = line => {
    now = line;
    all.forEach(x => x.classList.toggle("on", x === line));
    const high = line.offsetHeight;
    strip.style.transform = `translate(${-0.46 * high}px, ${line.offsetTop + (high - strip.offsetHeight) / 2}px) scaleX(${(line.offsetWidth * big + 0.95 * high) / strip.offsetWidth})`;
    moved(line);
  };
  for (const x of all) {
    x.addEventListener("pointerenter", e => e.pointerType === "mouse" && hold(x));
    x.addEventListener("focus", () => hold(x));
    x.addEventListener("click", () => hold(x));
  }
  box.addEventListener("keydown", e => {
    const by = { ArrowDown: 1, ArrowUp: -1 }[e.key];
    if (!by) return;
    e.preventDefault();
    all[(all.indexOf(now) + by + all.length) % all.length].focus({ preventScroll: true });
  });
  hold(all[0]);
  addEventListener("resize", () => hold(now));
  document.fonts.ready.then(() => hold(now));
  return { hold, first: all[0] };
}

// ---------------------------------------------------------------- the table and the shadows

function menu() {
  const scene = $(".scene"), drawing = $(".drawing"), piece = n => $(`[data-piece="${n}"]`);
  const heroes = [["shadow-knight", "man"], ["shadow-witch", "woman"], ["shadow-archer", "master"], ["shadow-giant", "big"], ["shadow-goblin", "boy"]].map(h => h.map(piece));
  const lean = [0.05, 0.045, 0.045, -0.05, 0.12], turn = [-0.012, 0.014, 0, -0.014, -0.012];
  const spring = (stiff, damp) => {
    let x = 0, v = 0;
    return (to, dt) => {
      for (let i = 0; i < 4; i++) {
        v += ((to - x) * stiff - v * damp) * dt / 4;
        x += v * dt / 4;
      }
      return x;
    };
  };
  const lit = heroes.map(() => spring(130, 11)), low = heroes.map(() => spring(90, 16));
  const pop = x => { x = clamp(x) - 1; return 1 + x * x * (2.4 * x + 1.4) };
  const sliding = $$("[data-slides]");
  let who = -1, start = 0, last = 0, seen = true, going = 0;

  function draw(ms) {
    going = 0;
    const still = calm.matches, dt = Math.min(0.05, (ms - last) / 1000), t = still ? 0 : ms / 1000;
    last = ms;
    start ||= ms;
    const age = still ? 99 : (ms - start) / 1000, k = drawing.offsetWidth / 1672;
    heroes.forEach(([shadow, person], i) => {
      const [a, b] = [who === i ? 1 : 0, who >= 0 && who !== i ? 1 : 0];
      const l = still ? a : lit[i](a, dt), d = still ? b : low[i](b, dt);
      const up = Math.max(0, pop((age - 0.35 - 0.11 * i) / 0.55)), size = 1 + 0.06 * l - 0.03 * d;
      // The lamp is never quite still. The feet of a shadow stay where they are.
      const sway = 0.008 * Math.sin(t * (0.62 + 0.06 * i) + i * 1.9) + 0.003 * Math.sin(t * 1.7 + i) + lean[i] * l;
      shadow.style.transform = `matrix(${size},0,${-sway},${size * up * (1 + 0.004 * Math.sin(t * 1.1 + i))},0,0)`;
      const come = pop((age - 0.05 - 0.07 * i) / 0.45);
      const laugh = i === 0 || i === 3 ? Math.max(0, Math.sin(t * 0.45 + i * 1.3)) ** 3 * Math.sin(t * 17) : 0;
      const breath = 0.0045 * Math.sin(t * (1.25 + 0.1 * i) + i * 2.1);
      person.style.transform = `translateY(${(330 * (1 - come) - 1.2 * laugh) * k}px) rotate(${0.004 * Math.sin(t * (0.5 + 0.09 * i) + i) + turn[i] * l}rad) scale(${1 + 0.03 * l},${1 + breath + 0.004 * laugh + 0.035 * l})`;
    });
    // In the game another page pushes the sheet over the table. Here the scroll turns the page.
    const by = still ? 0 : clamp(scrollY / (innerHeight * 0.8)) * 1690 * k;
    for (const x of sliding) x.style.transform = `translateX(${by}px)`;
    if (seen && !still) wake();
  }
  function wake() { going ||= requestAnimationFrame(draw) }

  const box = $(".menu .lines"), m = lines(box, 1.14, l => { who = l.dataset.who === "all" ? -1 : +l.dataset.who; wake() });
  box.addEventListener("pointerleave", () => m.hold($(":focus-visible", box) ?? m.first));
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; if (seen) wake() }).observe(scene);
  calm.addEventListener("change", wake);
  addEventListener("resize", wake);
}

// ---------------------------------------------------------------- what the GM sees, and what the players see

function compare() {
  const box = $(".compare"), range = $("input", box);
  let held = false;
  const show = () => box.style.setProperty("--x", range.value / 100);
  range.addEventListener("input", () => { held = true; show() });
  show();
  // Until someone takes the die, the scroll moves it.
  addEventListener("scroll", () => {
    if (held || calm.matches) return;
    const part = clamp((innerHeight * 0.7 - box.getBoundingClientRect().top) / (innerHeight * 0.75));
    range.value = 20 + 74 * part;
    show();
  }, { passive: true });
}

function cast() {
  const figures = $$(".figure"), about = $$(".about p"), names = $$(".names button");
  const m = lines($(".names"), 1.08, l => [figures, about].forEach(all => all.forEach(x => x.classList.toggle("on", x.dataset.id === l.dataset.id))));
  figures.forEach((f, i) => f.addEventListener("pointerenter", () => m.hold(names[i])));
}

// ---------------------------------------------------------------- a die of twenty faces, in the inks of the logo

function dice() {
  const canvas = $("canvas"), pen = canvas.getContext("2d"), button = $(".dice button"), result = $(".result");
  const g = (1 + Math.sqrt(5)) / 2, INK = "#0f1e1a";
  const add = (a, b, s = 1) => a.map((x, i) => x + b[i] * s), dot = (a, b) => a.reduce((n, x, i) => n + x * b[i], 0);
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const unit = a => a.map(x => x / Math.hypot(...a));
  const corners = [[-1, g, 0], [1, g, 0], [-1, -g, 0], [1, -g, 0], [0, -1, g], [0, 1, g], [0, -1, -g], [0, 1, -g], [g, 0, -1], [g, 0, 1], [-g, 0, -1], [-g, 0, 1]].map(unit);
  const faces = [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]].map(f => {
    const [a, b, c] = f.map(i => corners[i]), mid = unit(add(add(a, b), c));
    return { f, mid, up: unit(add(a, mid, -dot(a, mid))) };
  });
  // Opposite faces make 21, as on a real one.
  const free = [20, 8, 14, 2, 17, 5, 11, 18, 9, 6];
  for (const x of faces) {
    if (x.n) continue;
    x.n = free.shift();
    faces.find(y => dot(x.mid, y.mid) < -0.99).n = 21 - x.n;
  }
  // A turn is three rows. That of a face brings it in front of who looks, with its number upright.
  const times = (m, v) => m.map(r => dot(r, v));
  const spin = (m, axis, by) => {
    const c = Math.cos(by), s = Math.sin(by);
    const cols = [0, 1, 2].map(i => m.map(r => r[i])).map(v => add(add(v.map(x => x * c), cross(axis, v), s), axis, dot(axis, v) * (1 - c)));
    return [0, 1, 2].map(i => cols.map(v => v[i]));
  };
  const rest = x => spin(spin([cross(x.up, x.mid), x.up, x.mid], [1, 0, 0], 0.16), [0, 1, 0], -0.2);
  const light = unit([-0.5, 0.75, 0.6]);

  function draw(m, high, rays) {
    const w = canvas.width, r = w * 0.31, cx = w / 2, cy = w * 0.47 - high * w * 0.13;
    pen.clearRect(0, 0, w, w);
    pen.lineJoin = "round";
    if (rays) {
      pen.fillStyle = rays.color;
      pen.beginPath();
      for (let i = 0; i < 48; i++) {
        const a = i * Math.PI / 24 + 0.05, l = (i % 2 ? 0.335 : i % 4 ? 0.4 : 0.455) * w * rays.size;
        pen.lineTo(cx + Math.cos(a) * l, cy + Math.sin(a) * l);
      }
      pen.fill();
    }
    pen.fillStyle = "#1a282433";
    pen.beginPath();
    pen.ellipse(cx, w * 0.8, r * (0.72 - high * 0.25), r * (0.1 - high * 0.04), 0, 0, 7);
    pen.fill();
    const at = corners.map(v => times(m, v)).map(v => [cx + v[0] * r * (1 + v[2] * 0.12), cy - v[1] * r * (1 + v[2] * 0.12)]);
    for (const x of faces) {
      const n = times(m, x.mid), shine = dot(n, light);
      if (n[2] < 0.06) continue;
      pen.fillStyle = shine > 0.82 ? "#f0c566" : shine > 0.42 ? "#d4a03a" : shine > 0.05 ? "#ac7c22" : "#7c5714";
      pen.beginPath();
      x.f.forEach(i => pen.lineTo(...at[i]));
      pen.closePath();
      pen.fill();
      pen.lineWidth = w * 0.011;
      pen.strokeStyle = INK;
      pen.stroke();
      // The number lies on its face.
      const right = times(m, cross(x.up, x.mid)), up = times(m, x.up), s = 0.795 * r * (1 + n[2] * 0.095);
      pen.save();
      pen.setTransform(right[0], -right[1], -up[0], up[1], cx + n[0] * s, cy - n[1] * s);
      pen.fillStyle = INK;
      pen.font = `800 ${r * 0.36}px Cinzel, serif`;
      pen.textAlign = "center";
      pen.fillText(x.n, 0, r * 0.1);
      if (x.n === 6 || x.n === 9) pen.fillRect(-r * 0.09, r * 0.14, r * 0.18, r * 0.025);
      pen.restore();
    }
  }

  let rolls = 0;
  const wait = () => rolls || draw(rest(faces.find(x => x.n === 20)), 0);
  wait();
  document.fonts.load("800 40px Cinzel").then(wait);

  function roll() {
    const n = 1 + crypto.getRandomValues(new Uint32Array(1))[0] % 20, to = rest(faces.find(x => x.n === n));
    const axis = unit([Math.random() - 0.2, Math.random() + 0.4, Math.random() - 0.5]), turns = 9 + Math.random() * 5;
    const color = { 20: "#d4a03a", 1: "#98241a" }[n], from = performance.now(), me = ++rolls;
    const say = () => { result.textContent = { 20: button.dataset.crit, 1: button.dataset.fumble }[n] ?? n };
    result.textContent = "";
    if (calm.matches) {
      draw(to, 0, color && { color, size: 1 });
      return say();
    }
    (function step() {
      if (me !== rolls) return;
      const ms = performance.now() - from, t = clamp(ms / 1300);
      // Two bounces, the second lower.
      const high = t < 0.5 ? Math.sin(t / 0.5 * Math.PI) : t < 0.8 ? 0.28 * Math.sin((t - 0.5) / 0.3 * Math.PI) : 0;
      const after = clamp((ms - 1200) / 320);
      draw(spin(to, axis, turns * (1 - t) ** 3), high, color && after && { color, size: 1 - (1 - after) ** 3 });
      if (t === 1 && !result.textContent) say();
      if (t < 1 || color && after < 1) requestAnimationFrame(step);
    })();
  }
  button.addEventListener("click", roll);
  canvas.addEventListener("click", roll);
}

if ($(".scene")) [menu, compare, cast, dice].forEach(f => f());
