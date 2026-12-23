/* The pill + popover topic picker used by the trainers (the same one as AstroPhys): chapters open to show their subtopics. */
(function () {
  const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const pick = {
    el: null,
    close() { if (pick.el) { pick.el.remove(); pick.el = null; document.querySelectorAll(".oc-topic.is-open").forEach(b => b.classList.remove("is-open")); } },
    // o: {title, value, items: [{v, badge, label, sub, kids: [...]}]}; items with kids open to show them
    open(btn, o, onPick) {
      const was = btn.classList.contains("is-open"); pick.close(); if (was) return;
      const m = document.createElement("div"); m.className = "oc-pop"; m.setAttribute("role", "listbox");
      const row = (x, kid) => `<button type="button" class="oc-pop-i${x.v === o.value ? " is-on" : ""}${kid ? " is-kid" : ""}" data-v="${esc(x.v)}"><i>${esc(x.badge)}</i><span><b>${esc(x.label)}</b>${x.sub ? `<small>${esc(x.sub)}</small>` : ""}</span></button>`;
      const openK = new Set(o.items.filter(x => x.kids && (x.v === o.value || x.kids.some(k => k.v === o.value))).map(x => x.v));
      const paint = () => {
        m.innerHTML = `<small class="oc-pop-h">${esc(o.title)}</small>` + o.items.map(x => !x.kids ? row(x) :
          `<div class="oc-pop-g${openK.has(x.v) ? " is-open" : ""}">${row(x).replace('class="oc-pop-i', 'class="oc-pop-i has-kids').replace("</span></button>", `</span><em data-x="${esc(x.v)}">›</em></button>`)}<div class="oc-pop-kids">${x.kids.map(k => row(k, 1)).join("")}</div></div>`).join("");
        m.querySelectorAll(".oc-pop-i").forEach(b => b.onclick = e => {
          const x = b.querySelector("[data-x]");
          if (x) { e.stopPropagation(); const k = x.dataset.x; openK.has(k) ? openK.delete(k) : openK.add(k); const st0 = m.scrollTop; paint(); m.scrollTop = st0; return; }
          pick.close(); onPick(b.dataset.v);
        });
      };
      paint();
      document.body.append(m); pick.el = m; btn.classList.add("is-open");
      const r = btn.getBoundingClientRect(), w = Math.min(340, innerWidth - 16);
      m.style.width = w + "px"; m.style.left = Math.max(8, Math.min(r.left, innerWidth - w - 8)) + "px";
      const below = innerHeight - r.bottom - 12, above = r.top - 12;
      if (below >= 260 || below >= above) { m.style.top = r.bottom + 8 + "px"; m.style.maxHeight = Math.max(200, below - 8) + "px"; }
      else { m.style.bottom = innerHeight - r.top + 8 + "px"; m.style.maxHeight = above - 8 + "px"; }
      const on = m.querySelector(".oc-pop-i.is-on"); if (on) on.scrollIntoView({ block: "nearest" });
    },
  };
  document.addEventListener("click", e => { if (pick.el && !pick.el.contains(e.target) && !e.target.closest(".oc-topic")) pick.close(); });
  document.addEventListener("keydown", e => { if (e.key === "Escape") pick.close(); });
  addEventListener("hashchange", () => pick.close());
  window.OCPick = pick;
})();
