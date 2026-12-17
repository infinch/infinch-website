// Versions portal API. The Netlify token lives only in the NETLIFY_TOKEN environment variable.
// Every call needs a signed-in Infinch admin (Supabase session checked with is_admin()).
import notes from "../../notes.json";

const SB_URL = "https://ylmfvqajtfhuxfchcsio.supabase.co";
const SB_KEY = "sb_publishable_Owby6_ooMPpiWgjec2dIGg_Nx5Srsrt";
const SITES = {
  infinch:    { id: "8a5b4e2e-c2f5-4ff9-964b-825ebda66f84", label: "Infinch",       url: "https://infinch.com" },
  flyhighsky: { id: "4ca7ee89-b530-4eaa-9647-b884130fd629", label: "Fly High Sky",  url: "https://flyhighsky.netlify.app" },
  chasing195: { id: "7139582c-fdd8-4838-8c3a-7501e9058f17", label: "Chasing 195",   url: "https://chasing195.netlify.app" },
};
const API = "https://api.netlify.com/api/v1";
const json = (body, status = 200) => new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", "cache-control": "no-store" } });

async function isAdmin(req) {
  const auth = req.headers.get("authorization") || "";
  if (!/^Bearer [A-Za-z0-9._-]{20,4096}$/.test(auth)) return false;
  const r = await fetch(SB_URL + "/rest/v1/rpc/is_admin", { method: "POST", headers: { apikey: SB_KEY, authorization: auth, "content-type": "application/json" }, body: "{}" });
  return r.ok && (await r.json()) === true;
}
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
      return { n: i + 1, id: d.id, at: d.created_at, sha, title: (d.title || "").split("\n")[0].slice(0, 200), note: notes[key + ":" + sha] || notes[sha] || "", preview: "https://" + d.id + "--" + site.name + ".netlify.app" };
    }).reverse(),
  };
}

export default async (req) => {
  if (!process.env.NETLIFY_TOKEN) return json({ error: "setup" }, 503);
  if (!(await isAdmin(req))) return json({ error: "login" }, 401);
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
