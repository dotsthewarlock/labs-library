import {finiteNumber,boundedInteger,enumValue,identifier,isoTimestamp} from '../../components/diagnostics/validation.js';
import {parseBoundedJSON,readBoundedJSON} from '../../components/diagnostics/ingestion.js';
import {summarize,ratio,elapsedMinutes} from '../../components/diagnostics/statistics.js';
import {projectAllowed,serializeBounded} from '../../components/diagnostics/export.js';
const enc=s=>new TextEncoder().encode(s);
let passed=0;
function eq(actual,expected){if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error('fixture mismatch: '+JSON.stringify([actual,expected]));passed++;}
function throws(fn,code){try{fn();}catch(e){eq(e.code,code);return;}throw Error('expected '+code);}
async function rejects(fn,code){try{await fn();}catch(e){eq(e.code,code);return;}throw Error('expected '+code);}
eq([finiteNumber(0),finiteNumber('0'),finiteNumber(NaN),finiteNumber(Infinity),finiteNumber(-1),finiteNumber(10,{min:0,max:10}),finiteNumber(11,{max:10})],[0,null,null,null,null,10,null]);
eq([boundedInteger(1.5),boundedInteger(3),boundedInteger(2**53,{max:1e20}),enumValue('ok',['ok']),enumValue(1,[1]),identifier('123',/\d+/,20),identifier('x123',/\d+/,20)],[null,3,null,'ok',null,'123',null]);
eq([isoTimestamp('2024-02-29T12:00:00.123456+01:00'),isoTimestamp('2023-02-29T00:00:00Z'),isoTimestamp('2024-01-01T24:00:00Z'),isoTimestamp('2024-01-01T00:00:00+24:00'),isoTimestamp('2024-01-01'),isoTimestamp('2024-01-01T00:00:00Z\n')],['2024-02-29T11:00:00.123Z',null,null,null,null,null]);
eq(elapsedMinutes('2024-01-01T00:10:00Z','2024-01-01T00:00:00Z'),-10);
eq(elapsedMinutes(null,'2024-01-01T00:00:00Z'),null);
const values=[10,0,5,null,20];
const s=summarize(values);
eq(s,{n:4,missing:1,median:7.5,max:20,percentiles:[{p:.5,value:7.5},{p:.95,value:18.5}]});
eq(values,[10,0,5,null,20]);
eq(summarize([null,NaN,'1']).n,0);
eq(summarize([]).median,null);
eq(summarize([7]).percentiles,[{p:.5,value:7},{p:.95,value:7}]);
eq(summarize([-Number.MAX_VALUE,Number.MAX_VALUE],{digits:null}).median,0);
eq([ratio(1,3,{scale:100}),ratio(0,0),ratio('1',2)],[33.33,null,null]);
// D5 original valid-sample formula, independently stated reference vectors.
for(const a of [[],[0],[1,2],[2,7,11,90],[null,0,0,4],[0.005,1.235,2.345]]){
 const sorted=a.filter(x=>x!==null).sort((x,y)=>x-y);
 const q=p=>{if(!sorted.length)return null;const k=(sorted.length-1)*p,i=Math.floor(k);return Math.round((sorted[i]+(sorted[Math.ceil(k)]-sorted[i])*(k-i))*100)/100;};
 const x=summarize(a);eq([x.n,x.median,x.percentiles[1].value,x.max],[sorted.length,q(.5),q(.95),sorted.length?Math.round(sorted.at(-1)*100)/100:null]);
}
const raw=enc('{"x":"é"}');
eq(parseBoundedJSON(raw,{maxBytes:raw.length}),{x:'é'});
throws(()=>parseBoundedJSON(raw,{maxBytes:raw.length-1}),'size');
throws(()=>parseBoundedJSON(new Uint8Array([255]),{maxBytes:4}),'encoding');
throws(()=>parseBoundedJSON(enc('{'),{maxBytes:4}),'json');
throws(()=>parseBoundedJSON(raw,{}),'invalid_limit');
eq(await readBoundedJSON(new Response(raw),{maxBytes:raw.length}),{x:'é'});
await rejects(()=>readBoundedJSON(new Response(raw,{headers:{'content-length':'999'}}),{maxBytes:raw.length}),'size');
let cancelled=false;
const stream=new ReadableStream({pull(c){c.enqueue(enc('123456'));},cancel(){cancelled=true;}});
await rejects(()=>readBoundedJSON(new Response(stream),{maxBytes:5}),'size');
eq(cancelled,true);
const ctrl=new AbortController();ctrl.abort();
await rejects(()=>readBoundedJSON(new Response(raw),{maxBytes:20,signal:ctrl.signal}),'cancelled');
let aborted=false;
const active=new AbortController();
const hanging=new ReadableStream({pull(){},cancel(){aborted=true;}});
const pending=readBoundedJSON(new Response(hanging),{maxBytes:20,signal:active.signal});
active.abort();await rejects(()=>pending,'cancelled');eq(aborted,true);
await rejects(()=>readBoundedJSON(new Response(null,{status:204}),{maxBytes:20}),'stream');
await rejects(()=>readBoundedJSON(new Response('x',{status:500}),{maxBytes:20}),'response');
const schema={type:'object',fields:{count:{type:'integer',max:10,required:true},entries:{type:'array',maxItems:2,items:{type:'object',fields:{state:{type:'enum',values:['ok','failed'],required:true}}}}}};
const unsafe=JSON.parse('{"count":1,"secret":"SYNTHETIC_SECRET","__proto__":{"polluted":true},"entries":[{"state":"ok","token":"SYNTHETIC_TOKEN"}]}');
const expected={count:1,entries:[{state:'ok'}]};
eq(projectAllowed(unsafe,schema),expected);
eq(Object.prototype.polluted,undefined);
const out=serializeBounded(unsafe,schema,{maxBytes:200,newline:true});
eq(out.text,JSON.stringify(expected)+'\n');eq(out.bytes,enc(out.text).length);
throws(()=>serializeBounded(unsafe,schema,{maxBytes:out.bytes-1,newline:true}),'size');
throws(()=>projectAllowed({count:'1'},schema),'invalid_value');
throws(()=>projectAllowed({},schema),'required');
throws(()=>projectAllowed({count:1,entries:[{state:'SYNTHETIC_SECRET'}]},schema),'invalid_value');
throws(()=>projectAllowed({count:1,entries:[{state:'ok'},{state:'ok'},{state:'ok'}]},schema),'invalid_value');
throws(()=>projectAllowed(unsafe,schema,{maxDepth:1}),'schema');
throws(()=>projectAllowed({count:1},{type:'object',fields:JSON.parse('{"__proto__":{"type":"boolean"}}')}),'unsafe_key');
throws(()=>projectAllowed(Object.defineProperty({},'count',{get(){throw Error('SYNTHETIC_SECRET');}}),schema),'accessor');
eq(serializeBounded({state:'é'},{type:'object',fields:{state:{type:'enum',values:['é']}}},{maxBytes:14}).bytes,14);
console.log('PASS diagnostic fixtures',passed);
export {passed};
