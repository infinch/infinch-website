// Versions portal API. The Netlify token lives only in the NETLIFY_TOKEN environment variable.
// Every call needs a signed-in Infinch admin (Supabase session checked with is_admin()).
import notes from "../../notes.json";
import titles from "../../titles.json";
const TK = Object.keys(titles).sort((a, b) => b.length - a.length);
const byTitle = t => { const k = TK.find(k => t.startsWith(k)); return k ? titles[k] : (t ? "" : "शुरुआती version"); };

const SITES = {
  infinch:    { id: "8a5b4e2e-c2f5-4ff9-964b-825ebda66f84", label: "Infinch",       url: "https://infinch.com" },
  flyhighsky: { id: "4ca7ee89-b530-4eaa-9647-b884130fd629", label: "Fly High Sky",  url: "https://flyhighsky.netlify.app" },
  chasing195: { id: "7139582c-fdd8-4838-8c3a-7501e9058f17", label: "Chasing 195",   url: "https://chasing195.netlify.app" },
};
const API = "https://api.netlify.com/api/v1";
const json = (body, status = 200) => new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", "cache-control": "no-store" } });

// The whole site is behind Netlify team login (only people signed in to the INFINCH Netlify team can open it).
// POST must also come from this page itself.
const sameOrigin = req => (req.headers.get("sec-fetch-site") || "") === "same-origin";

async function nf(path, init = {}) {
  const r = await fetch(API + path, { ...init, headers: { authorization: "Bearer " + process.env.NETLIFY_TOKEN, "content-type": "application/json", ...(init.headers || {}) } });
  if (!r.ok) throw new Error("Netlify " + r.status);
  const t = await r.text(); return t ? JSON.parse(t) : {};
}
async function versions(key) {
  const s = SITES[key];
  const [site, deps] = await Promise.all([nf("/sites/" + s.id), nf("/sites/" + s.id + "/deploys?per_page=100")]);
  const ready = deps.filter(d => d.state === "ready" && d.context === "production").sort((a, b) => a.created_at.localeCompare(b.created_at));
  const liveId = site.published_deploy && site.published_deploy.id;
  return {
    key, label: s.label, url: s.url, live: liveId, locked: !!(site.published_deploy && site.published_deploy.locked),
    latest: ready.length ? ready[ready.length - 1].id : null,
    list: ready.map((d, i) => {
      const sha = (d.commit_ref || "").slice(0, 7);
      return { n: i + 1, id: d.id, at: d.created_at, sha, title: (d.title || "").split("\n")[0].slice(0, 200), note: notes[key + ":" + sha] || notes[sha] || byTitle((d.title || "").split("\n")[0]), shot: /^https:\/\/[a-z0-9]+\.cloudfront\.net\//.test(d.screenshot_url || "") ? d.screenshot_url : "", preview: "https://" + d.id + "--" + site.name + ".netlify.app" };
    }).reverse(),
  };
}

export default async (req) => {
  if (!process.env.NETLIFY_TOKEN) return json({ error: "setup" }, 503);
  if (req.method === "POST" && !sameOrigin(req)) return json({ error: "origin" }, 403);
  try {
    if (req.method === "GET") {
      const out = await Promise.all(Object.keys(SITES).map(versions));
      return json({ sites: out });
    }
    if (req.method === "POST") {
      const b = await req.json().catch(() => ({}));
      const s = SITES[b.site];
      if (!s || typeof b.deploy !== "string" || !/^[a-f0-9]{24}$/.test(b.deploy)) return json({ error: "bad" }, 400);
      const v = await versions(b.site);
      const target = v.list.find(x => x.id === b.deploy);
      if (!target) return json({ error: "bad" }, 400);
      await nf("/sites/" + s.id + "/deploys/" + b.deploy + "/restore", { method: "POST" });
      // An older version is locked so a new change does not replace it by itself; the newest version unlocks.
      if (b.deploy === v.latest) await nf("/deploys/" + b.deploy + "/unlock", { method: "POST" }).catch(() => {});
      else await nf("/deploys/" + b.deploy + "/lock", { method: "POST" });
      return json({ ok: true, n: target.n });
    }
    return json({ error: "method" }, 405);
  } catch (e) {
    return json({ error: "netlify" }, 502);
  }
};
