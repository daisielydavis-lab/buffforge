// Preview-only Googlebot crawl log.
// Always return the response from context.next() unchanged. Verification and
// the Analytics Engine write run in waitUntil and cannot affect status,
// headers, or body. A missing GOOGLEBOT_LOGS binding skips the write.

const GOOGLEBOT_RANGES_URL =
  "https://developers.google.com/static/search/apis/ipranges/googlebot.json";
const RANGES_CACHE_SECONDS = 24 * 60 * 60;
const RANGES_MAX_BYTES = 256 * 1024;
const DOH_URL = "https://cloudflare-dns.com/dns-query";
const DOH_MAX_BYTES = 64 * 1024;
const INDEX_MAX_BYTES = 96;
const PATH_QUERY_MAX_BYTES = 8192;
const UA_MAX_BYTES = 2048;
const HOST_MAX_BYTES = 253;
const METHOD_MAX_BYTES = 32;
const IP_MAX_BYTES = 64;
const BLOB_BUDGET_BYTES = 16 * 1024;
const RANGES_TIMEOUT_MS = 8000;
const DOH_TIMEOUT_MS = 5000;
const MAX_PTR_FOLLOW = 4;

// Search Console crawlers only. AdsBot and other Google fetchers are omitted.
// Googlebot-Image and Googlebot-News also match the Googlebot token.
const GOOGLE_SEARCH_CRAWLERS = [
  "Googlebot",
  "Googlebot-Image",
  "Googlebot-News",
  "Google-InspectionTool",
  "GoogleOther",
  "Storebot-Google",
  "Google-Site-Verification",
];

const CRAWLER_PATTERNS = GOOGLE_SEARCH_CRAWLERS.map(function (token) {
  return new RegExp(
    "(?:^|[^A-Za-z0-9])" + escapeRegExp(token) + "(?![A-Za-z0-9])",
    "i",
  );
});

export async function onRequest(context) {
  const response = await context.next();
  try {
    scheduleGooglebotLog(context, response);
  } catch {
    // Logging must never change the response.
  }
  return response;
}

function scheduleGooglebotLog(context, response) {
  const request = context && context.request;
  if (!request || !request.headers || typeof request.headers.get !== "function") return;
  const userAgent = request.headers.get("user-agent") || "";
  if (!isGoogleSearchCrawler(userAgent)) return;
  if (!context.env || !context.env.GOOGLEBOT_LOGS) return;
  if (typeof context.waitUntil !== "function") return;
  context.waitUntil(recordGooglebot(context, response).catch(function () {}));
}

export async function recordGooglebot(context, response, deps) {
  try {
    const dataset = context && context.env && context.env.GOOGLEBOT_LOGS;
    if (!dataset || typeof dataset.writeDataPoint !== "function") return;
    const request = context.request;
    const url = new URL(request.url);
    const userAgent = request.headers.get("user-agent") || "";
    const ip = (request.headers.get("cf-connecting-ip") || "").trim();
    let verified = false;
    try {
      verified = await verifyClientIp(ip, deps);
    } catch {
      verified = false;
    }
    dataset.writeDataPoint(buildDataPoint({
      url: url,
      userAgent: userAgent,
      ip: ip,
      method: request.method,
      status: response && response.status,
      verified: verified,
    }));
  } catch {
    // A failed write is dropped. The page response was already produced.
  }
}

export function isGoogleSearchCrawler(userAgent) {
  if (typeof userAgent !== "string" || userAgent.length === 0) return false;
  for (let i = 0; i < CRAWLER_PATTERNS.length; i++) {
    if (CRAWLER_PATTERNS[i].test(userAgent)) return true;
  }
  return false;
}

export function buildDataPoint(input) {
  const url = input.url;
  const pathname = url.pathname || "/";
  const pathAndQuery = (pathname + (url.search || "")).trim();
  const blobs = fitBlobBudget([
    truncateUtf8(pathAndQuery, PATH_QUERY_MAX_BYTES),
    truncateUtf8(input.userAgent || "", UA_MAX_BYTES),
    input.verified ? "verified" : "unverified",
    truncateUtf8(url.hostname || "", HOST_MAX_BYTES),
    truncateUtf8(input.method || "", METHOD_MAX_BYTES),
    truncateUtf8(input.ip || "", IP_MAX_BYTES),
  ]);
  const status = Number(input.status);
  return {
    indexes: [truncateUtf8(pathname, INDEX_MAX_BYTES)],
    blobs: blobs,
    doubles: [Number.isFinite(status) ? status : 0],
  };
}

export function truncateUtf8(value, maxBytes) {
  const text = typeof value === "string" ? value : value == null ? "" : String(value);
  const limit = Number.isFinite(maxBytes) && maxBytes > 0 ? Math.floor(maxBytes) : 0;
  if (limit === 0) return "";
  const encoder = new TextEncoder();
  if (encoder.encode(text).byteLength <= limit) return text;
  let used = 0;
  let out = "";
  for (const char of text) {
    const size = encoder.encode(char).byteLength;
    if (used + size > limit) break;
    used += size;
    out += char;
  }
  return out;
}

export async function verifyClientIp(ip, deps) {
  if (!parseIp(ip)) return false;
  const fetchImpl = deps && deps.fetch ? deps.fetch : globalThis.fetch.bind(globalThis);
  const cache = deps && Object.prototype.hasOwnProperty.call(deps, "cache")
    ? deps.cache
    : defaultCache();
  try {
    const prefixes = await loadPrefixes(fetchImpl, cache);
    return ipMatchesPrefixes(ip, prefixes);
  } catch {
    try {
      return await verifyByDns(ip, fetchImpl);
    } catch {
      return false;
    }
  }
}

export function prefixesFromPayload(payload) {
  if (!payload || typeof payload !== "object" || !Array.isArray(payload.prefixes)) return null;
  const prefixes = [];
  for (const entry of payload.prefixes) {
    if (!entry || typeof entry !== "object") continue;
    if (typeof entry.ipv4Prefix === "string" && entry.ipv4Prefix) prefixes.push(entry.ipv4Prefix);
    if (typeof entry.ipv6Prefix === "string" && entry.ipv6Prefix) prefixes.push(entry.ipv6Prefix);
  }
  return prefixes;
}

export function ipMatchesPrefixes(ip, prefixes) {
  const parsed = parseIp(ip);
  if (!parsed || !Array.isArray(prefixes)) return false;
  for (const prefix of prefixes) {
    if (cidrContains(parsed, prefix)) return true;
  }
  return false;
}

export function parseIp(ip) {
  if (typeof ip !== "string") return null;
  const text = ip.trim();
  if (!text) return null;
  if (text.includes(":")) {
    const value = ipv6ToBigInt(text);
    return value === null ? null : { family: 6, value: value };
  }
  const value = ipv4ToBigInt(text);
  return value === null ? null : { family: 4, value: value };
}

export function ptrNameFor(ip) {
  const parsed = parseIp(ip);
  if (!parsed) return null;
  if (parsed.family === 4) {
    const octets = [];
    let value = parsed.value;
    for (let i = 0; i < 4; i++) {
      octets.push(String(value & 255n));
      value >>= 8n;
    }
    return octets.join(".") + ".in-addr.arpa";
  }
  const hex = parsed.value.toString(16).padStart(32, "0");
  return hex.split("").reverse().join(".") + ".ip6.arpa";
}

export function isGoogleCrawlerHostname(hostname) {
  const host = normalizeHostname(hostname);
  if (!host || host.length > 253 || !/^[a-z0-9.-]+$/.test(host)) return false;
  const labels = host.split(".");
  for (const label of labels) {
    if (label.length === 0 || label.length > 63) return false;
  }
  return host === "googlebot.com"
    || host === "google.com"
    || host.endsWith(".googlebot.com")
    || host.endsWith(".google.com");
}

async function loadPrefixes(fetchImpl, cache) {
  const cacheKey = new Request(GOOGLEBOT_RANGES_URL, { method: "GET" });
  if (cache && typeof cache.match === "function") {
    try {
      const cached = await cache.match(cacheKey);
      if (cached) {
        const prefixes = prefixesFromPayload(JSON.parse(await readLimitedText(cached, RANGES_MAX_BYTES)));
        if (prefixes) return prefixes;
      }
    } catch {
      // A broken cache entry falls through to a fresh fetch.
    }
  }

  const response = await fetchImpl(GOOGLEBOT_RANGES_URL, {
    method: "GET",
    headers: { accept: "application/json" },
    signal: AbortSignal.timeout(RANGES_TIMEOUT_MS),
  });
  if (!response || !response.ok) throw new Error("googlebot ranges unavailable");
  const text = await readLimitedText(response, RANGES_MAX_BYTES);
  const prefixes = prefixesFromPayload(JSON.parse(text));
  if (!prefixes) throw new Error("googlebot ranges invalid");

  if (cache && typeof cache.put === "function") {
    try {
      await cache.put(cacheKey, new Response(text, {
        status: 200,
        headers: {
          "content-type": "application/json; charset=utf-8",
          "cache-control": "public, max-age=" + RANGES_CACHE_SECONDS,
        },
      }));
    } catch {
      // Verification still uses the payload if the cache write fails.
    }
  }
  return prefixes;
}

async function verifyByDns(ip, fetchImpl) {
  const ptrName = ptrNameFor(ip);
  const expected = parseIp(ip);
  if (!ptrName || !expected) return false;
  const ptrAnswers = await dohQuery(ptrName, "PTR", fetchImpl);
  const names = [];
  for (const record of ptrAnswers) {
    if (!record || record.type !== 12 || typeof record.data !== "string") continue;
    const host = normalizeHostname(record.data);
    if (!isGoogleCrawlerHostname(host)) continue;
    names.push(host);
    if (names.length >= MAX_PTR_FOLLOW) break;
  }
  if (names.length === 0) return false;

  const recordType = expected.family === 4 ? "A" : "AAAA";
  const expectedType = expected.family === 4 ? 1 : 28;
  for (const host of names) {
    const answers = await dohQuery(host, recordType, fetchImpl);
    for (const record of answers) {
      if (!record || record.type !== expectedType || typeof record.data !== "string") continue;
      const got = parseIp(record.data);
      if (got && got.family === expected.family && got.value === expected.value) return true;
    }
  }
  return false;
}

async function dohQuery(name, type, fetchImpl) {
  const url = DOH_URL + "?name=" + encodeURIComponent(name) + "&type=" + encodeURIComponent(type);
  const response = await fetchImpl(url, {
    method: "GET",
    headers: { accept: "application/dns-json" },
    signal: AbortSignal.timeout(DOH_TIMEOUT_MS),
  });
  if (!response || !response.ok) throw new Error("dns lookup failed");
  const payload = JSON.parse(await readLimitedText(response, DOH_MAX_BYTES));
  if (!payload || payload.Status !== 0 || !Array.isArray(payload.Answer)) return [];
  return payload.Answer;
}

function cidrContains(parsed, cidr) {
  if (typeof cidr !== "string") return false;
  const slash = cidr.lastIndexOf("/");
  if (slash <= 0) return false;
  const bitsText = cidr.slice(slash + 1);
  if (!/^\d{1,3}$/.test(bitsText)) return false;
  const bits = Number(bitsText);
  const network = parseIp(cidr.slice(0, slash).trim());
  if (!network || network.family !== parsed.family) return false;
  const width = parsed.family === 4 ? 32 : 128;
  if (!Number.isInteger(bits) || bits < 0 || bits > width) return false;
  if (bits === 0) return true;
  const shift = BigInt(width - bits);
  return (parsed.value >> shift) === (network.value >> shift);
}

function ipv4ToBigInt(input) {
  const parts = input.split(".");
  if (parts.length !== 4) return null;
  let value = 0n;
  for (const part of parts) {
    if (!/^[0-9]{1,3}$/.test(part)) return null;
    if (part.length > 1 && part.startsWith("0")) return null;
    const octet = Number(part);
    if (octet > 255) return null;
    value = (value << 8n) + BigInt(octet);
  }
  return value;
}

function ipv6ToBigInt(input) {
  let text = input.trim().toLowerCase();
  const zone = text.indexOf("%");
  if (zone !== -1) text = text.slice(0, zone);
  if (!text || text.includes(".")) return null;
  const halves = text.split("::");
  if (halves.length > 2) return null;
  const head = parseIpv6Groups(halves[0]);
  if (!head) return null;
  let tail = [];
  if (halves.length === 2) {
    tail = parseIpv6Groups(halves[1]);
    if (!tail) return null;
  }
  const missing = 8 - head.length - tail.length;
  if (halves.length === 1 && missing !== 0) return null;
  if (halves.length === 2 && missing < 1) return null;
  const groups = halves.length === 2 ? head.concat(new Array(missing).fill("0"), tail) : head;
  if (groups.length !== 8) return null;
  let value = 0n;
  for (const group of groups) {
    if (!/^[0-9a-f]{1,4}$/.test(group)) return null;
    value = (value << 16n) + BigInt(parseInt(group, 16));
  }
  return value;
}

function parseIpv6Groups(part) {
  if (part === "") return [];
  const groups = part.split(":");
  if (groups.some(function (group) { return group.length === 0; })) return null;
  return groups;
}

async function readLimitedText(response, maxBytes) {
  if (!response || typeof response.text !== "function") throw new Error("empty ranges response");
  if (!response.body || typeof response.body.getReader !== "function") {
    const text = await response.text();
    if (new TextEncoder().encode(text).byteLength > maxBytes) throw new Error("ranges response too large");
    return text;
  }
  const reader = response.body.getReader();
  const chunks = [];
  let total = 0;
  try {
    while (true) {
      const step = await reader.read();
      if (step.done) break;
      if (!step.value) continue;
      total += step.value.byteLength;
      if (total > maxBytes) {
        try { await reader.cancel(); } catch { /* ignore */ }
        throw new Error("ranges response too large");
      }
      chunks.push(step.value);
    }
  } finally {
    try { reader.releaseLock(); } catch { /* already released */ }
  }
  const merged = new Uint8Array(total);
  let offset = 0;
  for (const chunk of chunks) {
    merged.set(chunk, offset);
    offset += chunk.byteLength;
  }
  return new TextDecoder().decode(merged);
}

function fitBlobBudget(blobs) {
  const next = blobs.slice();
  const encoder = new TextEncoder();
  const total = function () {
    return next.reduce(function (sum, blob) {
      return sum + encoder.encode(blob).byteLength;
    }, 0);
  };
  for (const index of [1, 0]) {
    while (total() > BLOB_BUDGET_BYTES && next[index]) {
      const current = next[index];
      const shrunk = truncateUtf8(current, Math.max(0, encoder.encode(current).byteLength - 256));
      next[index] = shrunk === current ? "" : shrunk;
    }
  }
  return next;
}

function defaultCache() {
  try {
    if (typeof caches === "undefined" || !caches || !caches.default) return null;
    return caches.default;
  } catch {
    return null;
  }
}

function normalizeHostname(value) {
  return String(value || "").trim().replace(/\.+$/, "").toLowerCase();
}

function escapeRegExp(value) {
  return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}
