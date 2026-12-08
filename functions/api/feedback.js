const AIRPORTS = new Set(["airport14-jichang-pingce", "airport15-jichang-pingce", "airport16-jichang-pingce", "airport17-jichang-pingce", "airport18-jichang-pingce", "airport19-jichang-pingce", "airport20-jichang-pingce", "airport21-jichang-pingce", "airport22-jichang-pingce", "airport23-jichang-pingce", "airport24-jichang-pingce", "airport25-jichang-pingce", "airport26-jichang-pingce", "airport27-jichang-pingce", "airport28-jichang-pingce", "airport29-jichang-pingce", "airport30-jichang-pingce", "baoyun-jichang-pingce", "cailuyun-jichang-pingce", "cloudflux-jichang-pingce", "helios-jichang-pingce", "huanyuyun-jichang-pingce", "jinyun-jichang-pingce", "jisuyun-jichang-pingce", "jiuyun-jichang-pingce", "kunpeng-jichang-pingce", "liyun-jichang-pingce", "miaomiaoyun-jichang-pingce", "nexitaly-jichang-pingce", "nimbus-jichang-pingce", "orbital-jichang-pingce", "phantom-jichang-pingce", "shanhai-jichang-pingce", "shanshuiyun-jichang-pingce", "shunyun-jichang-pingce", "stargate-jichang-pingce", "vortex-jichang-pingce", "yuntu-jichang-pingce"]);
const CATEGORIES = new Set([
  '连接超时 / 频繁断开',
  '错误 / 订阅更新失败',
  '疑似封锁',
  '晚高峰卡顿 / 降速',
  '平台访问 / 解锁限制',
  '恢复情况 / 售后体验',
]);
const NETWORKS = new Set(['中国电信', '中国移动', '中国联通', '其他 / 海外网络']);
const RECOVERY = new Set(['仍然存在', '已经恢复', '暂不确定']);

function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });
}

function clean(value, max) {
  return typeof value === 'string' ? value.trim().slice(0, max) : '';
}

export async function onRequest(context) {
  const { request, env } = context;
  if (request.method === 'GET') {
    return env.DB
      ? json({ ok: true, configured: true })
      : json({ ok: false, configured: false, message: '投稿数据库尚未配置' }, 503);
  }
  if (request.method !== 'POST') return json({ ok: false, message: '仅支持 GET 或 POST' }, 405);
  if (!env.DB) return json({ ok: false, message: '投稿服务尚未配置，请稍后再试' }, 503);

  const origin = request.headers.get('origin');
  if (origin && origin !== new URL(request.url).origin) return json({ ok: false, message: '请求来源无效' }, 403);
  if (!request.headers.get('content-type')?.includes('application/json')) return json({ ok: false, message: '请求格式无效' }, 415);
  const raw = await request.text();
  if (new TextEncoder().encode(raw).length > 16000) return json({ ok: false, message: '投稿内容过长' }, 413);
  let input;
  try { input = JSON.parse(raw); } catch { return json({ ok: false, message: '请求格式无效' }, 400); }
  if (!input || typeof input !== 'object' || Array.isArray(input)) return json({ ok: false, message: '请求格式无效' }, 400);
  if (input.consent !== 'on') return json({ ok: false, message: '请确认投稿授权' }, 400);
  if (clean(input.website, 80)) return json({ ok: false, message: '请求被拒绝' }, 400);

  const data = {
    airport: clean(input.airport, 80),
    category: clean(input.category, 40),
    occurredAt: clean(input.occurredAt, 40),
    region: clean(input.region, 40),
    network: clean(input.network, 30),
    client: clean(input.client, 100),
    nodeRegion: clean(input.nodeRegion, 60),
    recovery: clean(input.recovery, 20),
    description: clean(input.description, 2000),
    nickname: clean(input.nickname, 30) || '匿名',
  };
  if (!AIRPORTS.has(data.airport) || !CATEGORIES.has(data.category) || !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$/.test(data.occurredAt) || !Number.isFinite(Date.parse(data.occurredAt + '+08:00')) || !data.region || !NETWORKS.has(data.network) || !data.client || !RECOVERY.has(data.recovery) || data.description.length < 20) {
    return json({ ok: false, message: '请完整填写必填项，问题描述至少 20 字' }, 400);
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(`INSERT INTO feedback_submissions
    (id, airport, category, occurred_at, region, network, client, node_region, recovery, description, nickname, status, created_at)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending', datetime('now'))`)
    .bind(id, data.airport, data.category, data.occurredAt, data.region, data.network, data.client, data.nodeRegion, data.recovery, data.description, data.nickname)
    .run();
  return json({ ok: true, id, message: '已收到投稿，审核后会决定是否公开' }, 201);
}
