(() => {
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const when = iso => new Date(iso).toLocaleString(lang === "en" ? "en-IN" : "hi-IN", { day: "numeric", month: "long", year: "numeric", hour: "2-digit", minute: "2-digit", timeZone: "Asia/Kolkata" });
  let lang = "hi"; try { lang = localStorage.getItem("v_lang") || "hi"; } catch (_) {}
  const L = (hi, en) => lang === "en" ? en : hi;
  const desc = v => (lang === "en" ? (v.title || v.note) : (v.note || v.title)) || L("बिना description का बदलाव", "Change without a description");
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
    $("status").innerHTML = "<div>" + L(esc(s.label) + " पर अभी <b>नंबर " + (live ? live.n : "—") + "</b> live है" + (onLatest ? " (सबसे नया)।" : "।"), esc(s.label) + ": <b>number " + (live ? live.n : "—") + "</b> is live now" + (onLatest ? " (the newest)." : ".")) + ' <a class="link" style="color:var(--sky)" href="' + esc(s.url) + '" target="_blank" rel="noopener">' + L("वेबसाइट खोलें", "Open website") + "</a></div>"
      + (!onLatest ? '<div class="lock">' + L('पुराना version चल रहा है, इसलिए नए बदलाव अपने-आप live नहीं होंगे। सबसे नए पर लौटने के लिए "सबसे नया" लिखे version को खोल कर बटन दबाएँ।', 'An older version is live, so new changes will not go live on their own. To return, open the version marked "Newest" and press the button.') + "</div>" : "");
    $("list").innerHTML = s.list.map(v => {
      const isLive = v.id === s.live, isLatest = v.id === s.latest;
      return '<li><button type="button" class="tile' + (isLive ? " live" : "") + '" data-open="' + v.id + '">'
        + (v.shot ? '<img class="shot" loading="lazy" alt="" src="' + esc(v.shot) + '">' : '<span class="shot noshot">' + L("फ़ोटो नहीं है", "No photo") + "</span>")
        + '<span class="meta"><span class="row1"><span class="num">' + v.n + "</span>" + (isLive ? '<span class="badge">' + L("अभी live", "Live now") + "</span>" : "") + (isLatest && !isLive ? '<span class="badge new">' + L("सबसे नया", "Newest") + "</span>" : "") + "</span>"
        + '<span class="when">' + esc(when(v.at)) + "</span>"
        + '<span class="note">' + esc(desc(v)) + "</span></span></button></li>";
    }).join("");
  }

  function openDetail(id) {
    const s = data.sites.find(x => x.key === cur), v = s.list.find(x => x.id === id); if (!v) return;
    const isLive = v.id === s.live, isLatest = v.id === s.latest;
    const text = desc(v);
    const parts = text.split(/;|(?<=[^\d]): /).map(x => x.trim()).filter(Boolean);
    $("dBody").innerHTML = '<h2 id="dTitle">' + esc(s.label) + L(" · नंबर ", " · number ") + v.n + (isLive ? ' <span class="badge">' + L("अभी live", "Live now") + "</span>" : "") + "</h2>"
      + '<div class="when">' + esc(when(v.at)) + "</div>"
      + (v.shot ? '<img alt="" src="' + esc(v.shot) + '">' : "")
      + "<b>" + L("इस version में क्या बदला", "What changed in this version") + "</b><ul>" + parts.map(x => "<li>" + esc(x) + "</li>").join("") + "</ul>"
      + (lang !== "en" && v.note && v.title ? '<div class="tech">' + esc(v.title) + "</div>" : "")
      + '<div class="acts"><a href="' + esc(v.preview) + '" target="_blank" rel="noopener">' + L("बिना live किए पूरा देखें", "View without making it live") + "</a>"
      + (isLive ? "" : '<button type="button" class="go" data-go="' + v.id + '" data-n="' + v.n + '" data-label="' + (isLatest ? L("सबसे नए पर लौटें", "Return to the newest") : L("इस version को live करें", "Make this version live")) + '">' + (isLatest ? L("सबसे नए पर लौटें", "Return to the newest") : L("इस version को live करें", "Make this version live")) + "</button>") + "</div>";
    $("dlg").showModal();
  }

  async function load() {
    $("status").textContent = L("लोड हो रहा है…", "Loading…"); $("list").innerHTML = "";
    try { data = await api("GET"); show("app"); render(); }
    catch (e) { if (e.message !== "setup") $("status").textContent = L("Versions नहीं आ पाए, थोड़ी देर में फिर से खोलें।", "Could not load versions. Open again in a little while."); }
  }

  $("tabs").addEventListener("click", e => { const b = e.target.closest("button[data-k]"); if (!b) return; cur = b.dataset.k; try { localStorage.setItem("v_tab", cur); } catch (_) {} render(); });
  $("list").addEventListener("click", e => { const b = e.target.closest("button[data-open]"); if (b) openDetail(b.dataset.open); });
  $("dClose").addEventListener("click", () => $("dlg").close());
  $("dlg").addEventListener("click", e => { if (e.target === $("dlg")) $("dlg").close(); });
  $("dBody").addEventListener("click", async e => {
    const b = e.target.closest("button[data-go]"); if (!b) return;
    if (!b.classList.contains("sure")) { b.classList.replace("go", "sure"); b.textContent = L("पक्का? नंबर " + b.dataset.n + " live करें", "Sure? Make number " + b.dataset.n + " live"); setTimeout(() => { if (b.isConnected && b.classList.contains("sure")) { b.classList.replace("sure", "go"); b.textContent = b.dataset.label; } }, 6000); return; }
    b.disabled = true; b.textContent = L("Live हो रहा है…", "Going live…");
    try { await api("POST", { site: cur, deploy: b.dataset.go }); $("dlg").close(); await load(); }
    catch (err) { b.disabled = false; b.textContent = L("नहीं हो पाया, फिर दबाएँ", "Did not work, press again"); }
  });
  function chrome() {
    document.documentElement.lang = lang;
    $("langBtn").textContent = lang === "en" ? "हिंदी" : "English";
    $("navVersions").textContent = L("Versions (आगे-पीछे)", "Versions");
    $("navSettings").textContent = L("Settings (जल्द)", "Settings (soon)");
    $("acct").textContent = L("Netlify account / Logout", "Netlify account / Log out");
    $("lockNote").textContent = L("यह पेज आपके Netlify login से बंद है", "This page is locked by your Netlify login");
  }
  $("langBtn").addEventListener("click", () => { lang = lang === "en" ? "hi" : "en"; try { localStorage.setItem("v_lang", lang); } catch (_) {} chrome(); if (data) render(); });
  chrome();
  load();
})();
