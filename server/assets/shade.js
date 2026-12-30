// Light or dark: what was chosen before, and the button that changes it. Without a choice the style follows the computer.
(() => {
  const root = document.documentElement;
  const put = (s) => { if (s === "light" || s === "dark") root.setAttribute("data-shade", s); };
  try { put(localStorage.getItem("shade")); } catch {}
  document.addEventListener("click", (e) => {
    const b = e.target.closest?.("[data-shade-to]");
    if (!b) return;
    const s = b.getAttribute("data-shade-to");
    put(s);
    document.querySelector(`[data-shade-to="${s === "dark" ? "light" : "dark"}"]`)?.focus();
    try { localStorage.setItem("shade", s); } catch {}
  });
  addEventListener("storage", (e) => { if (e.key === "shade") put(e.newValue); });
})();
