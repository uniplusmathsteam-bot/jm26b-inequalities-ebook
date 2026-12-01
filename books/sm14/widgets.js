/**
 * 3D explorers for the teaching panels on pages 1 and 2 (book.json "explorers").
 * Each one redraws a printed panel as a model the reader can turn by dragging,
 * and steps through the panel's own statements in order.
 */

import { C, S, T, H, scene, slider, readout, intro, fmt } from "../../engine/widgets/kit.js";

const W = 620;
const HT = 400;
const DEG = Math.PI / 180;
const YELLOW = "#fff2a8";
const SKY = "#bfe3f7";
const PLANE = "#f3f1ec";

const add = (a, b) => a.map((v, i) => v + b[i]);
const sub = (a, b) => a.map((v, i) => v - b[i]);
const mul = (a, k) => a.map((v) => v * k);
const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
const len = (a) => Math.hypot(...a);
const unit = (a) => mul(a, 1 / len(a));
const angleAt = (v, p, q) => Math.acos(Math.max(-1, Math.min(1, dot(unit(sub(p, v)), unit(sub(q, v)))))) / DEG;

/**
 * A turnable picture: drag to change the view. `draw(v)` gets a pen whose
 * methods take world points [x, y, z] with z up and the plane at z = 0.
 */
function view3d(root, { scale = 54, yaw = -32, pitch = 24, centre = [0, 0, 1], draw }) {
  const svg = scene(W, HT);
  svg.style.touchAction = "none";
  svg.style.cursor = "grab";
  const home = { yaw, pitch };
  const cam = { ...home };

  const P = (p) => {
    const q = sub(p, centre);
    const a = cam.yaw * DEG;
    const e = cam.pitch * DEG;
    const x = q[0] * Math.cos(a) - q[1] * Math.sin(a);
    const y = q[0] * Math.sin(a) + q[1] * Math.cos(a);
    return [W / 2 + scale * x, HT / 2 - scale * (y * Math.sin(e) + q[2] * Math.cos(e))];
  };
  const pts = (list) => list.map((p) => P(p).map((v) => v.toFixed(1)).join(",")).join(" ");

  const pen = {
    P,
    poly(list, fill, attrs = {}) {
      S("polygon", { points: pts(list), fill, stroke: attrs.stroke || "#555", "stroke-width": attrs.width || 1.2, "stroke-dasharray": attrs.dash, "fill-opacity": attrs.opacity ?? 0.75, "stroke-linejoin": "round" }, svg);
    },
    seg(a, b, color = C.line, attrs = {}) {
      const [x1, y1] = P(a);
      const [x2, y2] = P(b);
      S("line", { x1, y1, x2, y2, stroke: color, "stroke-width": attrs.width || 2, "stroke-dasharray": attrs.dash, "stroke-linecap": "round" }, svg);
    },
    dot(p, color = C.line, r = 3.5) {
      const [x, y] = P(p);
      S("circle", { cx: x, cy: y, r, fill: color }, svg);
    },
    /** A label pushed `gap` px away from `from` on the screen, so it clears the lines that meet at p. */
    label(p, text, { from = centre, color = C.line, gap = 15, size = 16, italic = true, weight = 400 } = {}) {
      const [x, y] = P(p);
      const [fx, fy] = P(from);
      let dx = x - fx;
      let dy = y - fy;
      const d = Math.hypot(dx, dy) || 1;
      dx /= d;
      dy /= d;
      T(svg, x + dx * gap, y + dy * gap + size * 0.35, text, { "font-size": size, fill: color, "text-anchor": "middle", "font-style": italic ? "italic" : "normal", "font-weight": weight, "font-family": "Cambria, 'Times New Roman', serif" });
    },
    /** Small square at v between directions a and b (3D vectors). */
    right(v, a, b, color = C.green, s = 0.32) {
      const ua = mul(unit(a), s);
      const ub = mul(unit(b), s);
      pen.poly([v, add(v, ua), add(add(v, ua), ub), add(v, ub)], color === C.green ? C.greenSoft : "#dcecff", { stroke: color, width: 1.4, opacity: 0.9 });
    },
    /** Filled wedge at v from the direction of p to the direction of q. */
    wedge(v, p, q, color = C.red, r = 0.7) {
      const a = unit(sub(p, v));
      const b = unit(sub(q, v));
      const th = Math.acos(Math.max(-1, Math.min(1, dot(a, b))));
      const list = [v];
      for (let i = 0; i <= 24; i++) {
        const t = (th * i) / 24;
        const k1 = Math.sin(th - t) / Math.sin(th || 1e-6);
        const k2 = Math.sin(t) / Math.sin(th || 1e-6);
        list.push(add(v, mul(add(mul(a, k1), mul(b, k2)), r)));
      }
      pen.poly(list, color, { stroke: color, width: 1.2, opacity: 0.35 });
    },
    text(x, y, s, attrs = {}) {
      T(svg, x, y, s, { "font-size": 15, ...attrs });
    },
  };

  const redraw = () => {
    [...svg.children].forEach((c) => c.tagName !== "defs" && c.remove());
    draw(pen);
  };

  let drag = null;
  svg.addEventListener("pointerdown", (e) => {
    drag = { x: e.clientX, y: e.clientY, yaw: cam.yaw, pitch: cam.pitch };
    svg.setPointerCapture(e.pointerId);
    svg.style.cursor = "grabbing";
    e.stopPropagation();
  });
  svg.addEventListener("pointermove", (e) => {
    if (!drag) return;
    cam.yaw = drag.yaw - (e.clientX - drag.x) * 0.5;
    cam.pitch = Math.max(-5, Math.min(88, drag.pitch + (e.clientY - drag.y) * 0.4));
    redraw();
  });
  const end = () => {
    drag = null;
    svg.style.cursor = "grab";
  };
  svg.addEventListener("pointerup", end);
  svg.addEventListener("pointercancel", end);

  const tools = H("div", { class: "g-btns" }, [
    H("button", { type: "button", onclick: () => { Object.assign(cam, home); redraw(); } }, ["Reset view"]),
    H("button", { type: "button", onclick: () => { cam.pitch = 88; redraw(); } }, ["View from above"]),
    H("span", { style: "color:#6b7280;font-size:13px;align-self:center" }, ["Drag the picture to turn it."]),
  ]);
  root.append(svg, tools);
  return { redraw, svg };
}

/** ◂ Step k / n ▸ with the step's sentence; calls back with the step index. */
function stepper(lines, onChange) {
  let at = 0;
  const cap = H("p", { class: "g-intro", style: "margin:6px 0 0;min-height:2.6em" });
  const count = H("strong", { style: "min-width:6.5em;text-align:center;align-self:center" });
  const back = H("button", { type: "button", onclick: () => go(at - 1) }, ["◂ Back"]);
  const next = H("button", { type: "button", onclick: () => go(at + 1) }, ["Next ▸"]);
  const el = H("div", {}, [H("div", { class: "g-btns" }, [back, count, next]), cap]);
  function go(i) {
    at = Math.max(0, Math.min(lines.length - 1, i));
    count.textContent = `Step ${at + 1} / ${lines.length}`;
    back.disabled = at === 0;
    next.disabled = at === lines.length - 1;
    cap.replaceChildren(...lines[at].split("**").map((part, j) => {
      const nodes = [...intro(part).childNodes];
      return j % 2 ? H("strong", {}, nodes) : H("span", {}, nodes);
    }));
    onChange(at);
  }
  return { el, go, get: () => at };
}

function planeSheet(v, half = 3.2, cx = 0, cy = 0) {
  v.poly([[cx - half, cy - half, 0], [cx + half, cy - half, 0], [cx + half, cy + half, 0], [cx - half, cy + half, 0]], PLANE, { stroke: "#666", dash: "8 3 2 3", opacity: 0.9 });
}

/* ---------- Projection ---------- */
function projection(root) {
  let step = 0;
  const hS = slider({ label: "Height of A", min: 1, max: 4, step: 0.5, value: 3, play: false, fmt: (x) => fmt(x, 1) });
  const dS = slider({ label: "Line through B (direction)", min: 0, max: 180, step: 15, value: 30, fmt: (x) => `${x}°` });
  const view = view3d(root, {
    centre: [0, 0, 1.4],
    draw(v) {
      const h = hS.get();
      const A = [0, 0, h];
      const B = [0, 0, 0];
      planeSheet(v);
      if (step >= 2) {
        for (const a of [dS.get(), dS.get() + 60, dS.get() + 120]) {
          const u = [Math.cos(a * DEG), Math.sin(a * DEG), 0];
          v.seg(mul(u, -2.2), mul(u, 2.2), "#777", { width: 1.4, dash: "5 4" });
        }
        const u = [Math.cos(dS.get() * DEG), Math.sin(dS.get() * DEG), 0];
        v.seg(mul(u, -2.2), mul(u, 2.2), C.blue, { width: 2.4 });
        v.right(B, [0, 0, 1], u);
      }
      if (step >= 1) {
        const top = [0, 0, h + 1.1];
        const [x, y] = v.P(top);
        S("circle", { cx: x, cy: y, r: 11, fill: "#ffd23f", stroke: "#f0a030", "stroke-width": 2 }, view.svg);
        v.seg(top, B, C.amber, { width: 1.6, dash: "3 4" });
      }
      v.seg(B, A, C.line, { width: 2.6 });
      v.dot(A);
      v.label(A, "A", { from: B, gap: 14 });
      if (step >= 1) {
        v.dot(B, C.red);
        v.label(B, "B", { from: [1, 1, 0.3], color: C.red });
        v.text(16, HT - 16, "B = projection of A on plane", { fill: C.red, "font-style": "italic" });
      }
    },
  });
  const r = readout();
  const st = stepper([
    "$A$ is a point above the plane. $AB$ is a vertical pole.",
    "Light shines straight down: the shadow of $A$ falls at $B$. $B$ is vertically below $A$, so **$B$ is the projection of $A$ on the plane**.",
    "$AB$ is perpendicular to the plane: turn the blue line through $B$, and the angle with $AB$ stays $90^\\circ$.",
  ], (i) => { step = i; dS.el.style.display = i >= 2 ? "" : "none"; update(); });
  function update() {
    view.redraw();
    r.set(step >= 2 ? "AB \\perp \\text{plane}" : step >= 1 ? "B \\text{ is vertically below } A" : "AB \\text{ is a vertical pole}", null,
      "1. AB is a vertical pole  2. AB is perpendicular to the plane  3. B is vertically below A");
  }
  hS.on(update);
  dS.on(update);
  root.prepend(intro("Projection: the point on the plane vertically below a point."));
  root.append(st.el, hS.el, dS.el, r.el);
  st.go(0);
}

/* ---------- Three Perpendicular Theorem ---------- */
function threePerp(root) {
  let step = 0;
  const u = unit([1, 0.5, 0]);
  const P0 = sub([0.5, -1.5, 0], mul(u, 1.5));
  const B = [-1.5, -0.5, 0];
  const A = [-1.5, -0.5, 3];
  const tFoot = dot(sub(B, P0), u);
  const cS = slider({ label: "Slide C along the line", min: -0.6, max: 4, step: 0.1, value: 0, fmt: (x) => fmt(x, 1) });
  const view = view3d(root, {
    centre: [0.4, 0.6, 1.1],
    yaw: -20,
    draw(v) {
      const C_ = add(P0, mul(u, cS.get()));
      const D = add(P0, mul(u, 4.6));
      const near = Math.abs(cS.get() - tFoot) < 0.051;
      planeSheet(v, 3.6, 0.6, 0.6);
      v.seg(add(P0, mul(u, -1.3)), add(P0, mul(u, 4.6)), C.line, { width: 1.4 });
      v.seg(A, B, C.line, { width: 2.2 });
      v.right(B, [0, 0, 1], sub(C_, B));
      v.seg(B, C_, C.blue, { width: 2.6 });
      v.seg(A, C_, step >= 1 ? C.blue : "#555", { width: step >= 1 ? 2.6 : 1.6, dash: step >= 1 ? undefined : "3 4" });
      if (near) {
        v.right(C_, sub(D, C_), sub(B, C_), C.blue, 0.28);
        v.right(C_, sub(D, C_), sub(A, C_), C.blue, 0.28);
      } else {
        v.wedge(C_, D, B, C.green, 0.55);
        v.wedge(C_, D, A, C.blue, 0.8);
      }
      for (const [p, s] of [[A, "A"], [B, "B"], [D, "D"]]) {
        v.dot(p);
        v.label(p, s, { from: C_ });
      }
      v.dot(C_, C.red);
      v.label(C_, "C", { from: [C_[0], C_[1] + 1, 1], color: C.red });
    },
  });
  const r = readout();
  const st = stepper([
    "Given that $B$ is the projection of $A$ on the plane. $C$ and $D$ are on a line in the plane.",
    "Slide $C$ along the line and watch $\\angle ACD$ (blue) and $\\angle BCD$ (green). They become $90^\\circ$ at the same place.",
    "If $AC \\perp CD$, then $BC \\perp CD$. If $BC \\perp CD$, then $AC \\perp CD$.",
  ], (i) => { step = i; update(); });
  function update() {
    view.redraw();
    const C_ = add(P0, mul(u, cS.get()));
    const D = add(P0, mul(u, 4.6));
    const a = angleAt(C_, A, D);
    const b = angleAt(C_, B, D);
    const both = Math.abs(cS.get() - tFoot) < 0.051;
    r.set(`\\angle ACD = ${both ? "90" : fmt(a, 1)}^\\circ,\\quad \\angle BCD = ${both ? "90" : fmt(b, 1)}^\\circ`, both,
      both ? "AC ⊥ CD and BC ⊥ CD together." : "Keep sliding C.", { yes: "both 90°", no: "not 90°" });
  }
  cS.on(update);
  root.prepend(intro("Three Perpendicular Theorem"));
  root.append(st.el, cS.el, r.el, H("div", { class: "g-btns" }, [H("button", { type: "button", onclick: () => cS.set(Math.round(tFoot * 10) / 10) }, ["Put C where BC ⊥ CD"])]));
  cS.set(Math.round(tFoot * 10) / 10 + 1.6);
  st.go(0);
}

/* ---------- Angle between line and plane ---------- */
function linePlane(root) {
  let step = 0;
  const C_ = [-2.2, -0.6, 0];
  const hS = slider({ label: "Height of A", min: 0.5, max: 4, step: 0.25, value: 2.5, play: false, fmt: (x) => fmt(x, 2) });
  const aS = slider({ label: "Turn A around C", min: -60, max: 60, step: 5, value: 15, fmt: (x) => `${x}°` });
  const pos = () => {
    const a = aS.get() * DEG;
    return [C_[0] + 3.6 * Math.cos(a), C_[1] + 3.6 * Math.sin(a), hS.get()];
  };
  const view = view3d(root, {
    centre: [0, 0, 1],
    draw(v) {
      const A = pos();
      const B = [A[0], A[1], 0];
      planeSheet(v, 3.4);
      if (step >= 2) {
        v.seg(C_, B, C.green, { width: 2.6 });
        v.wedge(C_, B, A, C.red, 0.9);
      }
      if (step >= 1) {
        v.seg(A, B, "#555", { width: 1.6, dash: "4 4" });
        v.right(B, [0, 0, 1], sub(C_, B), C.green, 0.25);
        v.dot(B, C.red);
        v.label(B, "B", { from: [0, 0, 1.6], color: C.red });
      }
      v.seg(C_, A, C.line, { width: 2.6 });
      v.seg(C_, add(C_, mul(sub(C_, A), 0.35)), C.line, { width: 1.4, dash: "3 4" });
      v.dot(A);
      v.label(A, "A", { from: C_ });
      v.dot(C_, "#b8860b");
      v.label(C_, "C", { from: add(C_, [0.6, -1, -1.6]), color: "#b8860b" });
      v.text(16, HT - 16, "C = 相交點 (where AC meets the plane)", { fill: "#b8860b" });
    },
  });
  const r = readout();
  const st = stepper([
    "Angle between line and plane (線面夾角): first find 相交點, the point $C$ where the line $AC$ meets the plane.",
    "Project $A$ on the plane: $B$ is the projection, vertically below $A$.",
    "$CB$ is the projection of $AC$. The required angle is the acute angle between the line and its projection: **$\\angle ACB$**.",
  ], (i) => { step = i; update(); });
  function update() {
    view.redraw();
    const A = pos();
    const B = [A[0], A[1], 0];
    const cb = len(sub(B, C_));
    r.set(step >= 2 ? `\\tan\\angle ACB = \\dfrac{AB}{CB} = \\dfrac{${fmt(A[2], 2)}}{${fmt(cb, 2)}},\\quad \\angle ACB = ${fmt(Math.atan2(A[2], cb) / DEG, 1)}^\\circ` : step >= 1 ? "AB \\perp \\text{plane}" : "C = \\text{相交點}", null,
      step >= 2 ? "Change the height of A: the angle with the plane changes with it." : "");
  }
  hS.on(update);
  aS.on(update);
  root.prepend(intro("Angle between line and plane (線面夾角 → 相交點)"));
  root.append(st.el, hS.el, aS.el, r.el);
  st.go(0);
}

/* ---------- Height of a tetrahedron: Volume = Volume ---------- */
function heightVolume(root) {
  const V = [[0, 0, 0], [6, 0, 0], [2, 5, 0], [2.4, 1.8, 4.6]];
  const faces = [[0, 1, 2], [0, 1, 3], [1, 2, 3], [0, 2, 3]];
  let k = 0;
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const info = (f) => {
    const [a, b, c] = faces[f].map((i) => V[i]);
    const top = V[[0, 1, 2, 3].find((i) => !faces[f].includes(i))];
    const n = cross(sub(b, a), sub(c, a));
    const area = len(n) / 2;
    const nu = unit(n);
    const hgt = Math.abs(dot(sub(top, a), nu));
    const foot = sub(top, mul(nu, dot(sub(top, a), nu)));
    return { area, hgt, foot, top, pts: [a, b, c] };
  };
  const view = view3d(root, {
    centre: [2.6, 1.8, 1.6],
    scale: 44,
    yaw: -20,
    pitch: 20,
    draw(v) {
      const g = info(k);
      v.poly(g.pts, YELLOW, { stroke: "#8a7a00", opacity: 0.85 });
      const edges = [[0, 1], [1, 2], [2, 0], [0, 3], [1, 3], [2, 3]];
      for (const [i, j] of edges) v.seg(V[i], V[j], C.line, { width: 2 });
      v.seg(g.top, g.foot, C.red, { width: 2.2, dash: "3 4" });
      v.dot(g.foot, C.red, 3);
      v.dot(g.top, C.red, 4.5);
      "PQRS".split("").forEach((s, i) => { v.dot(V[i]); v.label(V[i], s, { from: [2.6, 1.8, 1.6] }); });
    },
  });
  const r = readout();
  const pick = H("div", { class: "g-btns" });
  const names = ["PQR", "PQS", "QRS", "PRS"];
  names.forEach((nm, i) => pick.append(H("button", { type: "button", onclick: () => { k = i; update(); } }, [`Base ${nm}`])));
  function update() {
    [...pick.children].forEach((b, i) => b.classList.toggle("on", i === k));
    view.redraw();
    const g = info(k);
    r.set(`V = \\tfrac{1}{3} \\times ${fmt(g.area, 2)} \\times ${fmt(g.hgt, 2)} = ${fmt((g.area * g.hgt) / 3, 2)}`, null,
      `Base ${names[k]} (yellow), height from the opposite vertex (red). Every choice gives the same volume.`);
  }
  root.prepend(intro("Angle between line and plane (height) — Volume = Volume. Any face can be the base: $\\tfrac{1}{3} \\times$ base area $\\times$ height is the same every time, so a height that is hard to see can be found from a volume you already know."));
  root.append(pick, r.el);
  update();
}

/* ---------- Angle between plane and plane ---------- */
function planePlane(root) {
  let step = 0;
  const fS = slider({ label: "Fold the blue plane: ∠AKB", min: 30, max: 180, step: 5, value: 180, fmt: (x) => `${x}°` });
  const view = view3d(root, {
    centre: [0, 0, 0.8],
    yaw: -22,
    pitch: 18,
    draw(v) {
      const th = fS.get() * DEG;
      const w = [Math.cos(th), 0, Math.sin(th)];
      const L0 = [0, -2.4, 0];
      const L1 = [0, 2.4, 0];
      v.poly([L0, L1, [3.2, 2.4, 0], [3.2, -2.4, 0]], YELLOW, { stroke: "#8a7a00", opacity: 0.85 });
      v.poly([L0, L1, add(L1, mul(w, 3.2)), add(L0, mul(w, 3.2))], SKY, { stroke: "#2a7ab0", opacity: 0.7 });
      v.seg([0, -3, 0], [0, 3, 0], C.line, { width: 2.2, dash: step === 0 ? "6 4" : undefined });
      v.label([0, 3, 0], "L", { from: [0, 0, 0] });
      const K = [0, 0, 0];
      const A = mul(w, 2.3);
      const B = [2.3, 0, 0];
      if (step >= 1) {
        v.seg(K, A, "#333", { width: 2, dash: "3 4" });
        v.seg(K, B, "#333", { width: 2, dash: "3 4" });
        v.right(K, [0, 1, 0], A, C.green, 0.3);
        v.right(K, [0, 1, 0], B, C.green, 0.3);
        if (step >= 2 && fS.get() < 178) v.wedge(K, A, B, C.red, 0.8);
        for (const [p, s] of [[A, "A"], [B, "B"]]) { v.dot(p); v.label(p, s, { from: K }); }
        v.dot(K);
        v.label(K, "K", { from: [0.6, 0.8, 0.6], gap: 16 });
      }
      v.text(16, HT - 16, "L = 相交線 (where the two planes meet)", { fill: C.green });
    },
  });
  const r = readout();
  const st = stepper([
    "Angle between plane and plane (面面夾角): first find 相交線, the line $L$ where the two planes meet.",
    "From one point $K$ on $L$, draw $KA \\perp L$ in one plane and $KB \\perp L$ in the other plane.",
    "Fold the blue plane up. The angle between the planes is **$\\angle AKB$**: the acute angle between two lines which are $\\perp$ to 相交線.",
  ], (i) => { step = i; update(); });
  function update() {
    view.redraw();
    const t = fS.get();
    r.set(step >= 2 ? `\\angle AKB = ${t}^\\circ${t > 90 ? `,\\ \\text{acute angle} = 180^\\circ - ${t}^\\circ = ${180 - t}^\\circ` : ""}` : "L = \\text{相交線}", null,
      step >= 2 ? (t >= 180 ? "Flat: drag the slider to fold." : "") : "");
  }
  fS.on(update);
  root.prepend(intro("Angle between plane and plane (面面夾角 → 相交線)"));
  root.append(st.el, fS.el, r.el);
  st.go(0);
  fS.set(120);
}

/* ---------- No 相交線 → extend the plane ---------- */
function extendPlane(root) {
  let step = 0;
  const A = [3, 2.5, 3];
  const C_ = [0, 0, 0];
  const bS = slider({ label: "Height of B", min: 0.5, max: 2, step: 0.25, value: 1, play: false, fmt: (x) => fmt(x, 2) });
  const geo = () => {
    const B = [-1, 1.5, bS.get()];
    const F = add(B, mul(sub(B, A), B[2] / (A[2] - B[2])));
    const D = [A[0], A[1], 0];
    const E = [B[0], B[1], 0];
    const u = unit(sub(C_, F));
    const G = add(F, mul(u, dot(sub(D, F), u)));
    return { B, F, D, E, G };
  };
  const view = view3d(root, {
    centre: [0.2, 0.8, 1],
    scale: 40,
    yaw: -15,
    pitch: 24,
    draw(v) {
      const { B, F, D, E, G } = geo();
      const lo = Math.min(F[0], -3.5) - 0.6;
      v.poly([[lo, -2.2, 0], [4.4, -2.2, 0], [4.4, 3.6, 0], [lo, 3.6, 0]], PLANE, { stroke: "#666", dash: "8 3 2 3", opacity: 0.9 });
      if (step >= 2) {
        v.poly([F, B, C_], SKY, { stroke: "#2a7ab0", opacity: 0.6, dash: "4 3" });
        v.seg(F, step >= 3 ? G : C_, C.green, { width: 2.6 });
        v.seg(E, F, "#555", { width: 1.2, dash: "3 4" });
      }
      v.poly([A, B, C_], YELLOW, { stroke: "#8a7a00", opacity: 0.85 });
      if (step >= 1) {
        v.seg(A, D, C.line, { width: 1.8 });
        v.seg(B, E, C.line, { width: 1.8 });
        v.seg(D, E, "#555", { width: 1.2, dash: "2 4" });
        for (const [p, s] of [[D, "D"], [E, "E"]]) { v.dot(p, C.line, 3); v.label(p, s, { from: [p[0], p[1], 1] }); }
      }
      if (step >= 3) {
        v.poly([A, G, D], SKY, { stroke: "#2a7ab0", opacity: 0.55, dash: "4 3" });
        v.poly([A, C_, G], SKY, { stroke: "#2a7ab0", opacity: 0.45 });
        v.right(G, sub(F, G), sub(D, G), C.red, 0.3);
        v.right(G, sub(F, G), sub(A, G), C.red, 0.3);
        v.wedge(G, A, D, C.red, 0.7);
        v.dot(G);
        v.label(G, "G", { from: [G[0], G[1] + 1, 0.6] });
      }
      for (const [p, s] of [[A, "A"], [B, "B"], [C_, "C"]]) { v.dot(p); v.label(p, s, { from: s === "C" ? [0, 1, 1] : [0.5, 1, 0] }); }
      if (step >= 2) { v.dot(F); v.label(F, "F", { from: [F[0] + 1, F[1], 0.5] }); }
    },
  });
  const r = readout();
  const st = stepper([
    "Face $ABC$ touches the plane only at $C$: there is no 相交線 yet.",
    "Project $A$ and $B$ on the plane to $D$ and $E$ respectively.",
    "Extend the face $ABC$ to $AFC$: $AB$ produced meets the plane at $F$. **$FC$ = 相交線**.",
    "Extend $FC$ to $FG$ such that $FG \\perp GA$ and $FG \\perp GD$. **Required angle is $\\angle AGD$.**",
  ], (i) => { step = i; bS.el.style.display = i >= 2 ? "" : "none"; update(); });
  function update() {
    view.redraw();
    const { D, G } = geo();
    r.set(step >= 3 ? `\\tan\\angle AGD = \\dfrac{AD}{GD} = \\dfrac{${fmt(A[2], 2)}}{${fmt(len(sub(D, G)), 2)}},\\quad \\angle AGD = ${fmt(Math.atan2(A[2], len(sub(D, G))) / DEG, 1)}^\\circ` : step >= 2 ? "FC = \\text{相交線}" : "\\text{相交線} \\to \\text{extend the plane} \\to \\text{相交線}", null,
      step >= 2 ? "Change the height of B: F moves, but the face still meets the plane along FC." : "");
  }
  bS.on(update);
  root.prepend(intro("✗ 相交線 → Extend the plane → ✓ 相交線"));
  root.append(st.el, bS.el, r.el);
  st.go(0);
}

const REGISTRY = { projection, threePerp, linePlane, heightVolume, planePlane, extendPlane };

export function hasGraphic(id) {
  return Boolean(REGISTRY[id]);
}

export function mountGraphic(id, root) {
  REGISTRY[id]?.(root);
}
