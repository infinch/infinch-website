/* INFINCH shared script: data, cards, menu, motion, forms. */
(function () {
  const C = window.INFINCH;
  const sb = window.sb;
  const WA = C.WHATSAPP_NUMBER;

  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const inr = n => (n == null || n === "") ? "—" : "₹" + Number(n).toLocaleString("en-IN", { maximumFractionDigits: 0 });
  const fmtNum = n => Number(n).toLocaleString("en-IN", { maximumFractionDigits: 0 });
  const title = s => String(s || "").toLowerCase().replace(/(^|[\s.(\/-])([a-z])/g, (m, a, b) => a + b.toUpperCase()).replace(/\bKsk\b/g, "KSK").replace(/\bF\/s(tn)?\b/gi, "Filling Station").replace(/\bStn\b/g, "Station").replace(/\bCo-?\s?Op\b/gi, "Co-op").replace(/\bLtd\b/g, "Ltd").replace(/\bCh\.?\s/g, "Ch. ").replace(/\bDr\.\s/g, "Dr. ").replace(/\bP\.s\./g, "P.S.").replace(/\bRs\b/g, "RS");
  const cleanAddr = s => title(String(s || "").replace(/"/g, "").replace(/,+/g, ", ").replace(/\s+/g, " ").replace(/\s,/g, ","));
  const photoUrl = p => !p ? null : p.startsWith("/") || p.startsWith("http") ? p : sb.storage.from(C.PHOTO_BUCKET).getPublicUrl(p).data.publicUrl;
  const smallUrl = p => { const u = photoUrl(p); return u && u.startsWith("/photos/") ? u.replace(/\.jpg$/, "-sm.jpg") : u; };
  const waLink = text => "https://wa.me/" + WA + "?text=" + encodeURIComponent(text);
  const roadType = a => a >= 1000 ? "Highway" : a >= 750 ? "Village" : "Town";

  const ICON = {
    pin: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    arrow: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    left: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg>',
    right: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg>',
    close: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    power: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>',
    water: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.5 6-11 6-11z"/></svg>',
    wc: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="7" cy="4.5" r="1.8"/><circle cx="17" cy="4.5" r="1.8"/><path d="M7 8v13M4.5 9h5v6h-5zM17 8l-3 8h6l-3-8zM17 16v5"/></svg>',
    park: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M9 17V7h4a3 3 0 010 6H9"/></svg>',
    ev: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21V5a2 2 0 012-2h6a2 2 0 012 2v16M3 21h14M15 9h2a2 2 0 012 2v5a1 1 0 002 0V8l-3-3"/><path d="M10.5 7l-2 4h3l-2 4"/></svg>',
    swap: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="4" width="12" height="17" rx="2"/><path d="M10 2h4M12.5 8l-2 4h3l-2 4"/></svg>',
    clock: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    box: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8M7.5 5.5l9 5"/></svg>',
    bolt: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="4" width="12" height="17" rx="2"/><path d="M10 2h4M12.5 8l-2.5 4.5h4L11.5 17"/></svg>',
    cup: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9h13v5a6 6 0 01-6 6h-1a6 6 0 01-6-6z"/><path d="M17 11h1.5a2.5 2.5 0 010 5H17M8 2.5c-1 1.2 1 2.3 0 3.5M12 2.5c-1 1.2 1 2.3 0 3.5"/></svg>',
    bag: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 016 0v2"/></svg>',
    brief: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2M3 13h18"/></svg>',
    sprout: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21v-9"/><path d="M12 12c0-4-3-6-7-6 0 4 3 6 7 6Z"/><path d="M12 15c0-3 2.5-5 7-5 0 3.5-2.5 5-7 5Z"/></svg>',
    scissors: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="7" r="3"/><circle cx="6" cy="17" r="3"/><path d="M8.5 8.5L20 19M8.5 15.5L20 5"/></svg>',
    car: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 17H3v-5l2-5h14l2 5v5h-2"/><circle cx="7.5" cy="17" r="2"/><circle cx="16.5" cy="17" r="2"/><path d="M9.5 17h5M3 12h18"/></svg>',
    plus: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 8v8M8 12h8"/></svg>',
    screen: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg>',
    cctv: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7l13 5-2 4L3 11zM16 12l3 1M19 9v8M14 16l-1 4H5"/></svg>'
  };

  // Generic night forecourt drawing for outlets whose photos are not in yet.
  const placeholder = (name, n) => {
    const hue = [24, 205, 190, 32][n % 4];
    return `<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Photos coming soon">
      <defs><linearGradient id="g${n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1A33"/><stop offset="1" stop-color="#060B16"/></linearGradient>
      <radialGradient id="l${n}" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="hsl(${hue},90%,60%)" stop-opacity=".28"/><stop offset="1" stop-color="hsl(${hue},90%,60%)" stop-opacity="0"/></radialGradient></defs>
      <rect width="400" height="250" fill="url(#g${n})"/><rect width="400" height="250" fill="url(#l${n})"/>
      <path d="M0 205h400v45H0z" fill="#0A1222"/><path d="M0 214h400" stroke="#24324F" stroke-dasharray="18 14" stroke-width="3"/>
      <path d="M90 92h220l14 12H76z" fill="#F07A24"/><rect x="80" y="104" width="240" height="7" fill="#EEF2F8" opacity=".9"/>
      <rect x="120" y="111" width="9" height="86" fill="#C9D2E3"/><rect x="271" y="111" width="9" height="86" fill="#C9D2E3"/>
      <rect x="160" y="160" width="22" height="37" rx="3" fill="#EEF2F8" opacity=".85"/><rect x="218" y="160" width="22" height="37" rx="3" fill="#EEF2F8" opacity=".85"/>
      <rect x="40" y="70" width="26" height="128" rx="3" fill="#F07A24"/><rect x="44" y="78" width="18" height="18" rx="9" fill="#fff"/>
      <text x="200" y="240" text-anchor="middle" fill="#6F7C95" font-family="Archivo,sans-serif" font-size="12" font-weight="600">Photos coming soon</text></svg>`;
  };

  /* ---------- data ---------- */
  let listingsP = null;
  function listings() {
    if (!listingsP) {
      listingsP = sb.from("public_listings").select("*").order("ro_name").then(({ data, error }) => {
        if (error) throw error;
        return (data || []).map(r => ({ ...r, area_sqft: Number(r.area_sqft), monthly_fee: Number(r.monthly_fee), rate_per_sqft: Number(r.rate_per_sqft) }));
      });
    }
    return listingsP;
  }
  async function photos(ro) {
    const { data, error } = await sb.from("public_photos").select("*").eq("ro_code", ro).order("is_cover", { ascending: false }).order("category").order("slot_no");
    if (error) throw error;
    const rank = { FRONT: 0, OFFER: 1, ROAD: 2, EXTRA: 3, PARKING: 4, EV: 5, DRONE: 6, WATER: 7, TOILET: 8 };
    return (data || []).sort((a, b) => (b.is_cover - a.is_cover) || ((rank[a.category] ?? 9) - (rank[b.category] ?? 9)) || (a.slot_no - b.slot_no));
  }

  /* ---------- cards ---------- */
  function card(r, i) {
    const img = r.cover_photo ? `<img src="${esc(smallUrl(r.cover_photo))}" alt="${esc(title(r.ro_name))}" loading="lazy">` : placeholder(r.ro_name, i || 0);
    const b = [];
    if (r.cover_photo) b.push('<span class="badge ph">Photos</span>');
    if (r.area_sqft >= 1000) b.push('<span class="badge hw">Highway</span>');
    if (r.ev_charger_existing) b.push('<span class="badge ev">EV charger</span>');
    if (r.battery_swap_feasible) b.push('<span class="badge ev">Battery swap</span>');
    return `<a class="card" href="/outlet.html?ro=${r.ro_code}">
      <div class="ph">${img}<div class="badges">${b.join("")}</div></div>
      <div class="body"><h3>${esc(title(r.ro_name))}</h3>
        <div class="addr">${esc(cleanAddr(r.address))}</div>
        <div class="row"><div class="rent"><span>Space rent</span><b class="num">${inr(r.monthly_fee)}<small style="font-size:.6em;color:var(--fog)">/mo</small></b></div>
        <div class="area"><span>${esc(r.district)}</span><b class="num">${fmtNum(r.area_sqft)} sq ft</b></div></div>
      </div></a>`;
  }

  /* ---------- header / menu ---------- */
  function initHeader() {
    const head = document.querySelector(".site-head");
    const nav = document.querySelector(".nav");
    const btn = document.querySelector(".menu-btn");
    const scrim = document.querySelector(".scrim");
    const toTop = document.querySelector(".to-top");
    const toggle = open => { nav.classList.toggle("open", open); scrim && scrim.classList.toggle("on", open); btn.setAttribute("aria-expanded", open); document.body.style.overflow = open ? "hidden" : ""; };
    btn && btn.addEventListener("click", () => toggle(!nav.classList.contains("open")));
    scrim && scrim.addEventListener("click", () => toggle(false));
    document.querySelectorAll(".dd>button").forEach(b => b.addEventListener("click", e => { e.stopPropagation(); b.parentElement.classList.toggle("open"); }));
    document.addEventListener("click", e => { if (!e.target.closest(".dd")) document.querySelectorAll(".dd.open").forEach(d => d.classList.remove("open")); });
    const onScroll = () => {
      const y = window.scrollY;
      if (head && head.classList.contains("over")) head.classList.toggle("stuck", y > 40);
      toTop && toTop.classList.toggle("on", y > 800);
    };
    window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
    toTop && toTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
    const yr = document.getElementById("yr"); if (yr) yr.textContent = new Date().getFullYear();
  }

  /* ---------- motion ---------- */
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  function reveal(root) {
    const els = (root || document).querySelectorAll(".reveal:not(.in)");
    if (!("IntersectionObserver" in window) || reduce) { els.forEach(e => e.classList.add("in")); return; }
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: .12, rootMargin: "0px 0px -40px 0px" });
    els.forEach(e => io.observe(e));
  }
  function countUp(el, to, suffix) {
    const fmt = v => fmtNum(v) + (suffix || "");
    if (reduce || !("IntersectionObserver" in window)) { el.textContent = fmt(to); return; }
    const io = new IntersectionObserver(es => {
      if (!es[0].isIntersecting) return; io.disconnect();
      const t0 = performance.now(), d = 1600;
      const tick = t => { const p = Math.min(1, (t - t0) / d), e = 1 - Math.pow(1 - p, 3); el.textContent = fmt(Math.round(to * e)); if (p < 1) requestAnimationFrame(tick); };
      requestAnimationFrame(tick);
    });
    io.observe(el);
  }

  /* ---------- slider (hero) ---------- */
  function slider(root, ms) {
    const slides = [...root.querySelectorAll(".slide")], caps = [...root.querySelectorAll(".caption")], bars = [...root.querySelectorAll(".bars i")];
    const cur = root.querySelector(".count b");
    let i = 0, t;
    root.style.setProperty("--dur", ms + "ms");
    const load = k => { const im = slides[(k + slides.length) % slides.length].querySelector("img[data-src]"); if (im) { im.src = im.dataset.src; im.removeAttribute("data-src"); } };
    const go = n => {
      const pc = caps[i % caps.length];
      slides[i].classList.remove("on");
      i = (n + slides.length) % slides.length;
      load(i); load(i + 1);
      const nc = caps[i % caps.length];
      if (nc !== pc) { pc && pc.classList.remove("on"); nc && nc.classList.add("on"); }
      slides[i].classList.add("on"); word(i);
      bars.forEach((b, k) => { b.classList.remove("on"); b.classList.toggle("done", k < i); void b.offsetWidth; });
      bars[i] && bars[i].classList.add("on");
      if (cur) cur.textContent = String(i + 1).padStart(2, "0");
      clearTimeout(t); if (!reduce) t = setTimeout(() => go(i + 1), ms);
    };
    // the coloured word in the headline names what the photo on screen shows
    const word = k => { const r = root.querySelector(".rot"); if (!r) return; const ws = [...r.querySelectorAll("b")]; if (!ws.length) return;
      const on = ws[k % ws.length]; ws.forEach(w => { if (w !== on && w.classList.contains("on")) { w.classList.remove("on"); w.classList.add("out"); setTimeout(() => w.classList.remove("out"), 700); } });
      on.classList.add("on"); r.style.width = on.offsetWidth + "px"; };
    requestAnimationFrame(() => word(0)); addEventListener("resize", () => word(i));
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => word(i));
    // the photo and a soft glow follow the pointer a little (mouse only, never when motion is reduced)
    if (!reduce && matchMedia("(hover:hover) and (pointer:fine)").matches) { let raf = 0;
      root.addEventListener("pointermove", e => { if (raf) return; raf = requestAnimationFrame(() => { raf = 0; const b = root.getBoundingClientRect();
        const x = (e.clientX - b.left) / b.width, y = (e.clientY - b.top) / b.height;
        root.style.setProperty("--mx", (x * 2 - 1).toFixed(3)); root.style.setProperty("--my", (y * 2 - 1).toFixed(3));
        root.style.setProperty("--px", (x * 100).toFixed(1) + "%"); root.style.setProperty("--py", (y * 100).toFixed(1) + "%"); }); });
      root.addEventListener("pointerleave", () => { root.style.setProperty("--mx", 0); root.style.setProperty("--my", 0); }); }
    load(1);
    root.querySelector("[data-next]")?.addEventListener("click", () => go(i + 1));
    root.querySelector("[data-prev]")?.addEventListener("click", () => go(i - 1));
    bars.forEach((b, k) => b.addEventListener("click", () => go(k)));
    go(0);
  }

  /* ---------- rail (horizontal carousel) ---------- */
  function rail(root) {
    const track = root.querySelector(".track");
    const step = () => (track.firstElementChild?.getBoundingClientRect().width || 300) + 20;
    root.querySelector("[data-rail-prev]")?.addEventListener("click", () => track.scrollBy({ left: -step(), behavior: "smooth" }));
    root.querySelector("[data-rail-next]")?.addEventListener("click", () => track.scrollBy({ left: step(), behavior: "smooth" }));
    if (reduce) return;
    let paused = false;
    root.addEventListener("mouseenter", () => paused = true); root.addEventListener("mouseleave", () => paused = false);
    track.addEventListener("touchstart", () => paused = true, { passive: true });
    setInterval(() => {
      if (paused || document.hidden) return;
      const end = track.scrollLeft + track.clientWidth >= track.scrollWidth - 8;
      track.scrollTo({ left: end ? 0 : track.scrollLeft + step(), behavior: "smooth" });
    }, 3800);
  }

  /* ---------- map ---------- */
  function map(el, rows, opts) {
    if (!window.L) return null;
    const m = L.map(el, { scrollWheelZoom: false, zoomControl: true, attributionControl: true });
    const street = L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", { maxZoom: 19, className: "tiles-dark", attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' });
    const sat = L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}", { maxZoom: 19, attribution: "Imagery &copy; Esri" });
    (opts && opts.satellite ? sat : street).addTo(m);
    L.control.layers({ "Map": street, "Satellite": sat }, null, { position: "topright" }).addTo(m);
    const pts = [], markers = {};
    rows.forEach(r => {
      if (r.latitude == null) return;
      const cls = r.cover_photo ? "ph" : (r.ev_charger_existing || r.battery_swap_feasible) ? "ev" : "";
      const s = cls === "ph" ? 20 : 16;
      const mk = L.marker([+r.latitude, +r.longitude], { icon: L.divIcon({ className: "", html: `<div class="pin ${cls}"></div>`, iconSize: [s, s], iconAnchor: [s / 2, s / 2] }) }).addTo(m);
      mk.bindPopup(`<b>${esc(title(r.ro_name))}</b>${esc(r.district)} · ${fmtNum(r.area_sqft)} sq ft<br><span class="g">${inr(r.monthly_fee)}/month space rent</span><br><a class="go" href="/outlet.html?ro=${r.ro_code}">View outlet →</a>`);
      pts.push([+r.latitude, +r.longitude]); markers[r.ro_code] = mk;
    });
    if (opts && opts.center) m.setView(opts.center, opts.zoom || 13);
    else if (pts.length) m.fitBounds(pts, { padding: [40, 40] });
    el.addEventListener("click", () => m.scrollWheelZoom.enable(), { once: true });
    return { m, markers };
  }

  /* ---------- forms ---------- */
  function form(f) {
    const msg = f.querySelector(".form-msg");
    const show = (cls, text) => { msg.className = "form-msg " + cls; msg.textContent = text; };
    f.addEventListener("submit", async e => {
      e.preventDefault();
      if (f.querySelector('[name="website"]')?.value) return; // bot trap
      const fd = new FormData(f), val = k => (fd.get(k) || "").toString().trim() || null;
      const phone = (val("phone") || "").replace(/[^\d+]/g, "");
      if (phone.replace(/\D/g, "").length < 10) { show("err", "Enter a 10-digit mobile number."); return; }
      const details = {};
      ["omc", "area_sqft", "space_type", "outlet_name"].forEach(k => { if (val(k)) details[k] = val(k); });
      const fac = fd.getAll("facilities"); if (fac.length) details.facilities = fac;
      const row = {
        kind: f.dataset.kind || "business", name: val("name"), phone, email: val("email"), company: val("company"),
        space_format: val("format"), ro_code: val("ro_code") ? +val("ro_code") : null, city: val("city"),
        size_needed: val("size"), locations: val("locations"), timeline: val("timeline"),
        details: Object.keys(details).length ? details : null, message: val("message"), page: location.pathname + location.search
      };
      const btn = f.querySelector('button[type="submit"]'); btn.disabled = true; btn.dataset.t = btn.textContent; btn.textContent = "Sending…";
      const { error } = await sb.from("enquiries").insert(row);
      btn.disabled = false; btn.textContent = btn.dataset.t;
      if (error) { show("err", "Could not send right now. Use the WhatsApp button instead, or call +91 99103 25203."); return; }
      notify(row);
      f.reset();
      show("ok", f.dataset.kind === "dealer" ? "Received. The Infinch team will call you within one working day to fix the site visit." : "Received. The Infinch team will call you within one working day with matching outlets.");
    });
  }

  /* ---------- lightbox ---------- */
  function lightbox(items) {
    let lb = document.querySelector(".lb");
    if (!lb) {
      lb = document.createElement("div"); lb.className = "lb"; lb.setAttribute("role", "dialog"); lb.setAttribute("aria-modal", "true");
      lb.innerHTML = `<button class="x" aria-label="Close">${ICON.close}</button><button class="p" aria-label="Previous">${ICON.left}</button><img alt=""><button class="n" aria-label="Next">${ICON.right}</button><div class="cap"></div>`;
      document.body.appendChild(lb);
    }
    let i = 0;
    const img = lb.querySelector("img"), cap = lb.querySelector(".cap");
    const show = n => { i = (n + items.length) % items.length; img.src = items[i].src; img.alt = items[i].cap || ""; cap.textContent = `${items[i].cap || ""}  ·  ${i + 1} / ${items.length}`; };
    const close = () => { lb.classList.remove("on"); document.body.style.overflow = ""; };
    lb.querySelector(".x").onclick = close; lb.querySelector(".p").onclick = () => show(i - 1); lb.querySelector(".n").onclick = () => show(i + 1);
    lb.onclick = e => { if (e.target === lb) close(); };
    document.addEventListener("keydown", e => { if (!lb.classList.contains("on")) return; if (e.key === "Escape") close(); if (e.key === "ArrowLeft") show(i - 1); if (e.key === "ArrowRight") show(i + 1); });
    return n => { show(n); lb.classList.add("on"); document.body.style.overflow = "hidden"; };
  }


  // ---- Money rules (one place). Dates count from the oil company's acceptance date.
  const FEES = { booking: 999, platformPct: 5, graceDays: 5, lateDailyPct: 1, lateCapPct: 25, balanceDays: 5, advanceMonths: 2, lockInMonths: 3, noticeMonths: 2, escalationPct: 10 };
  const r0 = n => Math.round(n);
  const withFee = n => r0(n * (1 + FEES.platformPct / 100));
  // what a customer pays, by stage, for a given monthly space rent
  function plan(rent) {
    const half = r0(rent / 2), bal = r0(rent * 2.5);
    return { rent, half, balance: bal, platformPct: FEES.platformPct,
      now: half + r0(half * FEES.platformPct / 100) + FEES.booking, nowParts: { half, platform: r0(half * FEES.platformPct / 100), booking: FEES.booking },
      balanceTotal: withFee(bal), monthly: withFee(rent) };
  }
  // "Book for Rs 1" plan: booking price by area (it counts toward the platform fee), first month free,
  // last 2 months' rent paid within 5 days of acceptance.
  function bookPrice(area) { const a = Math.max(1, Number(area) || 0); return a <= 100 ? 1 : a <= 500 ? 449 : a <= 1000 ? 899 : 899 * Math.ceil(a / 1000); }
  function planOne(rent, area) {
    const price = bookPrice(area), advance = r0(rent * FEES.advanceMonths), platform = r0(advance * FEES.platformPct / 100), credit = Math.min(price, platform);
    return { rent, price, advance, platform, credit, afterAccept: advance + platform - credit, monthly: withFee(rent) };
  }
  // "Quote your rent" plan: only the Rs 999 platform quote fee at the time of the offer (never refunded or adjusted).
  // On acceptance: first month + 2 months' advance at the agreed rent, with the platform fee, within 5 days.
  function planQuote(rent) { const due = r0(rent * (1 + FEES.advanceMonths)); return { rent, now: FEES.booking, fee: FEES.booking, due, platform: r0(due * FEES.platformPct / 100), onAccept: withFee(due), monthly: withFee(rent) }; }
  // forecourt promotion: full fee for the chosen days + 5% platform fee + booking fee, paid at booking
  function isMetro(r) { const C = window.INFINCH || {}, list = (C.METRO_CITIES || []).map(x => x.toLowerCase());
    return [r && r.district, r && r.city, r && r.state].some(v => v && list.includes(String(v).trim().toLowerCase())); }
  function promoPlan(days, metro) {
    const C = window.INFINCH || {}, R = C.PROMO_RATE_DAY || { metro: 20000, other: 10000 }, rate = metro ? R.metro : R.other, d = Math.max(0, days | 0);
    const fee = rate * d, platform = r0(fee * FEES.platformPct / 100);
    // half of (fee + platform fee) + booking fee at booking; the other half after approval
    const half = r0((fee + platform) / 2), balance = fee + platform - half;
    return { rate, days: d, fee, platform, booking: FEES.booking, total: fee + platform + FEES.booking, advance: half + FEES.booking, balance, cancelKeep: r0(fee * 0.25) };
  }
  // same day each month as the acceptance date; short months fall back to their last day
  function addMonths(d, n) { const y = d.getFullYear(), m = d.getMonth() + n, last = new Date(y, m + 1, 0).getDate(); return new Date(y, m, Math.min(d.getDate(), last)); }
  const addDays = (d, n) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n);
  const fmtDate = d => d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
  // late fee: 5 free days, then 1% a day for 25 days (max 25%)
  function lateFee(amount, daysAfterDue) { const d = Math.max(0, Math.min(FEES.lateCapPct, daysAfterDue - FEES.graceDays)); return { pct: d, fee: r0(amount * d / 100), total: amount + r0(amount * d / 100) }; }
  function schedule(acceptDate, months = 3) {
    const a = new Date(acceptDate); const out = [{ label: 'Balance 2½ months (first month + 2 months advance)', due: a, last: addDays(a, FEES.balanceDays) }];
    for (let i = 1; i <= months; i++) { const due = addMonths(a, i); out.push({ label: 'Month ' + (i + 1) + ' space rent', due, last: addDays(due, FEES.graceDays) }); }
    return out;
  }

  // outlets where a use fits (size rule) and priority (EV / swap ready first)
  function fits(r, key) { const f = window.FORMATS[key]; return !f || r.area_sqft >= (f.min || 0); }
  function priority(r, key) { return key === 'battery-swap' || key === 'swap-station' ? r.battery_swap_feasible : key === 'ev-charging' ? r.ev_charger_existing : false; }
  function useOptions(selected) {
    return window.CATEGORIES.map(c => '<optgroup label="' + esc(c.name) + '">' + c.uses.map(u => '<option value="' + u[0] + '"' + (u[0] === selected ? ' selected' : '') + '>' + esc(u[1]) + '</option>').join('') + '</optgroup>').join('');
  }

  /* ---------- page transitions ---------- */
  (() => {
    const bar = document.createElement("div"); bar.className = "navbar-progress"; document.documentElement.appendChild(bar);
    document.addEventListener("click", e => {
      const a = e.target.closest("a[href]"); if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === "_blank" || a.hasAttribute("download")) return;
      const u = new URL(a.href, location.href); if (u.origin !== location.origin || (u.pathname === location.pathname && u.hash)) return;
      bar.classList.add("go");
    });
    addEventListener("pageshow", () => bar.classList.remove("go"));
  })();

  // Copy of every enquiry/booking goes to Netlify Forms, which emails hello@infinch.com. Supabase stays the main record. PAN/GSTIN are left out of the email copy.
  function notify(row) {
    try {
      const d = Object.assign({}, row.details || {}); delete d.pan; delete d.gstin;
      const b = new URLSearchParams({ "form-name": "enquiry" });
      ["kind", "name", "phone", "email", "company", "ro_code", "city", "space_format", "size_needed", "locations", "timeline", "duration", "start_date", "space_need", "message", "page"].forEach(k => { if (row[k] != null) b.set(k, String(row[k])); });
      if (Object.keys(d).length) b.set("details", JSON.stringify(d));
      fetch("/netlify-forms.html", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: b.toString() }).catch(() => {});
    } catch (e) {}
  }
  window.IF = { notify, isMetro, promoPlan, bookPrice, planOne, planQuote, FEES, plan, addMonths, addDays, fmtDate, lateFee, schedule, fits, priority, useOptions, esc, inr, fmtNum, title, cleanAddr, photoUrl, smallUrl, waLink, roadType, ICON, placeholder, listings, photos, card, reveal, countUp, slider, rail, map, form, lightbox };

  document.addEventListener("DOMContentLoaded", () => {
    initHeader(); reveal();
    document.querySelectorAll("form[data-enquiry]").forEach(form);
    if ("serviceWorker" in navigator) window.addEventListener("load", () => navigator.serviceWorker.register("/sw.js").catch(() => {}));
  });
})();
