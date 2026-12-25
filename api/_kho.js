// Phan dung chung cua cac file trong api/ (ten bat dau bang _ nen Vercel khong tao duong dan rieng).
import { get } from '@vercel/blob';

export const json = (obj, status = 200) => new Response(JSON.stringify(obj), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
});

// ETag doc qua get() la header HTTP; khi CDN nen gzip/br no thanh ETag "yeu" (W/"..."), ma put({ ifMatch }) chi nhan ETag "manh".
// Truoc day client giu ETag yeu nen moi lan luu deu bi tu choi (kho chung dung yen tu 12/12). Luon dua ve dang manh.
export const strongEtag = e => String(e || '').replace(/^W\//, '') || null;

export async function readCurrent(path) {
  const r = await get(path, { access: 'private', useCache: false, headers: { 'accept-encoding': 'identity' } });
  if (!r || r.statusCode !== 200) return null;
  const text = await new Response(r.stream).text();
  const j = JSON.parse(text);
  return { etag: strongEtag(r.blob.etag), state: j.state ?? null, savedAt: j.savedAt ?? null };
}
