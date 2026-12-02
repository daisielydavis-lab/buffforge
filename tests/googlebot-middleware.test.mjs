import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import {
  buildDataPoint,
  ipMatchesPrefixes,
  isGoogleCrawlerHostname,
  isGoogleSearchCrawler,
  onRequest,
  prefixesFromPayload,
  ptrNameFor,
  recordGooglebot,
  truncateUtf8,
  verifyClientIp,
} from "../functions/_middleware.js";

const GOOGLEBOT_UA = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)";

function jsonResponse(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json" },
  });
}

function memoryCache() {
  const store = new Map();
  return {
    async match(request) {
      const hit = store.get(request.url);
      return hit ? hit.clone() : undefined;
    },
    async put(request, response) {
      store.set(request.url, response.clone());
    },
    get(url) {
      return store.get(url);
    },
  };
}

test("matches the Search Console crawler tokens and skips AdsBot", () => {
  const accepted = [
    GOOGLEBOT_UA,
    "Googlebot-Image/1.0",
    "Googlebot-News",
    "Mozilla/5.0 (compatible; Google-InspectionTool/1.0;)",
    "Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.7103.113 Mobile Safari/537.36 (compatible; GoogleOther)",
    "Mozilla/5.0 (compatible; Storebot-Google/1.0; +http://www.google.com/bot.html)",
    "Mozilla/5.0 (compatible; Google-Site-Verification/1.0)",
    "googlebot/2.1",
  ];
  for (const ua of accepted) assert.equal(isGoogleSearchCrawler(ua), true, ua);

  const rejected = [
    "",
    "Mozilla/5.0 Chrome/120.0.0.0",
    "AdsBot-Google (+http://www.google.com/adsbot.html)",
    "Mozilla/5.0 (compatible; AdsBot-Google-Mobile; +http://www.google.com/mobile/adsbot.html)",
    "Mediapartners-Google",
    "FeedFetcher-Google",
    "GoogleOtherness",
    "MyGooglebotExtra",
    "Storebot-Googler",
    "Google-Site-Verifier",
  ];
  for (const ua of rejected) assert.equal(isGoogleSearchCrawler(ua), false, ua);
});

test("CIDR-matches published IPv4 and IPv6 ranges, including boundaries", () => {
  const prefixes = [
    "66.249.64.0/27",
    "66.249.64.32/27",
    "192.178.5.0/27",
    "34.100.182.96/28",
    "2001:4860:4801:10::/64",
    "2001:4860:4801:c::/64",
  ];
  assert.equal(ipMatchesPrefixes("66.249.64.0", prefixes), true);
  assert.equal(ipMatchesPrefixes("66.249.64.10", prefixes), true);
  assert.equal(ipMatchesPrefixes("66.249.64.31", prefixes), true);
  assert.equal(ipMatchesPrefixes("66.249.64.32", prefixes), true);
  assert.equal(ipMatchesPrefixes("66.249.64.63", prefixes), true);
  assert.equal(ipMatchesPrefixes("66.249.64.64", prefixes), false);
  assert.equal(ipMatchesPrefixes("192.178.5.27", prefixes), true);
  assert.equal(ipMatchesPrefixes("192.178.5.32", prefixes), false);
  assert.equal(ipMatchesPrefixes("34.100.182.95", prefixes), false);
  assert.equal(ipMatchesPrefixes("34.100.182.96", prefixes), true);
  assert.equal(ipMatchesPrefixes("34.100.182.111", prefixes), true);
  assert.equal(ipMatchesPrefixes("34.100.182.112", prefixes), false);
  assert.equal(ipMatchesPrefixes("8.8.8.8", prefixes), false);
  assert.equal(ipMatchesPrefixes("2001:4860:4801:10::1", prefixes), true);
  assert.equal(ipMatchesPrefixes("2001:4860:4801:10:ffff:ffff:ffff:ffff", prefixes), true);
  assert.equal(ipMatchesPrefixes("2001:4860:4801:0010:0000:0000:0000:0001", prefixes), true);
  assert.equal(ipMatchesPrefixes("2001:4860:4801:11::1", prefixes), false);
  assert.equal(ipMatchesPrefixes("2001:4860:4801:c::1", prefixes), true);
  assert.equal(ipMatchesPrefixes("2001:db8::1", prefixes), false);
  assert.equal(ipMatchesPrefixes("66.249.64.10", ["2001:4860:4801:10::/64"]), false);
  assert.equal(ipMatchesPrefixes("2001:4860:4801:10::1", ["66.249.64.0/27"]), false);
  assert.equal(ipMatchesPrefixes("not-an-ip", prefixes), false);
  assert.equal(ipMatchesPrefixes("66.249.64.10", ["not-a-cidr", "66.249.64.0/99"]), false);
});

test("builds reverse-DNS names and accepts only Google crawler hostnames", () => {
  assert.equal(ptrNameFor("66.249.66.1"), "1.66.249.66.in-addr.arpa");
  assert.equal(
    ptrNameFor("2001:4860:4801:10::1"),
    "1.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.1.0.0.1.0.8.4.0.6.8.4.1.0.0.2.ip6.arpa",
  );
  assert.equal(ptrNameFor("nope"), null);
  assert.equal(isGoogleCrawlerHostname("crawl-66-249-66-1.googlebot.com."), true);
  assert.equal(isGoogleCrawlerHostname("googlebot.com"), true);
  assert.equal(isGoogleCrawlerHostname("rate-limited-proxy.google.com"), true);
  assert.equal(isGoogleCrawlerHostname("googlebot.com.evil.com"), false);
  assert.equal(isGoogleCrawlerHostname("notgooglebot.com"), false);
  assert.equal(isGoogleCrawlerHostname("evil.google.com.attacker.com"), false);
});

test("reads ipv4Prefix and ipv6Prefix lists", () => {
  assert.equal(prefixesFromPayload(null), null);
  assert.equal(prefixesFromPayload({ prefixes: "nope" }), null);
  assert.deepEqual(prefixesFromPayload({
    prefixes: [
      { ipv6Prefix: "2001:4860:4801:10::/64" },
      { ipv4Prefix: "66.249.64.0/27" },
      { note: "skip" },
    ],
  }), ["2001:4860:4801:10::/64", "66.249.64.0/27"]);
});

test("truncates the index on a UTF-8 boundary and keeps the query in blob1", () => {
  const path = "你".repeat(40);
  const point = buildDataPoint({
    url: { pathname: "/" + path, search: "?q=1", hostname: "preview.buffforge.pages.dev" },
    userAgent: GOOGLEBOT_UA,
    ip: "66.249.64.10",
    method: "GET",
    status: 200,
    verified: true,
  });
  const indexBytes = new TextEncoder().encode(point.indexes[0]).byteLength;
  assert.ok(indexBytes <= 96);
  assert.equal(indexBytes, 94);
  assert.equal(point.indexes[0].includes("?"), false);
  assert.ok(point.blobs[0].endsWith("?q=1"));
  assert.equal(point.blobs[1], GOOGLEBOT_UA);
  assert.equal(point.blobs[2], "verified");
  assert.equal(point.blobs[3], "preview.buffforge.pages.dev");
  assert.equal(point.blobs[4], "GET");
  assert.equal(point.blobs[5], "66.249.64.10");
  assert.equal(point.doubles[0], 200);
  assert.equal(truncateUtf8("ééé", 5), "éé");
});

test("caches googlebot.json for 24h and does not use DNS when the list loads", async () => {
  const calls = [];
  const cache = memoryCache();
  const fetchImpl = async (url) => {
    calls.push(String(url));
    if (String(url).includes("googlebot.json")) {
      return jsonResponse({ prefixes: [{ ipv4Prefix: "203.0.113.0/24" }] });
    }
    throw new Error("dns should not run");
  };
  const deps = { fetch: fetchImpl, cache };
  assert.equal(await verifyClientIp("203.0.113.9", deps), true);
  assert.equal(await verifyClientIp("198.51.100.9", deps), false);
  assert.equal(await verifyClientIp("203.0.113.9", deps), true);
  assert.deepEqual(calls, [
    "https://developers.google.com/static/search/apis/ipranges/googlebot.json",
  ]);
  const stored = cache.get(calls[0]);
  assert.equal(stored.headers.get("cache-control"), "public, max-age=86400");
});

test("uses reverse DNS only when the ranges fetch fails, then forward-confirms", async () => {
  const calls = [];
  const fetchImpl = async (url) => {
    const href = String(url);
    calls.push(href);
    if (href.includes("googlebot.json")) return jsonResponse({ error: true }, 503);
    if (href.includes("type=PTR")) {
      return jsonResponse({
        Status: 0,
        Answer: [{ type: 12, data: "crawl-66-249-66-1.googlebot.com." }],
      });
    }
    if (href.includes("type=A")) {
      return jsonResponse({
        Status: 0,
        Answer: [{ type: 1, data: "66.249.66.1" }],
      });
    }
    throw new Error("unexpected " + href);
  };
  assert.equal(await verifyClientIp("66.249.66.1", { fetch: fetchImpl, cache: null }), true);
  assert.equal(calls.length, 3);

  const mismatch = [];
  const fetchMismatch = async (url) => {
    const href = String(url);
    mismatch.push(href);
    if (href.includes("googlebot.json")) throw new Error("network");
    if (href.includes("type=PTR")) {
      return jsonResponse({
        Status: 0,
        Answer: [{ type: 12, data: "crawl-66-249-66-1.googlebot.com." }],
      });
    }
    return jsonResponse({ Status: 0, Answer: [{ type: 1, data: "203.0.113.5" }] });
  };
  assert.equal(await verifyClientIp("66.249.66.1", { fetch: fetchMismatch, cache: null }), false);

  const spoof = [];
  const fetchSpoof = async (url) => {
    spoof.push(String(url));
    if (String(url).includes("googlebot.json")) return new Response("not-json", { status: 200 });
    return jsonResponse({
      Status: 0,
      Answer: [{ type: 12, data: "googlebot.com.evil.com." }],
    });
  };
  assert.equal(await verifyClientIp("66.249.66.1", { fetch: fetchSpoof, cache: null }), false);
  assert.equal(spoof.some((href) => href.includes("type=A")), false);
});

test("returns next() unchanged and logs one verified point without blocking on the ranges fetch", async () => {
  const previousFetch = globalThis.fetch;
  const previousCaches = globalThis.caches;
  let release;
  const writes = [];
  let fetchStarted = false;
  globalThis.caches = undefined;
  globalThis.fetch = async (url) => {
    fetchStarted = true;
    assert.match(String(url), /googlebot\.json$/);
    await new Promise((resolve) => { release = resolve; });
    return jsonResponse({ prefixes: [{ ipv4Prefix: "203.0.113.0/24" }] });
  };
  const response = new Response("page-body", {
    status: 201,
    headers: { "x-keep": "yes", "cache-control": "public, max-age=60" },
  });
  const pending = [];
  const context = {
    request: new Request("https://preview.buffforge.pages.dev/ru/gta-6/?q=1", {
      method: "GET",
      headers: {
        "user-agent": GOOGLEBOT_UA,
        "CF-Connecting-IP": "203.0.113.9",
      },
    }),
    env: {
      GOOGLEBOT_LOGS: {
        writeDataPoint(point) { writes.push(point); },
      },
    },
    async next() { return response; },
    waitUntil(promise) { pending.push(promise); },
  };
  try {
    const raced = await Promise.race([
      onRequest(context),
      new Promise((resolve) => setTimeout(() => resolve("blocked"), 200)),
    ]);
    assert.notEqual(raced, "blocked");
    assert.equal(raced, response);
    assert.equal(raced.status, 201);
    assert.equal(raced.headers.get("x-keep"), "yes");
    assert.equal(raced.headers.get("cache-control"), "public, max-age=60");
    assert.equal(await raced.text(), "page-body");
    assert.equal(fetchStarted, true);
    assert.equal(writes.length, 0);
    release();
    await Promise.all(pending);
    assert.equal(writes.length, 1);
    assert.equal(writes[0].indexes[0], "/ru/gta-6/");
    assert.equal(writes[0].blobs[0], "/ru/gta-6/?q=1");
    assert.equal(writes[0].blobs[1], GOOGLEBOT_UA);
    assert.equal(writes[0].blobs[2], "verified");
    assert.equal(writes[0].blobs[3], "preview.buffforge.pages.dev");
    assert.equal(writes[0].blobs[4], "GET");
    assert.equal(writes[0].blobs[5], "203.0.113.9");
    assert.equal(writes[0].doubles[0], 201);
  } finally {
    globalThis.fetch = previousFetch;
    globalThis.caches = previousCaches;
  }
});

test("does not log ordinary visitors or run without the binding", async () => {
  let waited = false;
  const response = new Response("ok", { status: 200 });
  const browser = {
    request: new Request("https://buffforge.com/", {
      headers: { "user-agent": "Mozilla/5.0 Chrome/120.0.0.0" },
    }),
    env: { GOOGLEBOT_LOGS: { writeDataPoint() { throw new Error("should not write"); } } },
    async next() { return response; },
    waitUntil() { waited = true; },
  };
  assert.equal(await onRequest(browser), response);
  assert.equal(waited, false);

  const unbound = {
    request: new Request("https://buffforge.com/robots.txt", {
      headers: { "user-agent": GOOGLEBOT_UA, "cf-connecting-ip": "66.249.64.1" },
    }),
    env: {},
    async next() { return response; },
    waitUntil() { waited = true; },
  };
  assert.equal(await onRequest(unbound), response);
  assert.equal(waited, false);
});

test("swallows write failures and still returns the original response", async () => {
  const response = new Response("still-here", { status: 404, headers: { "x-page": "404" } });
  let settled = false;
  const context = {
    request: new Request("https://buffforge.com/missing", {
      headers: { "user-agent": "Googlebot-Image/1.0", "cf-connecting-ip": "" },
    }),
    env: { GOOGLEBOT_LOGS: { writeDataPoint() { throw new Error("dataset down"); } } },
    async next() { return response; },
    waitUntil(promise) {
      promise.then(() => { settled = true; }, () => { settled = "rejected"; });
    },
  };
  const result = await onRequest(context);
  await new Promise((resolve) => setTimeout(resolve, 0));
  assert.equal(result, response);
  assert.equal(await result.text(), "still-here");
  assert.equal(result.status, 404);
  assert.equal(result.headers.get("x-page"), "404");
  assert.equal(settled, true);
});

test("does not swallow a failure from next()", async () => {
  await assert.rejects(() => onRequest({
    request: new Request("https://buffforge.com/"),
    env: { GOOGLEBOT_LOGS: { writeDataPoint() {} } },
    async next() { throw new Error("asset failed"); },
    waitUntil() { throw new Error("should not log"); },
  }), /asset failed/);
});

test("recordGooglebot writes unverified when verification cannot be completed", async () => {
  const writes = [];
  await recordGooglebot({
    request: new Request("https://buffforge.com/sitemap.xml", {
      method: "HEAD",
      headers: { "user-agent": GOOGLEBOT_UA, "cf-connecting-ip": "203.0.113.8" },
    }),
    env: { GOOGLEBOT_LOGS: { writeDataPoint(point) { writes.push(point); } } },
  }, { status: 200 }, {
    fetch: async () => { throw new Error("offline"); },
    cache: null,
  });
  assert.equal(writes.length, 1);
  assert.equal(writes[0].blobs[2], "unverified");
  assert.equal(writes[0].blobs[4], "HEAD");
  assert.equal(writes[0].doubles[0], 200);
  const budget = writes[0].blobs.reduce((sum, blob) => sum + new TextEncoder().encode(blob).byteLength, 0);
  assert.ok(budget <= 16 * 1024);
});

test("middleware does not consult Cloudflare Bot Management fields", () => {
  const source = readFileSync(new URL("../functions/_middleware.js", import.meta.url), "utf8");
  assert.equal(/botManagement|cf-bot-score|verifiedBot|corporateProxy|request\.cf/i.test(source), false);
  assert.match(source, /context\.next\(\)/);
  assert.match(source, /context\.env\.GOOGLEBOT_LOGS/);
  assert.match(source, /developers\.google\.com\/static\/search\/apis\/ipranges\/googlebot\.json/);
});
