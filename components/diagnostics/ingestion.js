// Caller supplies trusted destination/response and explicit byte budget.
export class DiagnosticInputError extends Error {
  constructor(code) { super(code); this.name='DiagnosticInputError'; this.code=code; }
}
function fail(code) { throw new DiagnosticInputError(code); }
function limit(maxBytes) {
  if (!Number.isSafeInteger(maxBytes)||maxBytes<1) fail('invalid_limit');
  return maxBytes;
}
export function parseBoundedJSON(bytes, {maxBytes, strictUTF8=true} = {}) {
  limit(maxBytes);
  if (!(bytes instanceof Uint8Array)) fail('invalid_bytes');
  if (bytes.byteLength>maxBytes) fail('size');
  let text;
  try { text=new TextDecoder('utf-8',{fatal:strictUTF8}).decode(bytes); } catch { fail('encoding'); }
  try { return JSON.parse(text); } catch { fail('json'); }
}
export async function readBoundedJSON(response, {maxBytes, strictUTF8=true, signal} = {}) {
  limit(maxBytes);
  if (signal?.aborted) fail('cancelled');
  if (!response?.ok || response.type==='opaqueredirect') fail('response');
  const declared=response.headers.get('content-length');
  if (declared!==null && /^\d+$/.test(declared) && Number(declared)>maxBytes) fail('size');
  if (!response.body) fail('stream');
  let reader;
  try { reader=response.body.getReader(); } catch { fail('stream'); }
  const chunks=[]; let total=0, complete=false;
  const cancel=()=>{ void reader.cancel().catch(()=>{}); };
  signal?.addEventListener('abort',cancel,{once:true});
  try {
    if (signal?.aborted) fail('cancelled');
    while (true) {
      const {done,value}=await reader.read();
      if (signal?.aborted) fail('cancelled');
      if (done) { complete=true; break; }
      if (!(value instanceof Uint8Array)) fail('stream');
      if (value.byteLength>maxBytes-total) fail('size');
      if (value.byteLength) {
        total+=value.byteLength;
        // Store bounded copies; do not retain a potentially much larger backing buffer.
        chunks.push(value.slice());
      }
    }
  } catch (error) {
    if (signal?.aborted) fail('cancelled');
    if (error instanceof DiagnosticInputError) throw error;
    fail('stream');
  } finally {
    signal?.removeEventListener('abort',cancel);
    if (!complete) cancel();
    reader.releaseLock();
  }
  const bytes=new Uint8Array(total); let at=0;
  for (const chunk of chunks) { bytes.set(chunk,at); at+=chunk.length; }
  return parseBoundedJSON(bytes,{maxBytes,strictUTF8});
}
