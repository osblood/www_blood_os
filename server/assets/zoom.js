// Click any screenshot to view it full-screen; click again, click the backdrop, or press Esc to return to the exact scroll position.
(() => {
  let dlg = null;
  let img = null;
  let cap = null;
  let trigger = null;
  let savedX = 0;
  let savedY = 0;

  const ensureDialog = () => {
    if (dlg) return;
    dlg = document.createElement("dialog");
    dlg.className = "lightbox";
    dlg.setAttribute("aria-label", "Zoomed image");

    const wrap = document.createElement("div");
    wrap.className = "lightbox-wrap";

    img = document.createElement("img");
    img.className = "lightbox-img";
    img.alt = "";

    cap = document.createElement("p");
    cap.className = "lightbox-cap";
    cap.hidden = true;

    const hint = document.createElement("p");
    hint.className = "lightbox-hint";
    hint.textContent = "Click anywhere or press Esc to return";

    wrap.append(img, cap, hint);
    dlg.append(wrap);
    document.body.append(dlg);

    dlg.addEventListener("click", () => {
      if (dlg.open) dlg.close();
    });
    dlg.addEventListener("close", () => {
      dlg.classList.remove("is-svg");
      img.removeAttribute("src");
      const restore = trigger;
      trigger = null;
      if (restore && restore.isConnected) {
        restore.focus({ preventScroll: true });
      }
      if (Math.abs(window.scrollY - savedY) > 1 || Math.abs(window.scrollX - savedX) > 1) {
        window.scrollTo({ top: savedY, left: savedX, behavior: "instant" });
      }
    });
  };

  document.addEventListener("click", (e) => {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const link = e.target.closest?.("figure a");
    if (!link) return;
    const href = link.getAttribute("href");
    if (!href || !/\.(webp|svg|png|jpe?g)(\?.*)?$/i.test(href)) return;

    e.preventDefault();
    ensureDialog();
    trigger = link;
    savedX = window.scrollX;
    savedY = window.scrollY;

    const thumb = link.querySelector("img");
    img.src = href;
    img.alt = thumb ? (thumb.getAttribute("alt") || "") : "";
    dlg.classList.toggle("is-svg", /\.svg(\?.*)?$/i.test(href));

    const figcap = link.closest("figure")?.querySelector("figcaption");
    const text = figcap ? figcap.textContent.trim() : "";
    cap.textContent = text;
    cap.hidden = !text;

    dlg.showModal();
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && dlg && dlg.open) {
      e.preventDefault();
      dlg.close();
    }
  });
})();
