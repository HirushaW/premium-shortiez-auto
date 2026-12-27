import { THREE, place, look, land, water, dome, NOISE, SKY } from '/lib/terrain.js';
import { fonts, text, head, captions, credit, film, ss, lerp, clamp } from '/lib/type.js';
const cv = document.getElementById('c'), g = cv.getContext('2d');
const P2 = (px, py) => [(px - 650) * 20, (py - 550) * 20];
let R, S, cam, L, T, P, W, U, tl, empire, boat, spray, sprayU, rocks;
const S0 = P2(726, 470); // Gilbert Inlet, where the rock fell in
const EDRIE0 = P2(392, 742);
const FT = 3.28084, RUN = 524.3;
window.ready = (async () => {
  await fonts(); tl = await (await fetch('timeline.json')).json();
  P = await place({ dem: 'data/dem.png', tex: 'data/tci.jpg', W: 26000, H: 22000 });
  R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(1080, 1920, false); R.outputColorSpace = THREE.LinearSRGBColorSpace;
  S = new THREE.Scene(); cam = new THREE.PerspectiveCamera(46, 1080 / 1920, 1, 90000); L = look();
  U = { uFront: { value: -1 }, uAmp: { value: 0 }, uRun: { value: -100 }, uS0: { value: new THREE.Vector2(...S0) }, uBoat: { value: new THREE.Vector2(...EDRIE0) }, uSpur: { value: new THREE.Vector2(...P2(672, 462)) }, uScar: { value: 0 }, uSlab: { value: 0 }, uSlabP: { value: new THREE.Vector2(...P2(778, 432)) }, uCalm: { value: 1 }, uLineA: { value: 0 }, uRaw: { value: 0 }, uIR: { value: 0 }, tI: { value: null } };
  const ir = await new THREE.TextureLoader().loadAsync('data/ir.jpg'); ir.flipY = false; ir.anisotropy = 8; ir.colorSpace = THREE.NoColorSpace; U.tI.value = ir;
  const waveGLSL = `uniform float uFront,uAmp,uCalm;uniform vec2 uS0,uBoat;
  float body(vec2 p){float d=distance(p,uS0);d+=(fbm(p/420.)-.5)*150.*smoothstep(90.,700.,distance(p,uBoat));float x=uFront-d;return uFront<0.?0.:(x<0.?exp(-x*x/3600.):exp(-x/900.)*(.75+.25*cos(x/110.)))*uAmp;}
  float swell(vec2 p){float s=(vn(p/31.+uT*vec2(.22,.12))-.5)*1.3*uCalm+(vn(p/11.-uT*.35)-.5)*.5*uCalm;return s+body(p)*(1.+.10*(vn(p/16.+uT*.8)-.5));}
  float foam(vec2 p){if(uFront<0.)return 0.;float d=distance(p,uS0);d+=(fbm(p/420.)-.5)*150.*smoothstep(90.,700.,distance(p,uBoat));float x=uFront-d;return clamp(smoothstep(-34.,14.,x)*exp(-max(x-40.,0.)/520.)*1.15,0.,1.);}`;
  T = land(P, L, { raw: 'c=mix(c,raw,uRaw);', uniforms: U, head: 'uniform sampler2D tI;uniform float uIR,uRaw,uRun,uScar,uSlab,uLineA;uniform vec2 uSpur,uSlabP;',
    albedo: `float w=1.-smoothstep(900.,1500.,distance(vP.xz,uSpur+vec2(-100.,250.)));float edge=(fbm(vP.xz/70.)-.5)*60.;
      float wet=w*(1.-smoothstep(uRun-14.,uRun+4.,vP.y+edge*step(uRun,515.)+edge*.35));
      a=mix(a,vec3(.17,.155,.135)*(.55+.9*r1),w*uScar*(1.-smoothstep(${(RUN - 8).toFixed(1)},${(RUN + 6).toFixed(1)},vP.y+edge*.3))*.9);
      float fq=dot(vP.xz,vec2(.7,.7));float fl=fbm(vec2(fq/17.+fbm(vP.xz/60.)*2.2,vP.y/46.+uT*2.2))*.62+fbm(vec2(fq/6.,vP.y/19.+uT*3.4))*.38;float lead=smoothstep(uRun-120.,uRun-6.,vP.y+edge);float wh=clamp(smoothstep(.40,.70,fl)*.7+lead*.85*smoothstep(.2,.55,fl+.12)+(1.-smoothstep(10.,90.,vP.y))*.5*smoothstep(.35,.6,fl),0.,1.);a=mix(a,mix(vec3(.20,.205,.20),vec3(.60,.61,.60),wh),wet);if(wet>.4)n=normalize(vec3(n.x*.6,n.y+.5,n.z*.6)+vec3(fl-.5,0.,.5-fl)*.7);
      float sd=length((vP.xz-uSlabP)/vec2(330.,520.));float slab=(1.-smoothstep(.86,1.,sd+(r1-.5)*.3))*(1.-smoothstep(880.,930.,vP.y));`,
    emit: `float ln=exp(-pow((vP.y-${RUN.toFixed(1)})/(3.+d*.0011),2.))*w*uLineA;c=mix(c,vec3(1.,.72,.26),ln);float rim=smoothstep(.70,.86,sd+(r1-.5)*.3)*slab;c=mix(c,vec3(.93,.34,.15)*(.3+li*.55),(slab*.30+rim*.65)*uSlab);vec3 raw=mix(pow(texture2D(tC,uv).rgb,vec3(.8))*.86,texture2D(tI,uv).rgb*.82,uIR);` });
  W = water(L, { waveGLSL, uniforms: U }); S.add(dome(L), T, W);
  empire = tower(); S.add(empire); boat = troller(); S.add(boat); makeSpray();
})();
function tower() { // Empire State Building: roof 381 m, tip 443 m, the real setbacks
  const o = new THREE.Group(), m = new THREE.ShaderMaterial({ uniforms: { ...L }, vertexShader: `varying vec3 vP,vN,vL;void main(){vL=position;vN=normalize(mat3(modelMatrix)*normal);vec4 q=modelMatrix*vec4(position,1.);vP=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}`,
    fragmentShader: `varying vec3 vP,vN,vL;uniform float uDen,uT,uAmb;${NOISE}${SKY}void main(){float u=abs(vN.x)>.5?vP.z:vP.x;float d=distance(cameraPosition,vP);float win=smoothstep(.38,.5,abs(fract(u/5.6)-.5))*.55+smoothstep(.3,.5,abs(fract(vP.y/3.9)-.5))*.25;win=mix(.3,win,1./(1.+d/4000.));
     vec3 a=mix(vec3(1.25,1.18,1.06),vec3(.34,.35,.40),win);float lit=step(.80,h21(floor(vec2(u/5.6,vP.y/3.9))+3.));vec3 c=a*(vec3(1.5,.9,.55)*max(dot(vN,uSun),0.)*1.5+vec3(.4,.5,.7)*(.65+.35*vN.y)*uAmb*1.5);c+=vec3(1.,.72,.36)*lit*win*.75;c=haze(c,cameraPosition,vP,uDen);gl_FragColor=vec4(c,1.);}` });
  const b = (w, d, y0, y1) => { const q = new THREE.Mesh(new THREE.BoxGeometry(w, y1 - y0, d), m); q.position.y = (y0 + y1) / 2; o.add(q); };
  b(129, 57, -25, 24); b(96, 50, 24, 84); b(78, 46, 84, 104); b(57, 41, 104, 300); b(48, 34, 300, 320); b(26, 20, 320, 332); b(12, 12, 332, 368); b(8, 8, 368, 381); b(2.6, 2.6, 381, 443); return o;
}
function troller() { // a 12 m wooden salmon troller of the 1950s
  const o = new THREE.Group(), mat = (c, e = 0) => new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { ...L, uCol: { value: new THREE.Vector3(...c) }, uE: { value: e } }, vertexShader: `varying vec3 vP;void main(){vec4 q=modelMatrix*vec4(position,1.);vP=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}`,
    fragmentShader: `varying vec3 vP;uniform vec3 uCol;uniform float uE,uDen,uAmb;${SKY}void main(){vec3 n=normalize(cross(dFdx(vP),dFdy(vP)));vec3 c=uCol*(vec3(1.5,.9,.55)*max(dot(n,uSun),0.)*1.3+vec3(.4,.5,.68)*(.55+.45*n.y)*uAmb*1.4)+uCol*uE;c=haze(c,cameraPosition,vP,uDen);gl_FragColor=vec4(c,1.);}` });
  const N = 28, K = 8, v = [], ix = []; // hull: length along x, bow at +6
  for (let i = 0; i <= N; i++) { const s = i / N, x = -6 + 12.4 * s, beam = 1.85 * Math.pow(Math.sin(Math.PI * Math.min(1, .28 + .72 * s)), .62) * Math.sqrt(Math.max(0, 1 - Math.pow(s, 7))) + .04, sheer = 1.15 + 1.25 * Math.pow(Math.max(0, s - .35) / .65, 2) + .15 * Math.pow(1 - s, 2); for (let k = 0; k <= K; k++) { const a = k / K * Math.PI, c = Math.cos(a), q = Math.sin(a); v.push(x - q * .5 * s * s * 2, sheer - q * (sheer + .9), c * beam * (.55 + .45 * Math.pow(1 - q * .75, .8))); } }
  for (let i = 0; i < N; i++) for (let k = 0; k < K; k++) { const a = i * (K + 1) + k; ix.push(a, a + 1, a + K + 1, a + 1, a + K + 2, a + K + 1); }
  const c0 = v.length / 3; v.push(-6, .5, 0); for (let k = 0; k < K; k++) ix.push(k, c0, k + 1); ix.push(K, c0, 0); // the flat stern
  const h = new THREE.BufferGeometry(); h.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); h.setIndex(ix); o.add(new THREE.Mesh(h, mat([.40, .40, .38])));
  const dk = new THREE.Shape(); for (let i = 0; i <= N; i++) dk.lineTo(v[i * (K + 1) * 3], v[i * (K + 1) * 3 + 2]); for (let i = N; i >= 0; i--) dk.lineTo(v[(i * (K + 1) + K) * 3], v[(i * (K + 1) + K) * 3 + 2]); const dg = new THREE.ShapeGeometry(dk); dg.rotateX(Math.PI / 2); const d = new THREE.Mesh(dg, mat([.17, .13, .09])); d.position.y = 1.0; o.add(d);
  const box = (w, hh, dd, x, y, z, c, e) => { const q = new THREE.Mesh(new THREE.BoxGeometry(w, hh, dd), mat(c, e)); q.position.set(x, y, z); o.add(q); return q; };
  box(2.7, 1.9, 2.0, 1.1, 2.0, 0, [.42, .41, .38]); box(3.0, .14, 2.3, 1.1, 3.02, 0, [.25, .28, .30]);
  for (const z of [-1.01, 1.01]) for (const x of [.4, 1.7]) box(.75, .6, .03, x, 2.35, z, [1, .62, .26], .62); for (const z of [-.5, .5]) for (const x of [-.27, 2.47]) box(.03, .6, .65, x, 2.35, z, [1, .62, .26], .62);
  const pole = (a, b, r) => { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), q = new THREE.Mesh(new THREE.CylinderGeometry(r * .6, r, A.distanceTo(B), 8), mat([.26, .20, .15])); q.position.copy(A).lerp(B, .5); q.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize()); o.add(q); };
  pole([-.7, 1, 0], [-.7, 9.4, 0], .11); for (const s of [-1, 1]) { pole([-.6, 1.4, s * 1.5], [-1.4, 11, s * 3.6], .07); pole([-.7, 9.2, 0], [-1.3, 9.6, s * 3.2], .015); } pole([-.7, 9.3, 0], [6.1, 2.5, 0], .02); pole([-.7, 9.3, 0], [-5.8, 1.4, 0], .02); pole([-.7, 3.2, 0], [-4.8, 3.9, 0], .06);
  return o;
}
function makeSpray() { // drops thrown up by the splash and torn off the wave
  const N = 9000, p = new Float32Array(N * 3), s = new Float32Array(N * 4); let q = 5; const r = () => (q = q * 16807 % 2147483647) / 2147483647; for (let i = 0; i < N * 4; i++) s[i] = r();
  const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.BufferAttribute(p, 3)); G.setAttribute('s', new THREE.BufferAttribute(s, 4));
  sprayU = { ...L, uA: { value: 0 }, uB: { value: new THREE.Vector3() }, uDir: { value: new THREE.Vector3() }, uSpan: { value: new THREE.Vector3() }, uV: { value: 90 }, uSz: { value: 40 }, uAge: { value: 0 }, uDark: { value: 0 } };
  spray = new THREE.Points(G, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: sprayU, vertexShader: `attribute vec4 s;uniform vec3 uB,uDir,uSpan;uniform float uV,uSz,uAge,uT;varying float vA;varying vec3 vP;void main(){float life=2.2+3.*s.w;float a=mod(uAge+s.x*life,life);float born=uAge-a;vec3 q=uB+uSpan*(vec3(s.y+fract(s.w*5.7),s.z+fract(s.y*9.3),fract(s.x*7.3)+fract(s.z*3.9))*.5-.5)*1.5;vec3 v=uDir*uV*(.35+.75*s.w)+vec3(s.z-.5,(s.y-.3)*.6,fract(s.w*9.1)-.5)*uV*.55;q+=v*a;q.y-=4.9*a*a*2.2;vA=(1.-a/life)*smoothstep(0.,.25,a)*step(0.,born+.4);vP=q;vec4 m=viewMatrix*vec4(q,1.);gl_Position=projectionMatrix*m;gl_PointSize=min(260.,uSz*(.35+s.y*s.y*1.6)*(1.+a*.7)*2260./-m.z);}`,
    fragmentShader: `varying float vA;varying vec3 vP;uniform float uA,uAmb,uDen,uDark,uT;${NOISE}${SKY}void main(){vec2 c=gl_PointCoord-.5;float r=length(c)*2.;float a=(1.-smoothstep(.0,1.,r))*(.45+.8*vn(c*7.+vP.xy*.02));vec3 k=mix(vec3(.60,.65,.71)*uAmb*1.35,vec3(.17,.15,.135),uDark);k=haze(k,cameraPosition,vP,uDen);gl_FragColor=vec4(k,a*vA*uA*.30*(.4+vn(vP.xz*.012+vP.y*.02)));}` })); spray.frustumCulled = false; S.add(spray);
}
const proj = (x, y, z) => { const v = new THREE.Vector3(x, y, z).project(cam); return [(v.x + 1) * 540, (1 - v.y) * 960, v.z < 1]; };
// a label that stands on a real point of the map
function pin(x, z, name, sub, a, { h = 130, y0 = 0, side = 1, color = '#fff' } = {}) {
  if (a <= 0) return; const [u, v, ok] = proj(x, y0, z); if (!ok) return; g.font = '500 38px "Barlow Condensed"'; const wd = Math.max(g.measureText(sub || '').width, g.measureText(name).width * 1.5) + 60; if (side > 0 && u + wd > 1040) side = -1; else if (side < 0 && u - wd < 40) side = 1; const tp = v - h * ss(0, 1, a); g.save(); g.globalAlpha = a; g.strokeStyle = color; g.lineWidth = 3; g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 8;
  g.beginPath(); g.arc(u, v, 9, 0, 7); g.fillStyle = color; g.fill(); g.beginPath(); g.moveTo(u, v - 9); g.lineTo(u, tp); g.lineTo(u + side * 26, tp); g.stroke(); g.restore();
  text(g, name, u + side * 38, tp + 16, 56, { w: 700, a, align: side > 0 ? 'left' : 'right', color }); if (sub) text(g, sub, u + side * 38, tp + 60, 38, { w: 500, a, align: side > 0 ? 'left' : 'right' });
}
const word = (l, w) => tl.words.find((x) => x.line === l && x.w.toLowerCase().replace(/\W/g, '').startsWith(w)).t0;
const shake = (t, k) => [Math.sin(t * 41) * k + Math.sin(t * 67 + 1) * k * .6, Math.sin(t * 53 + 2) * k + Math.cos(t * 71) * k * .5];
function view(a, b, u, fov) { const m = a.map((q, i) => lerp(q, b[i], u)); cam.position.set(m[0], m[1], m[2]); cam.fov = fov; cam.updateProjectionMatrix(); cam.up.set(0, 1, 0); cam.lookAt(m[3], m[4], m[5]); }
const EDRIE = P2(392, 742), BADGER = P2(262, 716), SUN = P2(268, 742);
const tale = (k) => P2(...k);
window.renderFrame = async (t) => {
  const l = tl.lines, q0 = word(2, 'forty') - .15;
  // [start, shot]: a new picture at least every four seconds
  const shots = [[0, 'hook'], [l[1][0] - .1, 'calm'], [l[2][0] - .15, 'bay'], [word(2, 'earthquake') - .1, 'quake'], [l[3][0] - .12, 'runup'], [l[4][0] - .12, 'wave'], [l[5][0] - .1, 'ride'], [l[6][0] - .12, 'spit'], [l[7][0] - .12, 'third'], [l[8][0] - .12, 'space']];
  const n0 = shots.findLastIndex((c) => t >= c[0]), i = shots[n0][1], a = shots[n0][0], b = shots[n0 + 1]?.[0] ?? tl.duration, u = (t - a) / (b - a);
  L.uT.value = t; const V = (k, v) => (U[k].value = v); V('uFront', -1); V('uAmp', 0); V('uRun', -100); V('uScar', 0); V('uSlab', 0); V('uCalm', 1); V('uLineA', 0); V('uRaw', 0); W.visible = true; L.uDen.value = 1 / 21000; L.uAmb.value = .55; empire.visible = boat.visible = spray.visible = false; const over = [];
  const E = P2(712, 498), hook = (k, run, ln) => { // the slope, the line, and the building at the same scale
    const c = P2(776, 556), q = P2(700, 478); view([c[0], 520, c[1], q[0], 225, q[1]], [c[0] - 150, 560, c[1] - 60, q[0] - 10, 235, q[1]], k, 47); empire.visible = true; empire.position.set(E[0], 0, E[1]); empire.rotation.y = .5; V('uRun', run); V('uScar', 1); V('uLineA', ln); L.uDen.value = 1 / 30000; };
  if (i === 'hook') {
    const k = 0, h = k ? 40 : lerp(330, RUN, ss(0, 2.2, t)); hook(k ? .2 + .5 * u : u, k ? -100 : h, 1);
    if (!k) { spray.visible = true; sprayU.uA.value = 1; sprayU.uDark.value = 0; sprayU.uB.value.set(...[P2(692, 474)[0], h * .8, P2(692, 474)[1]]); sprayU.uSpan.value.set(620, 200, 1100); sprayU.uDir.value.set(-.25, .9, .1); sprayU.uV.value = 60; sprayU.uSz.value = 13; sprayU.uAge.value = t + 6; }
    over.push(() => { const p = proj(E[0], 443, E[1]), r = proj(...[P2(664, 470)[0], RUN, P2(664, 470)[1]]);
      head(g, 'Lituya Bay, Alaska, 1958', 'Water reached\n1,720 feet', 1, { y: 330, size: 138 });
      text(g, 'Empire State Building', p[0] + 24, p[1] + 34, 46, { w: 600 }); text(g, '1,454 ft to the tip', p[0] + 24, p[1] + 80, 40, { w: 500 }); text(g, '1,720 ft', 1000, r[1] - 22, 52, { w: 700, align: 'right', color: '#ffc45c' }); });
  } else if (i === 'bay') { // fly in from the ocean, over the mouth of the bay
    const c = P2(90, 830), c2 = P2(205, 800), q = P2(560, 600), q2 = P2(520, 640); view([c[0], 2500, c[1], q[0], 100, q[1]], [c2[0], 1150, c2[1], q2[0], 60, q2[1]], ss(-.1, 1.1, u) * .75, 50);
    const an = word(2, 'anchored'); over.push(() => { head(g, 'Alaska, 9 July 1958', 'Lituya Bay', ss(a, a + .3, t), { y: 300 }); pin(...EDRIE, 'Your boat', '', ss(an, an + .4, t), { h: 170, side: -1 }); });
  } else if (i === 'quake') { // the wall that failed
    const c = P2(664, 548), c2 = P2(690, 540), q = P2(790, 440); view([c[0], 420, c[1], q[0], 470, q[1]], [c2[0], 330, c2[1], q[0], 400, q[1]], ss(0, 1, u), 48); const eq = word(2, 'earthquake'), f = word(2, 'forty'), d = word(2, 'drop'), th = 1e9;
    const k = (ss(eq - .05, eq + .3, t) * (1 - ss(f, f + 1.2, t)) + ss(d, d + .3, t) * .8) * 5; const s = shake(t, k); cam.rotateX(s[0] * .0009); cam.rotateY(s[1] * .0009); V('uSlab', ss(f - .2, f + .4, t)); 
    if (t > d) { spray.visible = true; const w = P2(772, 444); sprayU.uA.value = 1.5; sprayU.uDark.value = 1; sprayU.uB.value.set(w[0], lerp(620, 160, ss(d, b, t)), w[1]); sprayU.uSpan.value.set(420, 420, 700); sprayU.uDir.value.set(-.75, -.45, .15); sprayU.uV.value = 55; sprayU.uSz.value = 17; sprayU.uAge.value = t - d; }
    over.push(() => { if (t < f - .2) head(g, 'Fairweather Fault', 'Magnitude 7.8', ss(eq, eq + .3, t)); else if (t < th - .1) head(g, 'Rock that fell, from 3,000 feet up', '40 million\ncubic yards', ss(f - .2, f + .2, t), { size: 138 }); else head(g, 'Rock that fell into the inlet', 'From 3,000 feet', ss(th - .1, th + .3, t), { size: 138 });
      const top = P2(806, 428), y = P.elev(...top); pin(...top, '3,000 ft', ' ', ss(f + .5, f + .9, t), { h: 60, y0: y, side: -1, color: '#ffb84a' }); });
  } else if (i === 'runup') { // the run-up, measured against the real slope
    const sp = word(3, 'splash'), one = word(3, 'one'), c = P2(812, 512), c2 = P2(790, 520), q = P2(684, 468); const h = lerp(0, RUN, 1 - Math.pow(1 - clamp((t - sp + .1) / (one + .75 - sp)), 1.7)); view([c[0], 260, c[1], q[0], 190, q[1]], [c2[0], 460, c2[1], q[0], 330, q[1]], ss(0, 1, u), 46); V('uRun', h); V('uScar', ss(one, one + 1, t) * 0); const s = shake(t, 3 * (1 - u)); cam.rotateX(s[0] * .0007); cam.rotateY(s[1] * .0007); V('uLineA', ss(one, one + .6, t));
    spray.visible = true; const w = P2(694, 474); sprayU.uA.value = 1.25; sprayU.uDark.value = 0; sprayU.uB.value.set(w[0] - h * .5, h * .72 + 20, w[1]); sprayU.uSpan.value.set(480, 60 + h * .5, 900); sprayU.uDir.value.set(-.35, .9, 0); sprayU.uV.value = 74; sprayU.uSz.value = 15; sprayU.uAge.value = t - sp + 1.2;
    over.push(() => head(g, 'Height reached by the water', `${(Math.round(h * FT / 10) * 10).toLocaleString('en-US')} feet`, ss(sp - .1, sp + .2, t)));
  } else if (i === 'calm' || i === 'wave' || i === 'ride') { // at the boat: the wall of water arrives
    boat.visible = true; const calm = i === 'calm', ride = i === 'ride', sn = word(4, 'snaps') - .25, ri = word(5, 'rode'), a4 = l[4][0] - .12, o = EDRIE, dir = [S0[0] - o[0], S0[1] - o[1]], D = Math.hypot(...dir), n = [dir[0] / D, dir[1] / D], sd = [-n[1], n[0]];
    const x = calm ? lerp(-560, -440, u) : t < sn ? lerp(-330, 8, Math.pow(clamp((t - a4) / (sn - a4)), .9)) : 8 + (t - sn) * (ride ? 50 : 62); V('uFront', D + x); V('uAmp', 21); V('uCalm', 1.7); L.uDen.value = 1 / 15000; L.uAmb.value = .5; const e = Math.max(0, x), bodyAt = (q) => 21 * (q < 0 ? Math.exp(-q * q / 3600) : Math.exp(-q / 900) * (.75 + .25 * Math.cos(q / 110))), y = bodyAt(x); const slope = x < 0 ? Math.exp(-x * x / 3600) : Math.exp(-x / 26);
    boat.position.set(o[0], y + (ride ? .35 : 0) + Math.sin(t * 1.7) * .25, o[1]); boat.rotation.set(0, 0, 0); boat.rotation.order = 'YZX'; boat.rotation.y = Math.atan2(-n[1], n[0]) + .55; boat.rotation.z = slope * .42 + Math.sin(t * 1.9) * .035; boat.rotation.x = Math.sin(t * 1.3) * .07 + slope * .16;
    const bk = lerp(31, 38, u), hgt = 4.4 + Math.max(bodyAt(x - bk), y * .42) + 1.6 * ss(sn, sn + .8, t); view([o[0] - n[0] * bk + sd[0] * 3, hgt, o[1] - n[1] * bk + sd[1] * 3, o[0] + n[0] * 60, hgt + (calm ? 1 : lerp(2.5, -1.5, ss(sn, sn + .7, t))), o[1] + n[1] * 60], [0, 0, 0, 0, 0, 0], 0, 45);
    if (ride) { const y0 = Math.max(y, bodyAt(x + 20)) + 3.2, k = lerp(.2, .75, u), cx = Math.cos(k), sx = Math.sin(k), px = n[0] * cx + sd[0] * sx, pz = n[1] * cx + sd[1] * sx; view([o[0] + px * 33, y0 + 2.4, o[1] + pz * 33, o[0] - px * 6, y0 - 1.2, o[1] - pz * 6], [0, 0, 0, 0, 0, 0], 0, 45); }
    over.push(() => { if (calm) head(g, 'Eyewitness estimate', '50 to 75 feet high', 1, { size: 118 }); else if (!ride) head(g, t < sn ? 'Eyewitness estimate' : 'Lifted by the wave', t < sn ? '50 to 75 feet high' : 'Anchor chain snaps', t < sn ? 1 : ss(sn, sn + .2, t), { size: 118 }); else head(g, 'Howard Ulrich and his son, 7', t < ri ? 'The Edrie, 1958' : 'Both survived', t < ri ? ss(a, a + .25, t) : ss(ri, ri + .25, t), { size: 128 }); });
  } else if (i === 'spit') { // the spit at the mouth of the bay
    const ca = word(6, 'carried'), se = word(6, 'land') - .2, c = P2(118, 806), c2 = P2(124, 800), q = P2(262, 702); view([c[0], 1150, c[1], q[0], 0, q[1]], [c2[0], 980, c2[1], q[0], 0, q[1]], u, 44); L.uDen.value = 1 / 17000; L.uAmb.value = .75; const D = Math.hypot(S0[0] - BADGER[0], S0[1] - BADGER[1]); V('uFront', D + lerp(-900, 1300, clamp((t - a) / (se + .5 - a)))); V('uAmp', 24);
    const k = ss(ca, se + .4, t), e = P2(212, 742), p = [lerp(BADGER[0], e[0], k), lerp(BADGER[1], e[1], k)];
    over.push(() => { head(g, 'Second boat, the Badger', 'Over the spit', ss(ca - .1, ca + .3, t), { size: 138 }); g.save(); g.strokeStyle = '#ffb84a'; g.lineWidth = 6; g.setLineDash([16, 12]); g.beginPath(); for (let m = 0; m <= 30; m++) { const j = k * m / 30, z = proj(lerp(BADGER[0], e[0], j), 26, lerp(BADGER[1], e[1], j)); m ? g.lineTo(z[0], z[1]) : g.moveTo(z[0], z[1]); } g.stroke(); g.restore(); pin(...p, 'Badger', 'A couple on board', ss(a, a + .4, t), { h: 150, y0: 26 }); });
  } else if (i === 'third') { // the third boat
    const ne = word(7, 'never'), c = P2(120, 850), c2 = P2(96, 868), q = P2(290, 730); view([c[0], 700, c[1], q[0], 0, q[1]], [c2[0], 860, c2[1], q[0], 0, q[1]], u, 44); L.uAmb.value = lerp(.7, .4, ss(a, b, t)); V('uCalm', 1.2);
    over.push(() => { head(g, 'Third boat, the Sunmore', t < ne ? 'Two aboard' : 'Never seen again', ss(a + .1, a + .5, t)); pin(...SUN, 'Sunmore', '', 1 - ss(ne, ne + .9, t), { h: 150 }); });
  }
  if (i === 'space') { // straight down on the satellite picture; the light band along the shore is the younger forest
    const c = P2(628, 548); V('uRaw', 1); W.visible = false; cam.position.set(c[0], lerp(10400, 8600, u), c[1] + 10); cam.up.set(.42, 0, -.9).normalize(); cam.fov = 44; cam.updateProjectionMatrix(); cam.lookAt(c[0], 0, c[1]); L.uDen.value = 1 / 90000; L.uAmb.value = 1.15;
    const k = word(8, 'you'), on = ss(k - .25, k + .35, t); V('uIR', on);
    over.push(() => { head(g, on < .5 ? 'Satellite image, July 2023' : 'Same image in infrared', 'The scar today', 1, { size: 138 }); pin(...P2(674, 478), 'Bright red:', 'forest that grew back', ss(k + .3, k + .7, t), { h: 40, y0: 250, side: -1 }); }); }
  W.material.uniforms.uC.value.set(cam.position.x, cam.position.z);
  R.render(S, cam); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = 'contrast(1.06) saturate(1.0) brightness(1.5)'; g.drawImage(R.domElement, 0, 0); g.filter = 'none'; film(g, t); over.forEach((f) => f()); if (!location.hash) captions(g, tl.caps, t); credit(g, 'Real terrain: USGS heights, Copernicus Sentinel-2 image (2023). Water is a reconstruction.');
};
