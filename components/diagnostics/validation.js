// Diagnostic value primitives. Invalid values are null; no coercion.
export function finiteNumber(value, {min = 0, max = 1e9} = {}) {
  return typeof value === 'number' && Number.isFinite(value) &&
    Number.isFinite(min) && Number.isFinite(max) && min <= value && value <= max ? value : null;
}
export function boundedInteger(value, bounds) {
  return Number.isSafeInteger(value) ? finiteNumber(value, bounds) : null;
}
export function enumValue(value, allowed) {
  return typeof value === 'string' && Array.isArray(allowed) && allowed.includes(value) ? value : null;
}
export function identifier(value, pattern, maxLength = 128) {
  if (typeof value !== 'string' || !Number.isSafeInteger(maxLength) || maxLength < 1 ||
      value.length > maxLength || !(pattern instanceof RegExp) || pattern.global || pattern.sticky) return null;
  const match = pattern.exec(value);
  return match && match.index === 0 && match[0] === value ? value : null;
}
// Strict calendar/offset validation; canonical UTC milliseconds. No naive dates.
export function isoTimestamp(value) {
  if (typeof value !== 'string' || value.length > 32) return null;
  const m = /^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d):(\d\d)(?:\.(\d{1,6}))?(Z|[+-]\d\d:\d\d)$/.exec(value);
  if (!m || m[0] !== value) return null;
  const [,y,mo,d,h,mi,s,,zone] = m;
  const year=Number(y),month=Number(mo),day=Number(d);
  const leap=year%4===0&&(year%100!==0||year%400===0);
  const days=[31,leap?29:28,31,30,31,30,31,31,30,31,30,31];
  if (year<1||month<1||month>12||day<1||day>days[month-1]||
      Number(h)>23||Number(mi)>59||Number(s)>59||
      (zone!=='Z'&&(Number(zone.slice(1,3))>23||Number(zone.slice(4))>59))) return null;
  const ms=Date.parse(value);
  if (!Number.isFinite(ms)) return null;
  const out=new Date(ms).toISOString();
  return /^\d{4}-/.test(out)&&!out.startsWith('0000-')?out:null;
}
