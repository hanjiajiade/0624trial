const http = require('http');
const https = require('https');
const crypto = require('crypto');

const APPID = '71c62504';
const APIKey = '984b96c5fd0781e4081e2d1709be6cd0';
const APISecret = 'ZjkwZWFlMTVlN2FkYzg4MTIzMzFmYTkz';
const TARGET_HOST = 'maas-api.cn-huabei-1.xf-yun.com';
const TARGET_PATH = '/v2';
const PORT = 11434;

function generateToken() {
  const header = { alg: 'HMAC-SHA256', typ: 'JWT' };
  const payload = {
    iss: APPID,
    exp: Math.floor(Date.now() / 1000) + 86400,
    iat: Math.floor(Date.now() / 1000),
    jti: crypto.randomUUID(),
  };
  const b64url = (obj) =>
    Buffer.from(JSON.stringify(obj)).toString('base64')
      .replace(/=/g, '').replace(/\+/g, '-').replace(/\//g, '_');
  const h = b64url(header);
  const p = b64url(payload);
  const s = crypto.createHmac('sha256', APISecret)
    .update(`${h}.${p}`).digest('base64')
    .replace(/=/g, '').replace(/\+/g, '-').replace(/\//g, '_');
  return `${h}.${p}.${s}`;
}

let cachedToken = '';
let tokenExpiry = 0;

function getToken() {
  if (Date.now() / 1000 >= tokenExpiry - 60) {
    cachedToken = generateToken();
    tokenExpiry = Math.floor(Date.now() / 1000) + 86400;
  }
  return cachedToken;
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  const path = url.pathname;

  const options = {
    hostname: TARGET_HOST,
    port: 443,
    path: `${TARGET_PATH}${path}${url.search}`,
    method: req.method,
    headers: {
      ...req.headers,
      host: TARGET_HOST,
      authorization: `Bearer ${getToken()}`,
    },
  };
  delete options.headers['content-length'];

  const proxyReq = https.request(options, (proxyRes) => {
    res.writeHead(proxyRes.statusCode, proxyRes.headers);
    proxyRes.pipe(res);
  });

  proxyReq.on('error', (err) => {
    res.writeHead(500);
    res.end(JSON.stringify({ error: err.message }));
  });

  req.pipe(proxyReq);
});

server.listen(PORT, () => {
  console.log(`🚀 本地代理已启动: http://localhost:${PORT}/v1`);
  console.log(`   → 转发到 ${TARGET_HOST}${TARGET_PATH}`);
  console.log(`   → Token 自动刷新，无需手动操作`);
});
