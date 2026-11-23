/* LONGFRESH STROY: source resolution upgrader.
   SITE123 /100_* links are thumbnail derivatives and are not suitable for large cards.
   This script loads higher-resolution variants and checks their *real intrinsic dimensions*
   before using them. It never replaces an authentic project image with an unrelated stock image.
*/
(()=>{'use strict';
const seen=new Map();
const picturePattern=/^(https:\/\/files\.cdn-files-a\.com\/[^?#]*\/)(100_)([^/?#]+)(\?[^#]*)?$/i;
function extractUrl(style){
 const m=style.match(/url\(\s*(['"]?)(.*?)\1\s*\)/i);
 return m?m[2]:null;
}
function candidates(src){
 const m=src.match(picturePattern);
 if(!m) return [];
 const [_,dir,prefix,filename,query='']=m;
 // SITE123 may offer different derivatives for different uploaded images.
 // Try the documented-style normal variant first; only display a candidate if it really loads.
 return ['normal_','1920_','1200_','800_','600_',''].map(p=>dir+p+filename+query);
}
function load(url){
 if(seen.has(url))return seen.get(url);
 const result=new Promise(resolve=>{
  const img=new Image();let finished=false;
  function done(value){if(!finished){finished=true;resolve(value);}}
  img.onload=()=>done({url,w:img.naturalWidth,h:img.naturalHeight});
  img.onerror=()=>done(null);
  img.decoding='async'; img.src=url;
  // A slow or unreachable photo host must not block the rest of the site.
  setTimeout(()=>done(null),5500);
 });
 seen.set(url,result);return result;
}
function enhance(element){
 const current=element.getAttribute('style')||'';
 const src=extractUrl(current);
 if(!src||!picturePattern.test(src))return;
 const options=candidates(src);
 const width=Math.max(element.clientWidth||0,300);
 const dpr=Math.min(window.devicePixelRatio||1,2);
 const desired=Math.min(2200,Math.max(700,Math.round(width*dpr)));
 // Request variants concurrently; use only valid sources with enough real pixels.
 // Avoid multiple background loads per element. Keep the original as fallback.
 Promise.all(options.map(load)).then(found=>{
   const valid=found.filter(x=>x&&x.w>=400&&x.h>=250);
   if(!valid.length)return;
   const sufficient=valid.filter(x=>x.w>=desired);
   // Choose the smallest image that meets the target to keep site fast.
   // If none meets it, choose the highest-resolution available source.
   const best=sufficient.length
      ? sufficient.sort((a,b)=>a.w-b.w)[0]
      : valid.sort((a,b)=>b.w-a.w)[0];
   if(!best || !document.contains(element))return;
   element.style.backgroundImage='url("'+best.url.replace(/"/g,'%22')+'")';
   element.dataset.imageQuality='upgraded';
   element.dataset.imageWidth=String(best.w);
 }).catch(()=>{});
}
function init(){
  document.querySelectorAll('[style*="cdn-files-a.com"]').forEach(enhance);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});
else init();
})();
