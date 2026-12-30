// The page works without this file: here is what moves.
"use strict";
document.documentElement.classList.add("js");
const $ = (q, from = document) => from.querySelector(q), $$ = (q, from = document) => [...from.querySelectorAll(q)];
const calm = matchMedia("(prefers-reduced-motion: reduce)");
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));

// ---------------------------------------------------------------- the silent films: they play while someone sees them

let running = !calm.matches && !navigator.connection?.saveData;
const seen = new Set();
const turn = v => { if (running && seen.has(v)) v.play().catch(() => {}); else v.pause() };
const show = (v, yes) => { if (seen.has(v) === yes) return; yes ? seen.add(v) : seen.delete(v); turn(v) };

function films() {
  const watch = new IntersectionObserver(all => all.forEach(e => show(e.target, e.isIntersecting)), { threshold: 0.2 });
  $$("video.back").forEach(v => watch.observe(v));
  const hold = $(".hold"), words = [hold.dataset.go, hold.textContent];
  const say = () => { hold.textContent = words[+running]; $$("video[muted]").forEach(turn) };
  hold.hidden = false;
  hold.addEventListener("click", () => { running = !running; say() });
  say();
}

function head() {
  new IntersectionObserver(([e]) => $(".head").classList.toggle("on", !e.isIntersecting), { rootMargin: "-90px 0px 0px" }).observe($(".hero .logo"));
}

function trailer() {
  const video = $(".screen video"), play = $(".play");
  const start = () => { play.hidden = true; video.controls = true; video.play().catch(() => {}); video.focus({ preventScroll: true }) };
  const stop = () => { video.controls = false; play.hidden = false };
  stop();
  play.addEventListener("click", start);
  $("[data-play]").addEventListener("click", e => {
    e.preventDefault();
    start();
    $(".screen").scrollIntoView({ block: "center" });
  });
  // At the end the cover comes back.
  video.addEventListener("ended", () => { if (document.fullscreenElement) document.exitFullscreen(); video.load(); stop() });
}

// ---------------------------------------------------------------- the world: the scroll tears one sheet and shows the next

function world() {
  const box = $(".world"), reel = $(".reel"), shots = $$(".shot"), pips = $$(".pips li");
  if (calm.matches) {
    const watch = new IntersectionObserver(all => all.forEach(e => show($("video", e.target), e.isIntersecting)), { threshold: 0.6 });
    return shots.forEach(x => watch.observe(x));
  }
  box.classList.add("live");
  reel.style.setProperty("--n", shots.length - 0.5);
  let going = 0;
  const draw = () => {
    going = 0;
    const r = reel.getBoundingClientRect(), high = innerHeight, at = -r.top / high, inside = r.top < high && r.bottom > 0;
    // Each sheet stays for a while and then tears in the second half of its screen.
    const torn = shots.map((_, i) => i ? clamp((at - i + 0.55) / 0.55) : 1), now = torn.filter(p => p > 0.5).length - 1;
    shots.forEach((x, i) => {
      const covered = torn[i + 1] === 1, near = torn[i] > 0 && !covered, v = $("video", x);
      x.style.setProperty("--p", torn[i]);
      x.classList.toggle("near", near);
      const on = inside && near && torn[i] > 0.25;
      if (on && !seen.has(v)) v.currentTime = 0;
      show(v, on);
    });
    pips.forEach((x, i) => x.classList.toggle("on", i === now));
  };
  const wake = () => going ||= requestAnimationFrame(draw);
  addEventListener("scroll", wake, { passive: true });
  addEventListener("resize", wake);
  draw();
}

// ---------------------------------------------------------------- what the GM sees, and what the players see

function compare() {
  const box = $(".compare"), range = $("input", box);
  let held = false;
  const put = () => box.style.setProperty("--x", range.value / 100);
  range.addEventListener("input", () => { held = true; put() });
  put();
  // Until someone takes the die, the scroll moves it.
  addEventListener("scroll", () => {
    if (held || calm.matches) return;
    range.value = 20 + 74 * clamp((innerHeight * 0.7 - box.getBoundingClientRect().top) / (innerHeight * 0.75));
    put();
  }, { passive: true });
}

function phone() {
  const all = $$(".hand img"), names = $$(".turnover button");
  names.forEach((b, i) => b.addEventListener("click", () => {
    all.forEach((x, k) => x.classList.toggle("on", k === i));
    names.forEach(x => x.setAttribute("aria-pressed", x === b));
  }));
}

function cast() {
  const all = $$(".who article"), names = $$(".pick button");
  names.forEach(b => b.addEventListener("click", () => {
    all.forEach(x => x.classList.toggle("on", x.dataset.id === b.dataset.id));
    names.forEach(x => x.setAttribute("aria-pressed", x === b));
  }));
}

// ---------------------------------------------------------------- how many are interested, from GitHub, now and every two minutes

function live() {
  const ask = path => fetch("https://api.github.com/repos/thadoom/oxide20" + path).then(r => r.ok ? r.json() : Promise.reject(r.status));
  const put = (what, n) => { const x = $(`[data-live=${what}]`); x.textContent = n.toLocaleString(document.documentElement.lang); x.parentNode.hidden = !n };
  const look = async () => {
    if (document.hidden) return;
    try {
      const [all, repo] = await Promise.all([ask("/releases?per_page=100"), ask("")]);
      put("downloads", all.flatMap(r => r.assets).filter(a => a.name === "Oxide20-Setup.exe").reduce((n, a) => n + a.download_count, 0));
      put("stars", repo.stargazers_count);
      $(".live-now dl").hidden = false;
    } catch { /* GitHub does not answer: the words are enough. */ }
  };
  look();
  setInterval(look, 120000);
  document.addEventListener("visibilitychange", look);
}

if ($(".hero")) [live, films, head, trailer, world, phone, compare, cast].forEach(f => f());
