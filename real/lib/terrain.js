// A real place in 3D: measured heights + satellite picture, dusk light, haze, living water. Units are metres; x = east, z = south.
import * as THREE from 'three';
const NOISE = `
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}`;
const SKY = `
uniform vec3 uSun,uHaze,uZen,uGlow;
vec3 sky(vec3 d){float y=max(d.y,0.);vec3 c=mix(uHaze,uZen,pow(min(y*1.7,1.),.55));float s=max(dot(normalize(d),uSun),0.);c+=uGlow*(pow(s,6.)*.5+pow(s,60.)*.7)*(1.-.6*y);
 return c;}
vec3 haze(vec3 c,vec3 cam,vec3 p,float den){vec3 v=p-cam;float d=length(v);v/=d;float f=1.-exp(-pow(d*den,1.25));f*=exp(-max(0.,p.y)/2600.);vec3 h=sky(vec3(v.x,max(v.y,0.)*.4,v.z));return mix(c,h,clamp(f,0.,.97));}`;
export async function place({ dem, tex, W, H, zmin = -30, zspan = 3500 }) {
  const img = await createImageBitmap(await (await fetch(dem)).blob(), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' });
  const nx = img.width, nz = img.height, c = new OffscreenCanvas(nx, nz).getContext('2d', { willReadFrequently: true }); c.drawImage(img, 0, 0); const px = c.getImageData(0, 0, nx, nz).data;
  const E = new Float32Array(nx * nz), M = new Float32Array(nx * nz); for (let i = 0; i < E.length; i++) { E[i] = (px[i * 4] * 256 + px[i * 4 + 1]) / 65535 * zspan + zmin; M[i] = px[i * 4 + 2] / 255; }
  const sx = W / nx, sz = H / nz;
  const elev = (x, z) => { const u = Math.min(nx - 1.001, Math.max(0, (x + W / 2) / sx - .5)), v = Math.min(nz - 1.001, Math.max(0, (z + H / 2) / sz - .5)), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * nx + i; return (E[k] * (1 - a) + E[k + 1] * a) * (1 - b) + (E[k + nx] * (1 - a) + E[k + nx + 1] * a) * b; };
  const pos = new Float32Array(nx * nz * 3), idx = new Uint32Array((nx - 1) * (nz - 1) * 6), nrm = new Uint8Array(nx * nz * 4); let q = 0;
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) {
    const k = j * nx + i; pos[k * 3] = (i + .5) * sx - W / 2; pos[k * 3 + 1] = E[k]; pos[k * 3 + 2] = (j + .5) * sz - H / 2;
    const g = (a, b) => E[Math.min(nz - 1, Math.max(0, j + b)) * nx + Math.min(nx - 1, Math.max(0, i + a))]; const X = (g(-1, 0) - g(1, 0)) / (2 * sx), Z = (g(0, -1) - g(0, 1)) / (2 * sz), l = Math.hypot(X, 1, Z);
    nrm[k * 4] = (X / l * .5 + .5) * 255; nrm[k * 4 + 1] = (1 / l * .5 + .5) * 255; nrm[k * 4 + 2] = (Z / l * .5 + .5) * 255; nrm[k * 4 + 3] = M[k] * 255;
    if (i < nx - 1 && j < nz - 1) { idx[q++] = k; idx[q++] = k + nx; idx[q++] = k + 1; idx[q++] = k + 1; idx[q++] = k + nx; idx[q++] = k + nx + 1; }
  }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setIndex(new THREE.BufferAttribute(idx, 1));
  const nT = new THREE.DataTexture(nrm, nx, nz); nT.magFilter = THREE.LinearFilter; nT.minFilter = THREE.LinearMipmapLinearFilter; nT.generateMipmaps = true; nT.needsUpdate = true;
  const tT = await new THREE.TextureLoader().loadAsync(tex); tT.flipY = false; tT.anisotropy = 8; tT.minFilter = THREE.LinearMipmapLinearFilter; tT.generateMipmaps = true; tT.colorSpace = THREE.NoColorSpace;
  return { geo, nT, tT, elev, W, H };
}
export function look(o = {}) { // light of the hour
  const v = (a) => new THREE.Vector3(...a);
  return { uSun: { value: v(o.sun || [-.86, .13, -.5]).normalize() }, uHaze: { value: v(o.haze || [.50, .47, .50]) }, uZen: { value: v(o.zen || [.075, .13, .25]) }, uGlow: { value: v(o.glow || [.62, .33, .13]) }, uDen: { value: o.den || 1 / 21000 }, uT: { value: 0 }, uAmb: { value: o.amb || .55 } };
}
export function land(P, L, extra = {}) {
  const u = { ...L, tC: { value: P.tT }, tN: { value: P.nT }, uSize: { value: new THREE.Vector2(P.W, P.H) }, ...(extra.uniforms || {}) };
  return new THREE.Mesh(P.geo, new THREE.ShaderMaterial({ uniforms: u, vertexShader: `varying vec3 vP;void main(){vP=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,
    fragmentShader: `varying vec3 vP;uniform sampler2D tC,tN;uniform vec2 uSize;uniform float uDen,uT,uAmb;${extra.head || ''}${NOISE}${SKY}
    void main(){vec2 uv=vP.xz/uSize+.5;vec4 nm=texture2D(tN,uv);vec3 n=normalize(nm.xyz*2.-1.);vec3 a=pow(texture2D(tC,uv).rgb,vec3(1.7));float d=distance(cameraPosition,vP);
     float lum=dot(a,vec3(.3,.6,.1));float green=smoothstep(.0,.05,a.g-max(a.r,a.b)*.93)*(1.-smoothstep(.25,.5,lum));float snow=smoothstep(.42,.8,lum);
     float near=1.-smoothstep(2500.,9000.,d);
     // detail below the 10 m picture: tree crowns on green ground, broken rock on steep ground
     float t1=vn(vP.xz/9.),t2=vn(vP.xz/4.1+7.),r1=fbm(vec2(vP.x+vP.z,vP.y*2.4)/38.);
     a*=mix(1.,.45+1.05*t1*(.55+.9*t2),green*near*.85);a*=mix(1.,.6+.8*r1,(1.-green)*(1.-snow)*near*.8);
     vec2 e=vec2(vn(vP.xz/9.+vec2(.35,0.))-t1,vn(vP.xz/9.+vec2(0.,.35))-t1);n=normalize(n-vec3(e.x,0.,e.y)*near*(green*1.5+.5));
     a=mix(a,vec3(.62,.66,.74)*(.8+.2*lum),snow);
     ${extra.albedo || ''}
     float s=max(dot(n,uSun),0.);float sk=.5+.5*n.y;vec3 li=vec3(1.55,.92,.55)*s*1.5+vec3(.36,.47,.68)*sk*uAmb*1.9+vec3(.2,.16,.16)*.35;
     vec3 c=a*li*1.35;${extra.emit || ''}
     c=haze(c,cameraPosition,vP,uDen);${extra.raw || ''}gl_FragColor=vec4(c,1.);}` }));
}
// water: a polar sheet that follows the camera, fine near it and coarse far away. waveGLSL supplies float swell(vec2 p) (metres) and float foam(vec2 p)
export function water(L, { waveGLSL, uniforms = {} }) {
  const R = 420, A = 420, p = new Float32Array(R * A * 3), ix = []; for (let r = 0; r < R; r++) { const d = 1.5 * Math.pow(26000 / 1.5, r / (R - 1)); for (let k = 0; k < A; k++) { const a = k / (A - 1) * Math.PI * 2, i = (r * A + k) * 3; p[i] = Math.cos(a) * d; p[i + 2] = Math.sin(a) * d; if (r && k) { const q = r * A + k; ix.push(q, q - 1, q - A, q - 1, q - A - 1, q - A); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setIndex(ix);
  const u = { ...L, uC: { value: new THREE.Vector2() }, ...uniforms };
  const COMMON = `uniform float uT;${NOISE}${waveGLSL}`;
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: u, vertexShader: `uniform vec2 uC;varying vec3 vP;${COMMON}
    void main(){vec3 q=position;q.xz+=uC;q.y=swell(q.xz);vP=q;gl_Position=projectionMatrix*viewMatrix*vec4(q,1.);}`,
    fragmentShader: `varying vec3 vP;uniform float uDen,uAmb;${COMMON}${SKY}
    float rip(vec2 p){return fbm(p/23.+uT*vec2(.09,.05))*2.2+fbm(p/6.3-uT*vec2(.16,-.1))*.62+vn(p/1.5+uT*.7)*.10;}
    void main(){float d=distance(cameraPosition,vP);float e=max(.35,d*.0016);float h=rip(vP.xz);float k=1./(1.+d/900.);
     vec3 n=normalize(vec3((h-rip(vP.xz+vec2(e,0.)))/e*k,1.,(h-rip(vP.xz+vec2(0.,e)))/e*k));
     float e2=max(2.,d*.004);float s0=swell(vP.xz);vec3 n2=normalize(vec3((s0-swell(vP.xz+vec2(e2,0.)))/e2,1.,(s0-swell(vP.xz+vec2(0.,e2)))/e2));n=normalize(n+n2-vec3(0.,1.,0.));
     vec3 v=normalize(cameraPosition-vP);float fr=.03+.97*pow(1.-max(dot(n,v),0.),5.);vec3 r=reflect(-v,n);r.y=abs(r.y);
     vec3 c=mix(vec3(.022,.060,.072)*(1.+uAmb),sky(r)*.86,fr);c+=vec3(.02,.07,.07)*clamp(n2.x*n2.x+n2.z*n2.z,0.,1.);
     float crest=smoothstep(.12,.5,abs(n2.x)+abs(n2.z));c=mix(c,vec3(.10,.17,.18)*(.7+uAmb),crest*.55);float f=foam(vP.xz);float tx=fbm(vP.xz/7.+uT*.25)*.65+fbm(vP.xz/2.1)*.45;f=smoothstep(.62-f*.75,.86-f*.45,tx)*step(.01,f);
     c=mix(c,vec3(.62,.66,.70)*(uAmb*1.05+.25*max(dot(n,uSun),0.)),clamp(f,0.,1.)*.93);
     c=haze(c,cameraPosition,vP,uDen);gl_FragColor=vec4(c,1.);}` })); m.frustumCulled = false;
  return m;
}
export function dome(L) {
  const m = new THREE.Mesh(new THREE.SphereGeometry(60000, 48, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: { ...L }, vertexShader: `varying vec3 vD;void main(){vD=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);}`,
    fragmentShader: `varying vec3 vD;uniform float uT;${NOISE}${SKY}void main(){vec3 d=normalize(vD);vec3 c=sky(d);if(d.y>0.){vec2 p=d.xz/(d.y+.16);float f=fbm(p*vec2(1.1,2.6)+uT*.004);f=smoothstep(.47,.8,f)*smoothstep(0.,.1,d.y);float s=max(dot(d,uSun),0.);c=mix(c,uHaze*.62+uGlow*(.25+pow(s,3.)*1.),f*.6);}gl_FragColor=vec4(c,1.);}` })); m.frustumCulled = false; m.renderOrder = -1; return m;
}
export { THREE, NOISE, SKY };
