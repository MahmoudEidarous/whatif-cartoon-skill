// The stage: one scene, one sun, and the clock that cuts every shot to its sentence (cues.json).
import * as K from "./kit.js";import*as cast from"./cast.js";import*as sets from"./sets.js";import*as draw from"./draw.js";import*as fx from"./fx.js";
const{THREE,V,clamp}=K;
export function stage({exposure=1.12}={}){const cu=window.CUES,L=Object.fromEntries(cu.lines.map(l=>[l.id,l])),{R,S,C,cam:c0,sun}=K.setup({exposure});
 const hemi=new THREE.HemisphereLight(0xffffff,0xffffff,1);S.add(hemi);const sn=sun(0xffffff,3,V(-6,9,7),9,2048);S.fog=new THREE.Fog(0xffffff,30,90);const SETS={},HIDE=[];
 const G={...K,...cast,...sets,...draw,...fx,R,S,C,L,cues:cu,hemi,sn,SETS,
  /** camera: place, look at, lens angle, shake, time, roll */ cam:(p,l,f=36,sh=0,t=0,ro=0)=>{cast.fU.value=Math.tan(f*Math.PI/360);c0(p,l,f,sh,t,ro)},
  /** sky colour, ground colour, soft light, sun colour, sun strength, where the sun is, what it shines on */ light:(sk,gr,hi,sc,si,sp,tg=V(0,0,0))=>{hemi.color.set(sk);hemi.groundColor.set(gr);hemi.intensity=hi;sn.color.set(sc);sn.intensity=si;sn.position.copy(sp).add(tg);sn.target.position.copy(tg)},
  /** colour of the light on the people, 1,1,1 = normal */ tint:(r=1,g=1,b=1)=>cast.tU.value.setRGB(r,g,b),
  /** add a set: put("room",makeRoom(S)) */ put:(n,g)=>{SETS[n]=g;g.visible=false;return g},
  /** everything in this list is hidden and reset at the start of every picture */ hide:(...a)=>{HIDE.push(...a);return a[0]},
  /** show one set: use("street",background,fogColour,fogStart,fogEnd) */ use:(n,bg,fog=0xffffff,a=34,b=110)=>{for(const k in SETS)SETS[k].visible=k==n;S.background=bg?.isTexture||bg?.isColor?bg:new THREE.Color(bg);S.fog.color.set(fog);S.fog.near=a;S.fog.far=b;cast.tU.value.setRGB(1,1,1)},
  /** seconds since a spoken line started */ at:(id,t)=>t-L[id].s,
  /** running legs and arms, q = time x speed */ run:(q,a=1)=>({y:Math.abs(Math.sin(q))*.12,rx:.3,rz:Math.sin(q)*.05,fl:V(-.13,Math.max(0,Math.cos(q))*.36*a,Math.sin(q)*.46*a),fr:V(.13,Math.max(0,-Math.cos(q))*.36*a,-Math.sin(q)*.46*a),fxl:Math.max(0,Math.cos(q))*.8,fxr:Math.max(0,-Math.cos(q))*.8,l:V(-.4,.72,-Math.sin(q)*.42+.1),r:V(.4,.72,Math.sin(q)*.42+.1),hl:"fist",hr:"fist",el:V(-.14,-.16,-.1),er:V(.14,-.16,-.1)}),
  /** where a point in the world is on the picture, in pixels */ screen:p=>{const q=p.clone().project(C);return[(q.x*.5+.5)*K.W,(.5-q.y*.5)*K.H]},
  /** last line of every shot: glow, blur, dark corners, drawings on top */ FIN:(o,fr)=>K.finish(R,{grain:.03,vig:.2,vc:"30,12,70",bloom:.16,...o,fr}),
  /** turn a table of shots into the film. shot(u,w,d,t,fr): u = seconds in the shot (camera), w = the same but on every second picture (people), d = its length, t = film time, fr = picture number */
  film:SH=>(t,two,fr)=>{let i=cu.shots.findIndex(s=>t<s.s+s.d-1e-4);if(i<0)i=cu.shots.length-1;const s=cu.shots[i],u=t-s.s;for(const o of HIDE){o.visible=false;if(o.pose){o.position.set(0,0,0);o.rotation.set(0,0,0);o.headOnly(false)}}if(!SH[s.n])throw Error("no shot called "+s.n);SH[s.n](u,Math.max(0,Math.floor(u*12+1e-3)/12),s.d,t,fr)}};
 return G}
