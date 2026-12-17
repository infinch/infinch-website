(() => {
  const sb = window.supabase.createClient("https://ylmfvqajtfhuxfchcsio.supabase.co", "sb_publishable_Owby6_ooMPpiWgjec2dIGg_Nx5Srsrt");
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const when = iso => new Date(iso).toLocaleString("hi-IN", { day: "numeric", month: "long", year: "numeric", hour: "2-digit", minute: "2-digit", timeZone: "Asia/Kolkata" });
  let data = null, cur = localStorage.getItem("v_tab") || "infinch";

  const show = which => { ["login", "app", "setup"].forEach(k => $(k).hidden = k !== which); $("logout").hidden = which === "login"; };

  async function token() { const { data: { session } } = await sb.auth.getSession(); return session && session.access_token; }
  async function api(method, body) {
    const t = await token(); if (!t) { show("login"); throw new Error("login"); }
    const r = await fetch("/.netlify/functions/versions", { method, headers: { authorization: "Bearer " + t, "content-type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
    const j = await r.json().catch(() => ({}));
    if (r.status === 401) { await sb.auth.signOut(); show("login"); $("loginMsg").textContent = "यह खाता admin नहीं है, या लॉगिन का समय खत्म हो गया।"; throw new Error("login"); }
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
      + (!onLatest ? '<div class="lock">पुराना version चल रहा है, इसलिए नए बदलाव अपने-आप live नहीं होंगे। सबसे नए पर लौटने के लिए सबसे ऊपर वाले version का बटन दबाएँ।</div>' : "");
    $("list").innerHTML = s.list.map(v => {
      const isLive = v.id === s.live, isLatest = v.id === s.latest;
      return '<li class="item' + (isLive ? " live" : "") + '"><div class="num">' + v.n + "</div>"
        + '<div class="when">' + esc(when(v.at)) + (isLive ? '<span class="badge">अभी live</span>' : "") + (isLatest && !isLive ? '<span class="badge" style="background:var(--sky)">सबसे नया</span>' : "") + "</div>"
        + '<div class="note">' + esc(v.note || v.title || "बिना description का बदलाव") + "</div>"
        + (v.note && v.title ? '<div class="tech">' + esc(v.title) + "</div>" : "")
        + '<div class="acts">' + (isLive ? "" : '<button type="button" class="go" data-go="' + v.id + '" data-n="' + v.n + '">' + (isLatest ? "सबसे नए पर लौटें" : "इस version पर ले जाएँ") + "</button>")
        + '<a href="' + esc(v.preview) + '" target="_blank" rel="noopener">पहले देखें</a></div></li>';
    }).join("");
  }

  async function load() {
    $("status").textContent = "लोड हो रहा है…"; $("list").innerHTML = "";
    try { data = await api("GET"); show("app"); render(); }
    catch (e) { if (e.message !== "login" && e.message !== "setup") $("status").textContent = "Versions नहीं आ पाए, थोड़ी देर में फिर से खोलें।"; }
  }

  $("tabs").addEventListener("click", e => { const b = e.target.closest("button[data-k]"); if (!b) return; cur = b.dataset.k; try { localStorage.setItem("v_tab", cur); } catch (_) {} render(); });
  $("list").addEventListener("click", async e => {
    const b = e.target.closest("button[data-go]"); if (!b) return;
    if (!b.classList.contains("sure")) { b.classList.replace("go", "sure"); b.textContent = "पक्का? नंबर " + b.dataset.n + " live करें"; setTimeout(() => { if (b.isConnected && b.classList.contains("sure")) { b.classList.replace("sure", "go"); b.textContent = "इस version पर ले जाएँ"; } }, 6000); return; }
    b.disabled = true; b.textContent = "Live हो रहा है…";
    try { await api("POST", { site: cur, deploy: b.dataset.go }); await load(); }
    catch (err) { if (err.message !== "login") { b.disabled = false; b.textContent = "नहीं हो पाया, फिर दबाएँ"; } }
  });
  $("loginForm").addEventListener("submit", async e => {
    e.preventDefault(); $("loginMsg").textContent = "";
    const btn = e.target.querySelector("button"); btn.disabled = true;
    const { error } = await sb.auth.signInWithOtp({ email: $("email").value.trim(), options: { emailRedirectTo: location.origin + "/" } });
    btn.disabled = false;
    $("loginMsg").textContent = error ? "लिंक नहीं भेज पाए, थोड़ी देर बाद फिर कोशिश करें।" : "ईमेल देखें: लॉगिन लिंक भेज दिया है। उसे इसी Chrome में खोलें।";
  });
  sb.auth.onAuthStateChange((ev, session) => { if (ev === "SIGNED_IN" && session) load(); });
  $("logout").addEventListener("click", async () => { await sb.auth.signOut(); show("login"); });
  token().then(t => t ? load() : show("login"));
})();
