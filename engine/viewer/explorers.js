import { BOOK } from "../book.js";

/** Half the button height: it straddles the panel's top edge. */
const HALF = 12;

const ICON = `<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2.5 17 6.3v7.4L10 17.5 3 13.7V6.3z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M3 6.3 10 10l7-3.7M10 10v7.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>`;

/**
 * Interactive explorers (book.json "explorers") for printed teaching panels:
 * a "3D" button on the panel's top edge opens widgets.js graphic `graphic`
 * in the graphics drawer. The printed panel itself stays visible.
 */
export function addExplorers(pageNo, overlay) {
  for (const item of BOOK.explorers || []) {
    if (item.page !== pageNo) continue;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "explore-btn";
    button.dataset.act = "graphic";
    button.dataset.q = item.graphic;
    button.title = item.title;
    button.setAttribute("aria-label", item.title);
    button.innerHTML = `${ICON}<span>3D</span>`;
    Object.assign(button.style, { left: `${item.at[0]}px`, top: `${item.at[1] - HALF}px` });
    overlay.append(button);
  }
}

export function explorerTitle(id) {
  return (BOOK.explorers || []).find((e) => e.graphic === id)?.title;
}
