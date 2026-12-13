// Film helpers. Every call adds tweens to a paused, seekable GSAP timeline.
const BEAT = 60 / 128;
const BAR = BEAT * 4;

// Camera: centre plane point (px, py) on the frame at scale s.
function camState(sel, px, py, s, clamp) {
  let x = 960 - px * s;
  let y = 540 - py * s;
  if (clamp) {
    const el = document.querySelector(sel);
    const w = el.offsetWidth * s;
    const h = el.offsetHeight * s;
    x = w <= 1920 ? (1920 - w) / 2 : Math.min(0, Math.max(1920 - w, x));
    y = h <= 1080 ? (1080 - h) / 2 : Math.min(0, Math.max(1080 - h, y));
  }
  return { x, y, scale: s };
}
function camSet(tl, sel, px, py, s, at, clamp = true) {
  tl.set(sel, camState(sel, px, py, s, clamp), at);
}
function cam(tl, sel, px, py, s, at, dur = 0.5, ease = "power3.inOut", clamp = true) {
  tl.to(sel, { ...camState(sel, px, py, s, clamp), duration: dur, ease }, at);
}

// A short decaying shake for a miss.
function jolt(tl, sel, at, amp = 10) {
  const k = [1, -0.7, 0.45, -0.25, 0.1, 0];
  k.forEach((v, i) => {
    tl.to(sel, { x: v * amp, y: -v * amp * 0.5, duration: 0.03, ease: "none" }, at + i * 0.03);
  });
}

// Words blur in one after another, no translate.
function wordsIn(tl, sel, at, gap = 0.067, dur = 0.16, blur = 8) {
  tl.fromTo(
    sel,
    { opacity: 0, filter: `blur(${blur}px)` },
    { opacity: 1, filter: "blur(0px)", duration: dur, ease: "power2.out", stagger: gap },
    at,
  );
}
function wordsOut(tl, sel, at, gap = 0.03, dur = 0.14) {
  tl.to(sel, { opacity: 0, filter: "blur(8px)", duration: dur, ease: "power2.in", stagger: gap }, at);
}
// Words go from grey to their colour in place.
function wordsInk(tl, sel, at, from = "#ffffff38", to = "#ffffff", gap = 0.08) {
  tl.fromTo(sel, { color: from }, { color: to, duration: 0.12, ease: "none", stagger: gap }, at);
}

function capIn(tl, sel, at) {
  tl.fromTo(sel, { opacity: 0, filter: "blur(6px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.16, ease: "power2.out" }, at);
}
function capOut(tl, sel, at) {
  tl.to(sel, { opacity: 0, filter: "blur(6px)", duration: 0.12, ease: "power2.in" }, at);
}
function tagIn(tl, sel, at) {
  tl.fromTo(sel, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "expo.out" }, at);
}
function tagOut(tl, sel, at) {
  tl.to(sel, { opacity: 0, scale: 0.9, duration: 0.12, ease: "power2.in" }, at);
}

// Whips: one smooth exit, arrival lands blurred and sharpens.
function whipOut(tl, sel, at, dx = 0, dy = -1, dur = 0.22) {
  tl.to(sel, { x: `+=${dx * 1400}`, y: `+=${dy * 900}`, filter: "blur(18px)", opacity: 0, duration: dur, ease: "power3.in" }, at);
}
function whipIn(tl, sel, at, dx = 0, dy = 1, dur = 0.32) {
  tl.fromTo(
    sel,
    { yPercent: dy * 60, xPercent: dx * 60, filter: "blur(18px)", opacity: 0 },
    { yPercent: 0, xPercent: 0, filter: "blur(0px)", opacity: 1, duration: dur, ease: "expo.out" },
    at,
  );
}

// Iris from a point onto the world underneath.
function iris(tl, sel, cx, cy, at, dur = 0.3, ease = "power3.in") {
  tl.fromTo(
    sel,
    { clipPath: `circle(0px at ${cx}px ${cy}px)` },
    { clipPath: `circle(2300px at ${cx}px ${cy}px)`, duration: dur, ease },
    at,
  );
}

// Pointer flight on a gentle arc with a fading trail (adapted from motion.js).
function fly(tl, sel, from, to, at, dur) {
  const mid = [
    (from[0] + to[0]) / 2 - (to[1] - from[1]) * 0.06,
    (from[1] + to[1]) / 2 + (to[0] - from[0]) * 0.06,
  ];
  tl.set(sel, { x: from[0], y: from[1], scale: 1, rotation: 0, opacity: 1 }, at);
  tl.to(sel, { x: mid[0], y: mid[1], rotation: 6, duration: dur * 0.42, ease: "power2.in" }, at);
  tl.to(sel, { x: to[0], y: to[1], rotation: 0, duration: dur * 0.58, ease: "expo.out" }, at + dur * 0.42);
  const counts = (tl.flyCounts ||= {});
  const n = counts[sel] || 0;
  const trail = sel + "-trail-" + n;
  if (document.querySelector(trail)) {
    counts[sel] = n + 1;
    const a = Math.hypot(mid[0] - from[0], mid[1] - from[1]);
    const total = a + Math.hypot(to[0] - mid[0], to[1] - mid[1]);
    tl.set(trail, { attr: { d: `M${from.join(" ")} L${mid.join(" ")} L${to.join(" ")}` }, strokeDasharray: total, strokeDashoffset: total, opacity: 0.5 }, at);
    tl.to(trail, { strokeDashoffset: total - a, duration: dur * 0.42, ease: "power2.in" }, at);
    tl.to(trail, { strokeDashoffset: 0, duration: dur * 0.58, ease: "expo.out" }, at + dur * 0.42);
    tl.to(trail, { opacity: 0, duration: 0.2, ease: "power2.out" }, at + dur);
  }
}
// Click: the pointer compresses, the ring fires on the same frame.
function press(tl, sel, ring, point, at, miss = false, base = 1) {
  if (ring) {
    tl.set(ring, { x: point[0], y: point[1], scale: 0.4, opacity: 1 }, at);
    if (miss) tl.to(ring, { scale: 1, opacity: 0.9, duration: 0.2, ease: "expo.out" }, at);
    else tl.to(ring, { scale: 1.25, opacity: 0, duration: 0.38, ease: "power2.out" }, at);
  }
  tl.to(sel, { scale: 0.8 * base, duration: 0.06, ease: "power2.in" }, at - 0.03);
  tl.to(sel, { scale: base, duration: 0.16, ease: "back.out(2)" }, at + 0.03);
}
// Glide without a trail (a person's hand).
function glide(tl, sel, to, at, dur, ease = "power2.inOut") {
  tl.to(sel, { x: to[0], y: to[1], duration: dur, ease }, at);
}

// Shot wrappers stay untimed (their videos are the clips); show each over its window.
function shots(tl, scene) {
  document.querySelectorAll('[data-composition-id="' + scene + '"] [data-shot]').forEach((el) => {
    const [start, dur] = el.dataset.shot.split(",").map(Number);
    tl.set(el, { opacity: start <= 0 ? 1 : 0 }, 0);
    if (start > 0) tl.set(el, { opacity: 1 }, start);
    tl.set(el, { opacity: 0 }, start + dur);
  });
}

// Plain-text words split into letters so headlines can ripple in letter by letter.
function splitLetters(el) {
  if (el.dataset.split || el.children.length || el.classList.contains("gw")) return false;
  const text = el.textContent;
  if (text.length < 2) return false;
  el.textContent = "";
  for (const ch of text) {
    const c = document.createElement("span");
    c.className = "c";
    c.textContent = ch;
    el.appendChild(c);
  }
  el.dataset.split = "1";
  return true;
}
// Headline words rise into place, each one letter by letter; out, they lift away.
function hlIn(tl, sel, at, gap = 0.055, dur = 0.62) {
  document.querySelectorAll(sel).forEach((el, i) => {
    const t = at + i * gap;
    if (splitLetters(el) || el.dataset.split) {
      tl.set(el, { opacity: 1, yPercent: 0, filter: "blur(0px)" }, t);
      tl.fromTo(
        el.querySelectorAll(".c"),
        { yPercent: 70, opacity: 0, rotation: 6, filter: "blur(5px)" },
        { yPercent: 0, opacity: 1, rotation: 0, filter: "blur(0px)", duration: dur, ease: "expo.out", stagger: 0.018 },
        t,
      );
    } else {
      tl.fromTo(
        el,
        { yPercent: 55, opacity: 0, filter: "blur(6px)" },
        { yPercent: 0, opacity: 1, filter: "blur(0px)", duration: dur, ease: "expo.out" },
        t,
      );
    }
  });
}
function hlOut(tl, sel, at, gap = 0.025, dur = 0.34) {
  tl.to(sel, { yPercent: -45, opacity: 0, filter: "blur(6px)", duration: dur, ease: "power2.in", stagger: gap }, at);
}
// A key word warms from ink to blue once it has landed.
function keyIn(tl, sel, at, color = "#2f6fe4") {
  tl.to(sel, { color, duration: 0.45, ease: "power2.inOut" }, at);
}
// What the person says: the chip pops, the words wipe in and the voice bars move while they speak.
function saidIn(tl, chip, at, dur = 1.0, talk = 1.6) {
  tl.fromTo(chip, { scale: 0.86 }, { scale: 1, duration: 0.45, ease: "back.out(2)" }, at);
  tl.fromTo(
    chip + " .sx",
    { clipPath: "inset(0 100% 0 0)" },
    { clipPath: "inset(0 0% 0 0)", duration: dur, ease: "power2.out" },
    at + 0.05,
  );
  voiceBars(tl, chip, at + 0.05, talk);
}
function voiceBars(tl, chip, at, talk) {
  [[0.35, 0.16], [0.25, 0.12], [0.45, 0.2], [0.3, 0.14]].forEach(([lo, d], i) => {
    const n = Math.max(1, Math.round(talk / d / 2) * 2 - 1);
    tl.fromTo(
      chip + " .voice-bars i:nth-child(" + (i + 1) + ")",
      { scaleY: lo },
      { scaleY: 1, duration: d, ease: "sine.inOut", yoyo: true, repeat: n },
      at + i * 0.04,
    );
  });
}
// A window or bar rises in from below and settles.
function riseIn(tl, sel, at, dy = 240, dur = 0.9) {
  tl.fromTo(sel, { y: dy, scale: 0.94, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: dur, ease: "expo.out" }, at);
}
// Everything in a scene lifts out together, handing the frame to the next scene.
function liftOut(tl, sel, at, dy = -180, dur = 0.5) {
  tl.to(sel, { y: "+=" + dy, opacity: 0, filter: "blur(8px)", duration: dur, ease: "power2.in" }, at);
}
// Pinned tags and captions.
function popIn(tl, sel, at) {
  tl.fromTo(sel, { opacity: 0, scale: 0.7, y: 10 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(2)" }, at);
}
function popOut(tl, sel, at) {
  tl.to(sel, { opacity: 0, scale: 0.9, duration: 0.18, ease: "power2.in" }, at);
}
function capShow(tl, sel, at, until) {
  tl.fromTo(sel, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, at);
  if (until) tl.to(sel, { opacity: 0, y: -12, duration: 0.25, ease: "power2.in" }, until);
}
// Camera on a stage element: centre stage point (px, py) at scale s.
function look(tl, sel, px, py, s, at, dur = 0.9, ease = "power3.inOut") {
  tl.to(sel, { x: 960 - px * s, y: 540 - py * s, scale: s, duration: dur, ease }, at);
}
function lookSet(tl, sel, px, py, s, at) {
  tl.set(sel, { x: 960 - px * s, y: 540 - py * s, scale: s }, at);
}
// Check badge stroke.
function checkIn(tl, sel, at) {
  tl.fromTo(sel, { scale: 0.2 }, { scale: 1, duration: 0.5, ease: "back.out(2.2)" }, at);
  tl.fromTo(sel + " path", { strokeDashoffset: 60 }, { strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }, at + 0.12);
}
