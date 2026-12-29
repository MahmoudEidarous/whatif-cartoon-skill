// Camera, sun, small helpers, and the "lens" (glow, soft focus, dark corners, grain).
import * as THREE from "three";
import {RoomEnvironment} from "three/addons/environments/RoomEnvironment.js";
export {THREE};
export const W=1920,H=1080,FPS=24,Q=new URLSearchParams(location.search);
let s0=7;export const sd=n=>{s0=n|0},rnd=()=>{s0=(s0+0x6D2B79F5)|0;let t=Math.imul(s0^(s0>>>15),1|s0);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296},rr=(a,b)=>a+rnd()*(b-a),pick=a=>a[Math.floor(rnd()*a.length)];
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},back=x=>{x=clamp(x);return 1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)},mix=(a,b,k)=>a+(b-a)*k,V=(x,y,z)=>new THREE.Vector3(x,y,z);
export const cv=(w,h,f,rep)=>{const c=document.createElement("canvas");c.width=w;c.height=h;f(c.getContext("2d"),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;if(rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...rep)}return t};
export function setup({exposure=1,env=0,tone=THREE.NeutralToneMapping}={}){
 const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(+(Q.get("r")||1.5));R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=tone;R.toneMappingExposure=exposure;
 const S=new THREE.Scene(),C=new THREE.PerspectiveCamera(35,W/H,.05,500);if(env){S.environment=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=env}
 const cam=(p,l,f,sh=0,t=0,roll=0)=>{C.position.copy(p).add(V(Math.sin(t*61)*sh,Math.sin(t*73+1)*sh,Math.sin(t*53)*sh*.5));C.up.set(Math.sin(roll),Math.cos(roll),0);C.lookAt(l);C.fov=f;C.updateProjectionMatrix()};
 const sun=(col,i,p,size=20,map=4096)=>{const s=new THREE.DirectionalLight(col,i);s.position.copy(p);s.castShadow=true;s.shadow.mapSize.set(map,map);Object.assign(s.shadow.camera,{left:-size,right:size,top:size,bottom:-size,near:.5,far:120});s.shadow.radius=5;s.shadow.bias=-.0004;s.shadow.normalBias=.03;S.add(s,s.target);return s};
 R.go=()=>R.render(S,C);return{R,S,C,cam,sun}}
export const M=(color,o={})=>new THREE.MeshStandardMaterial({color,roughness:.9,...o}),PM=(color,o={})=>new THREE.MeshPhysicalMaterial({color,roughness:.45,...o});
export const mesh=(g,m,p,x=0,y=0,z=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o},box=(w,h,d,m,x,y,z,p)=>mesh(new THREE.BoxGeometry(w,h,d),m,p,x,y,z),cyl=(a,b,h,m,x,y,z,p,n=24)=>mesh(new THREE.CylinderGeometry(a,b,h,n),m,p,x,y,z),ball=(r,m,x,y,z,p,n=24)=>mesh(new THREE.SphereGeometry(r,n,Math.round(n*.7)),m,p,x,y,z);
export const lathe=(pts,m,p,n=40)=>mesh(new THREE.LatheGeometry(pts.map(a=>new THREE.Vector2(...a)),n),m,p),tube=(pts,r,m,p,n=40,k=10)=>mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),n,r,k),m,p);
export function limb(p,mat,r,seg=10,rad=8){const m=mesh(new THREE.BufferGeometry(),mat,p);m.set=(a,b,c)=>{m.geometry.dispose();m.geometry=new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(a,b,c),seg,r,rad)};return m}
export const puffTex=(c="255,250,240")=>cv(128,128,x=>{const g=x.createRadialGradient(64,64,2,64,64,63);g.addColorStop(0,`rgba(${c},.95)`);g.addColorStop(.5,`rgba(${c},.36)`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;x.fillRect(0,0,128,128)});
export const sprites=(n,tex,p,add)=>Array.from({length:n},()=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:tex,transparent:true,depthWrite:false,opacity:0,blending:add?THREE.AdditiveBlending:THREE.NormalBlending}));p.add(s);return s});
// ---------- the "lens": glow, soft focus, dark corners, a little film grain
const mk=(w,h)=>{const c=document.createElement("canvas");c.width=w;c.height=h;return c};
export const out=mk(W,H);export const O=out.getContext("2d");O.imageSmoothingQuality="high";const b1=mk(480,270),B=b1.getContext("2d"),b2=mk(480,270),B2=b2.getContext("2d"),t0=mk(960,540),T0=t0.getContext("2d"),t1=mk(W,H),T=t1.getContext("2d");
const grainC=mk(1280,720);{const g=grainC.getContext("2d"),d=g.createImageData(1280,720);sd(5);for(let i=0;i<d.data.length;i+=4){const v=rnd()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)}
const reset=c=>{c.filter="none";c.globalAlpha=1;c.globalCompositeOperation="source-over"};
export function finish(R,{bloom=0,tilt,focus,vig=.3,grain=.06,vc="20,8,30",fade=0,fr=0,post}={}){R.go();reset(O);O.drawImage(R.domElement,0,0,W,H);
 if(tilt||focus){const f=tilt||focus;reset(T);T.clearRect(0,0,W,H);reset(T0);T0.filter=`blur(${f.px/2}px)`;T0.drawImage(out,-15,-8,990,557);T.drawImage(t0,0,0,W,H);T.globalCompositeOperation="destination-in";let g;
  if(tilt){g=T.createLinearGradient(0,0,0,H);const a=clamp(f.y-f.h),b=clamp(f.y+f.h);g.addColorStop(0,"#000");g.addColorStop(clamp(a*.55),"rgba(0,0,0,.95)");g.addColorStop(a,"rgba(0,0,0,0)");g.addColorStop(b,"rgba(0,0,0,0)");g.addColorStop(clamp(b+(1-b)*.55),"rgba(0,0,0,.95)");g.addColorStop(1,"#000");T.fillStyle=g;T.fillRect(0,0,W,H)}
  else{T.save();T.translate(f.x*W,f.y*H);T.scale(f.rx*W,f.ry*H);g=T.createRadialGradient(0,0,.6,0,0,1.25);g.addColorStop(0,"rgba(0,0,0,0)");g.addColorStop(1,"#000");T.fillStyle=g;T.fillRect(-9,-9,18,18);T.restore()}
  O.drawImage(t1,0,0)}
 if(bloom){reset(B);B.drawImage(out,0,0,480,270);B.globalCompositeOperation="multiply";B.drawImage(b1,0,0);B.drawImage(b1,0,0);O.globalCompositeOperation="screen";O.globalAlpha=Math.min(1,bloom);reset(B2);B2.clearRect(0,0,480,270);B2.filter="blur(3px)";B2.drawImage(b1,0,0);O.drawImage(b2,-10,-6,W+20,H+12);reset(B2);B2.clearRect(0,0,480,270);B2.filter="blur(11px)";B2.drawImage(b1,-10,-5,500,280);O.drawImage(b2,0,0,W,H);reset(O)}
 if(post){O.save();post(O);O.restore();reset(O)}
 if(vig){const g=O.createRadialGradient(W/2,H/2,H*.45,W/2,H/2,H*1.08);g.addColorStop(0,`rgba(${vc},0)`);g.addColorStop(1,`rgba(${vc},${vig})`);O.fillStyle=g;O.fillRect(0,0,W,H)}
 if(grain){O.globalCompositeOperation="overlay";O.globalAlpha=grain;sd(Math.floor(fr/2)*17+3);const x=-rnd()*200,y=-rnd()*200;O.drawImage(grainC,x,y,W*1.15,H*1.2);reset(O)}
 if(fade){O.fillStyle=`rgba(0,0,0,${fade})`;O.fillRect(0,0,W,H)}}
