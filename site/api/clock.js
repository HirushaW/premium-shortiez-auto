// The backup clock, called twice an hour by Vercel (see ../vercel.json; the free plan allows each line once a day, at any minute of its hour). Same rules as autopost/clock.py:
// for each job, find the last time it should have started; if no run has started since then, start one.
// Needs the environment variable GH_CLOCK_TOKEN: a GitHub fine-grained token for this one repo, permission "Actions: read and write".
// Calling it more often than needed does nothing, so the address needs no password.
const REPO = 'HirushaW/premium-shortiez-auto';
const JOBS = { // UTC; keep the same as autopost/clock.py
  'publish.yml': ['00:06', '04:06', '15:06', '17:06', '19:06'],
  'comments.yml': ['04:06', '15:06', '19:06'],
  'stats.yml': ['04:06', '15:06'],
  'render.yml': ['19:06'],
};

function lastDue(times, now) {
  const day = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate());
  return Math.max(...times.flatMap(t => { const [h, m] = t.split(':').map(Number), x = day + (h * 60 + m) * 60000; return [x, x - 86400000]; }).filter(x => x <= now.getTime()));
}

let keyExpires; // GitHub tells it with every answer
async function gh(path, body) {
  const r = await fetch(`https://api.github.com/repos/${REPO}/actions/workflows/${path}`, {
    method: body ? 'POST' : 'GET', body: body && JSON.stringify(body),
    headers: { authorization: `Bearer ${process.env.GH_CLOCK_TOKEN}`, accept: 'application/vnd.github+json', 'user-agent': 'clock' },
  });
  keyExpires = r.headers.get('github-authentication-token-expiration') || keyExpires;
  if (!r.ok) throw new Error(`GitHub answered ${r.status}`);
  return r.status === 204 ? null : r.json().catch(() => null);
}

module.exports = async (req, res) => {
  if (!process.env.GH_CLOCK_TOKEN) return res.status(503).json({ ok: false, reason: 'no key yet' });
  if (!/^(github_pat_|ghp_)/.test(process.env.GH_CLOCK_TOKEN)) return res.status(503).json({ ok: false, reason: 'the saved key is not a GitHub key' });
  const out = {}; let ok = true;
  for (const [wf, times] of Object.entries(JOBS)) {
    try {
      const runs = (await gh(`${wf}/runs?per_page=10&branch=main`)).workflow_runs.filter(r => !/\bs\d+-|\btest\b/.test(r.display_title) && r.conclusion !== 'cancelled'); // not counted: renders asked for by id, tests, cancelled runs
      if (runs[0] && Date.parse(runs[0].created_at) >= lastDue(times, new Date())) { out[wf] = 'fine'; continue; }
      await gh(`${wf}/dispatches`, { ref: 'main' }); out[wf] = 'started';
    } catch (e) { out[wf] = e.message; ok = false; }
  }
  console.log(JSON.stringify(out));
  res.status(ok ? 200 : 500).json({ ok, ...out, keyExpires: keyExpires || 'no date given' });
};
module.exports.lastDue = lastDue;
