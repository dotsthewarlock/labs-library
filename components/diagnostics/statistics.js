import {isoTimestamp} from './validation.js';
// Finite samples only; null/undefined are missing; no mutation or coercion.
function rounded(value,digits) {
  if (value===null||!Number.isFinite(value)) return null;
  if (digits===null) return value;
  const scale=10**digits;
  const scaled=value*scale;
  return Number.isFinite(scaled)?Math.round(scaled)/scale:value;
}
export function summarize(values,{percentiles=[0.5,0.95],digits=2}={}) {
  if (!Array.isArray(values)||!Array.isArray(percentiles)||
      percentiles.some(p=>typeof p!=='number'||!Number.isFinite(p)||p<0||p>1)||
      (digits!==null&&(!Number.isInteger(digits)||digits<0||digits>12))) throw new TypeError('invalid_statistics_options');
  const samples=values.filter(v=>typeof v==='number'&&Number.isFinite(v)).sort((a,b)=>a-b);
  const n=samples.length;
  const quantile=p=>{
    if (!n) return null;
    const k=(n-1)*p,i=Math.floor(k),a=samples[i],b=samples[Math.ceil(k)],f=k-i;
    if (a===b) return rounded(a,digits);
    const diff=b-a;
    return rounded(Number.isFinite(diff)?a+diff*f:a*(1-f)+b*f,digits);
  };
  return {n,missing:values.length-n,median:quantile(.5),max:n?rounded(samples[n-1],digits):null,
    percentiles:percentiles.map(p=>({p,value:quantile(p)}))};
}
export function ratio(n,d,{scale=1,digits=2}={}) {
  if (![n,d,scale].every(v=>typeof v==='number'&&Number.isFinite(v))||d===0||
      (digits!==null&&(!Number.isInteger(digits)||digits<0||digits>12))) return null;
  return rounded(n/d*scale,digits);
}
export function elapsedMinutes(start,end) {
  const a=isoTimestamp(start),b=isoTimestamp(end);
  return a===null||b===null?null:(Date.parse(b)-Date.parse(a))/60000;
}
