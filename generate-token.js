const crypto = require('crypto');

const APPID = '71c62504';
const APIKey = '984b96c5fd0781e4081e2d1709be6cd0';
const APISecret = 'ZjkwZWFlMTVlN2FkYzg4MTIzMzFmYTkz';

function generateToken(apiKey, apiSecret, appId) {
  const header = { alg: 'HMAC-SHA256', typ: 'JWT' };
  const payload = {
    iss: appId,
    exp: Math.floor(Date.now() / 1000) + 86400,
    iat: Math.floor(Date.now() / 1000),
    jti: crypto.randomUUID(),
  };

  const b64url = (obj) =>
    Buffer.from(JSON.stringify(obj))
      .toString('base64')
      .replace(/=/g, '').replace(/\+/g, '-').replace(/\//g, '_');

  const headerEncoded = b64url(header);
  const payloadEncoded = b64url(payload);
  const signature = crypto
    .createHmac('sha256', apiSecret)
    .update(`${headerEncoded}.${payloadEncoded}`)
    .digest('base64')
    .replace(/=/g, '').replace(/\+/g, '-').replace(/\//g, '_');

  return `${headerEncoded}.${payloadEncoded}.${signature}`;
}

const token = generateToken(APIKey, APISecret, APPID);
console.log('Bearer', token);
