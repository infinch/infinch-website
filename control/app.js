(() => {
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const when = iso => new Date(iso).toLocaleString("hi-IN", { day: "numeric", month: "long", year: "numeric", hour: "2-digit", minute: "2-digit", timeZone: "Asia/Kolkata" });
  let data = null, cur = localStorage.getItem("v_tab") || "infinch";

  const show = which => { ["app", "setup"].forEach(k => $(k).hidden = k !== which); };

  async function api(method, body) {
    const r = await fetch("/.netlify/functions/versions", { method, credentials: "same-origin", headers: { "content-type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
    const j = await r.json().catch(() => ({}));
    if (r.status === 503) { show("setup"); throw new Error("setup"); }
    if (!r.ok) throw new Error(j.error || "error");
    return j;
  }

  function render() {
    const s = data.sites.find(x => x.key === cur) || data.sites[0]; cur = s.key;
    $("tabs").innerHTML = data.sites.map(x => '<button type="button" role="tab" data-k="' + x.key + '" aria-selected="' + (x.key === cur) + '">' + esc(x.label) + "</button>").join("");
    const live = s.list.find(v => v.id === s.live);
    const onLatest = s.live === s.latest;
    $("status").innerHTML = "<div>" + esc(s.label) + " पर अभी <b>नंबर " + (live ? live.n : "—") + "</b> live है" + (onLatest ? " (सबसे नया)।" : "।") + ' <a class="link" style="color:var(--sky)" href="' + esc(s.url) + '" target="_blank" rel="noopener">वेबसाइट खोलें</a></div>'
      + (!onLatest ? '<div class="lock">पुराना version चल रहा है, इसलिए नए बदलाव अपने-आप live नहीं होंगे। सबसे नए पर लौटने के लिए "सबसे नया" लिखे version को खोल कर बटन दबाएँ।</div>' : "");
    $("list").innerHTML = s.list.map(v => {
      const isLive = v.id === s.live, isLatest = v.id === s.latest;
      return '<li><button type="button" class="tile' + (isLive ? " live" : "") + '" data-open="' + v.id + '">'
        + (v.shot ? '<img class="shot" loading="lazy" alt="" src="' + esc(v.shot) + '">' : '<span class="shot noshot">फ़ोटो नहीं है</span>')
        + '<span class="meta"><span class="row1"><span class="num">' + v.n + "</span>" + (isLive ? '<span class="badge">अभी live</span>' : "") + (isLatest && !isLive ? '<span class="badge new">सबसे नया</span>' : "") + "</span>"
        + '<span class="when">' + esc(when(v.at)) + "</span>"
        + '<span class="note">' + esc(v.note || v.title || "बिना description का बदलाव") + "</span></span></button></li>";
    }).join("");
  }

  function openDetail(id) {
    const s = data.sites.find(x => x.key === cur), v = s.list.find(x => x.id === id); if (!v) return;
    const isLive = v.id === s.live, isLatest = v.id === s.latest;
    const text = v.note || v.title || "बिना description का बदलाव";
    const parts = text.split(/;|(?<=[^\d]): /).map(x => x.trim()).filter(Boolean);
    $("dBody").innerHTML = '<h2 id="dTitle">' + esc(s.label) + " · नंबर " + v.n + (isLive ? ' <span class="badge">अभी live</span>' : "") + "</h2>"
      + '<div class="when">' + esc(when(v.at)) + "</div>"
      + (v.shot ? '<img alt="इस version की फ़ोटो" src="' + esc(v.shot) + '">' : "")
      + "<b>इस version में क्या बदला</b><ul>" + parts.map(x => "<li>" + esc(x) + "</li>").join("") + "</ul>"
      + (v.note && v.title ? '<div class="tech">' + esc(v.title) + "</div>" : "")
      + '<div class="acts"><a href="' + esc(v.preview) + '" target="_blank" rel="noopener">बिना live किए पूरा देखें</a>'
      + (isLive ? "" : '<button type="button" class="go" data-go="' + v.id + '" data-n="' + v.n + '" data-label="' + (isLatest ? "सबसे नए पर लौटें" : "इस version को live करें") + '">' + (isLatest ? "सबसे नए पर लौटें" : "इस version को live करें") + "</button>") + "</div>";
    $("dlg").showModal();
  }

  async function load() {
    $("status").textContent = "लोड हो रहा है…"; $("list").innerHTML = "";
    try { data = await api("GET"); show("app"); render(); }
    catch (e) { if (e.message !== "setup") $("status").textContent = "Versions नहीं आ पाए, थोड़ी देर में फिर से खोलें।"; }
  }

  $("tabs").addEventListener("click", e => { const b = e.target.closest("button[data-k]"); if (!b) return; cur = b.dataset.k; try { localStorage.setItem("v_tab", cur); } catch (_) {} render(); });
  $("list").addEventListener("click", e => { const b = e.target.closest("button[data-open]"); if (b) openDetail(b.dataset.open); });
  $("dClose").addEventListener("click", () => $("dlg").close());
  $("dlg").addEventListener("click", e => { if (e.target === $("dlg")) $("dlg").close(); });
  $("dBody").addEventListener("click", async e => {
    const b = e.target.closest("button[data-go]"); if (!b) return;
    if (!b.classList.contains("sure")) { b.classList.replace("go", "sure"); b.textContent = "पक्का? नंबर " + b.dataset.n + " live करें"; setTimeout(() => { if (b.isConnected && b.classList.contains("sure")) { b.classList.replace("sure", "go"); b.textContent = b.dataset.label; } }, 6000); return; }
    b.disabled = true; b.textContent = "Live हो रहा है…";
    try { await api("POST", { site: cur, deploy: b.dataset.go }); $("dlg").close(); await load(); }
    catch (err) { b.disabled = false; b.textContent = "नहीं हो पाया, फिर दबाएँ"; }
  });
  load();
})();
