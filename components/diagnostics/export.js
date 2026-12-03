import {finiteNumber,boundedInteger,enumValue,identifier,isoTimestamp} from './validation.js';
// Trusted, static schema only. Untrusted inputs must be JSON data, not arbitrary JS objects.
const blocked=new Set(['__proto__','prototype','constructor']);
const own=(o,k)=>Object.getOwnPropertyDescriptor(o,k);
const record=v=>v!==null&&typeof v==='object'&&!Array.isArray(v)&&
  (Object.getPrototypeOf(v)===Object.prototype||Object.getPrototypeOf(v)===null);
function fail(code){ const e=new Error(code);e.code=code;throw e; }
function datum(obj,key){
  const d=own(obj,key);
  if (!d) return undefined;
  if (!Object.hasOwn(d,'value')) fail('accessor');
  return d.value;
}
function checkCap(n){ if(!Number.isSafeInteger(n)||n<1) fail('invalid_limit');return n; }
function project(value,schema,depth,maxDepth){
  if(depth>maxDepth||!record(schema)) fail('schema');
  if(value===null&&schema.nullable===true)return null;
  switch(schema.type){
    case 'number': {const v=finiteNumber(value,schema);if(v!==null)return v;break;}
    case 'integer': {const v=boundedInteger(value,schema);if(v!==null)return v;break;}
    case 'enum': {const v=enumValue(value,schema.values);if(v!==null)return v;break;}
    case 'identifier': {const v=identifier(value,schema.pattern,checkCap(schema.maxLength));if(v!==null)return v;break;}
    case 'timestamp': {const v=isoTimestamp(value);if(v!==null)return v;break;}
    case 'boolean': if(typeof value==='boolean')return value;break;
    case 'array': {
      const max=checkCap(schema.maxItems);
      if(!Array.isArray(value)||value.length>max)break;
      const out=[];
      for(let i=0;i<value.length;i++){
        const item=datum(value,String(i));
        if(item===undefined)fail('invalid_value');
        out.push(project(item,schema.items,depth+1,maxDepth));
      }
      return out;
    }
    case 'object': {
      if(!record(value)||!record(schema.fields))break;
      const out=Object.create(null);
      for(const k of Object.keys(schema.fields)){
        if(blocked.has(k))fail('unsafe_key');
        const field=datum(schema.fields,k),v=datum(value,k);
        if(!record(field))fail('schema');
        if(v===undefined){if(field.required===true)fail('required');continue;}
        out[k]=project(v,field,depth+1,maxDepth);
      }
      return out;
    }
    default: fail('schema');
  }
  fail('invalid_value');
}
export function projectAllowed(value,schema,{maxDepth=8}={}){
  checkCap(maxDepth);
  if(maxDepth>32)fail('invalid_limit');
  return project(value,schema,0,maxDepth);
}
// Serialize only an allowlisted projection. No generic raw-object serializer.
export function serializeBounded(record,schema,{maxBytes,maxDepth=8,pretty=false,newline=false}={}){
  checkCap(maxBytes);
  const projected=projectAllowed(record,schema,{maxDepth});
  const text=JSON.stringify(projected,null,pretty?2:0)+(newline?'\n':'');
  const bytes=new TextEncoder().encode(text).byteLength;
  if(bytes>maxBytes)fail('size');
  return {text,bytes};
}
