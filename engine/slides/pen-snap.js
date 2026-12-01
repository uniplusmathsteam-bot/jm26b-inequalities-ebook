/**
 * Hold-to-snap for the class-slide pen, using the ebook's shape recogniser: draw, then hold still and the
 * stroke becomes a straight line, triangle, circle, ellipse or box; keep holding after a line snaps and its
 * free end follows the pen (snapped to horizontal, vertical or 45°).
 *
 * Slide strokes are { color, pts: [[x, y, p], ...] } in the slide's 0..1 coordinates. The recogniser's
 * thresholds are in points, so strokes are measured on a 960 × 540 slide.
 */
import { linePoints, recognise, snapAngle } from "../ink/shapes.js";

const HOLD_MS = 520;
const HOLD_SLOP = 5;
const W = 960;
const H = 540;
const NAMES = { line: "Straight line", triangle: "Triangle", ellipse: "Circle", rect: "Box" };

const toSheet = (pts) => pts.map(([x, y, p]) => ({ x: x * W, y: y * H, p }));
const fromSheet = (pts) => pts.map((q) => [q.x / W, q.y / H, 0.5]);

function setup({ stage, redraw }) {
  let on = localStorage.getItem("slides-pen-snap") !== "off";
  let hold = null;
  let toastTimer = 0;
  const toast = document.createElement("div");
  toast.style.cssText = "position:absolute;left:50%;top:14px;transform:translateX(-50%);padding:5px 12px;"
    + "border-radius:8px;background:rgba(20,20,20,.85);color:#fff;font:13px 'Segoe UI',sans-serif;"
    + "pointer-events:none;opacity:0;transition:opacity .2s";
  stage.append(toast);

  function say(text) {
    toast.textContent = text;
    toast.style.opacity = "1";
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { toast.style.opacity = "0"; }, 1100);
  }

  function disarm() {
    clearTimeout(hold?.timer);
    hold = null;
  }

  function arm(stroke, e) {
    clearTimeout(hold?.timer);
    hold = { x: e.clientX, y: e.clientY, timer: setTimeout(() => snap(stroke), HOLD_MS) };
  }

  function snap(stroke) {
    hold = null;
    if (!on || stroke.shape) return;
    const found = recognise(toSheet(stroke.pts));
    if (!found) return;
    stroke.shape = found.shape;
    stroke.anchor = found.a ? { x: found.a.x, y: found.a.y } : null;
    stroke.pts = fromSheet(found.points);
    if (found.shape !== "line") stroke.pts.push(stroke.pts[0]);
    redraw();
    say(found.shape === "line" ? "Straight line: keep holding and move to adjust" : NAMES[found.shape]);
  }

  return {
    get on() { return on; },
    toggle() {
      on = !on;
      localStorage.setItem("slides-pen-snap", on ? "on" : "off");
      say(`Hold to snap: ${on ? "on" : "off"}`);
      return on;
    },
    /** Pen went down on a new stroke. */
    start(stroke, e) {
      if (on) arm(stroke, e);
    },
    /**
     * Pen moved to `point` ([x, y, p]). Returns true when the stroke is a snapped shape (the caller then
     * must not append the point): a snapped line's free end follows the pen, other shapes stay put.
     */
    move(stroke, e, point) {
      if (stroke.shape) {
        if (stroke.shape === "line" && stroke.anchor) {
          const tip = snapAngle(stroke.anchor, { x: point[0] * W, y: point[1] * H });
          stroke.pts = fromSheet(linePoints(stroke.anchor, tip));
        }
        return true;
      }
      if (on && (!hold || Math.hypot(e.clientX - hold.x, e.clientY - hold.y) > HOLD_SLOP)) arm(stroke, e);
      return false;
    },
    end: disarm,
  };
}

window.PenSnap = { setup };
