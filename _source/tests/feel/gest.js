// how a hand moves a page: the distance for every 60th of a second. A trackpad: the fingers speed up and slow down, then the page runs out (macOS: the speed falls to a third in about 325 ms).
const D=1000/60;
const pad=(total,push=130,out=325)=>{ // total distance, how long the fingers are on it, how the rest runs out
  const v=[];let t=0;while(t<push){v.push(Math.sin(Math.PI/2*Math.min(1,(t+D)/push*1.15)));t+=D}let s=v[v.length-1];if(out){while(s>0.012){s*=Math.exp(-D/out);v.push(s)}}
  const sum=v.reduce((a,b)=>a+b,0);let carry=0;return v.map((x)=>{const d=x/sum*total+carry;const r=Math.round(d);carry=d-r;return r})};
const drag=(total,ms)=>{const n=Math.round(ms/D);const v=[...Array(n)].map((_,i)=>Math.sin(Math.PI*(i+0.5)/n));const s=v.reduce((a,b)=>a+b,0);let c=0;return v.map((x)=>{const d=x/s*total+c;const r=Math.round(d);c=d-r;return r})};
const wheel=(n,step=100,every=140)=>{ // a wheel with notches, as the browser itself smooths each (150 ms)
  const out=[];const N=Math.round((n*every+200)/D);let was=0;for(let i=1;i<=N;i++){const t=i*D;let y=0;for(let k=0;k<n;k++){const u=Math.min(1,Math.max(0,(t-k*every)/150));y+=step*u*u*(3-2*u)}out.push(Math.round(y)-was);was=Math.round(y)}return out};
const rest=(ms)=>Array(Math.round(ms/D)).fill(0);
module.exports={D,pad,drag,wheel,rest,KINDS:{
  tiny:()=>[...drag(90,190),...rest(650)], // two fingers, moved a centimetre, no run-out
  small:()=>[...pad(260,120,200),...rest(650)],
  usual:()=>[...pad(650,140,325),...rest(500)],
  flick:()=>[...pad(1900,110,325),...rest(700)],
  notch:()=>[...wheel(3),...rest(500)],
  crawl:()=>Array(90).fill(0).map((_,i)=>i%2?1:2), // reading along, some 90 pixels a second
}};
