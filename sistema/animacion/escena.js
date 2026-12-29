// "La semilla": una sola línea continua y un triángulo verde. 12 s, loop perfecto, sin texto. draw(t) es determinista.
const W=1080,H=1920,CX=540,CY=900,DUR=12, INK='#0B0B0C',CREAM='#F2ECDD',GREEN='#22C55E',TAU=Math.PI*2;
const P_DARK={bg:INK,fg:CREAM,mid:'#2A2A2C',soft:'#6F6C66'}, P_LIGHT={bg:CREAM,fg:INK,mid:'#DCD4C0',soft:'#8A867C'};
const cv=document.getElementById('c'),X=cv.getContext('2d'),sc=document.createElement('canvas');sc.width=W;sc.height=H;const S=sc.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,p)=>a+(b-a)*p,pr=(t,a,b)=>cl((t-a)/(b-a));
const io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,out=p=>1-Math.pow(1-p,3),inn=p=>p*p*p,lin=p=>p,quadO=p=>1-(1-p)*(1-p),quadI=p=>p*p;
const expo=p=>p<=0?0:p>=1?1:p<.5?Math.pow(2,20*p-10)/2:(2-Math.pow(2,-20*p+10))/2;
const back=p=>{p=cl(p);return 1+2.7*Math.pow(p-1,3)+1.7*Math.pow(p-1,2)};
const spring=(t,f=3,d=6)=>t<0?0:Math.exp(-d*t)*Math.sin(TAU*f*t);
function kf(t,k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0])return lerp(k[i-1][1],k[i][1],(k[i][2]||io)(pr(t,k[i-1][0],k[i][0])));return k[k.length-1][1]}

// ---------- la línea: cada forma es (ángulo por punto, largo, centro); transformar = doblar la línea, no estirarla ----------
const N=480,KS=1.08;
function resample(p){const s=[0];for(let i=1;i<p.length;i++)s.push(s[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));const L=s[s.length-1],o=[];let j=0;
  for(let i=0;i<=N;i++){const u=L*i/N;while(j<p.length-2&&s[j+1]<u)j++;const q=(u-s[j])/(s[j+1]-s[j]||1);o.push([lerp(p[j][0],p[j+1][0],q),lerp(p[j][1],p[j+1][1],q)])}return o}
function shape(p){p=resample(p);const th=[];let L=0;for(let i=0;i<N;i++){const dx=p[i+1][0]-p[i][0],dy=p[i+1][1]-p[i][1];L+=Math.hypot(dx,dy);let a=Math.atan2(dy,dx);if(i)a+=TAU*Math.round((th[i-1]-a)/TAU);th.push(a)}
  const k=TAU*Math.round((th[0]+th[N-1])/2/TAU);const c=[0,0];p.forEach(q=>{c[0]+=q[0]/(N+1);c[1]+=q[1]/(N+1)});return{th:th.map(a=>a-k),L,c}}
function rrect(cx,cy,w,h,r){const p=[],x0=cx-w/2,x1=cx+w/2,y0=cy-h/2,y1=cy+h/2;p.push([cx,y0]);
  const c=(x,y,a)=>{for(let i=0;i<=24;i++){const q=a-Math.PI/2*i/24;p.push([x+r*Math.cos(q),y+r*Math.sin(q)])}};
  c(x0+r,y0+r,-Math.PI/2);c(x0+r,y1-r,Math.PI);c(x1-r,y1-r,Math.PI/2);c(x1-r,y0+r,0);p.push([cx,y0]);return p}
function dbl(cx,cy,r){const p=[];for(let i=0;i<=960;i++){const a=Math.PI/2-2*TAU*i/960;p.push([cx+r*Math.cos(a),cy+r*Math.sin(a)])}return p}
const LY=1240;
let K=CURVA.nudo.slice(0,-1).reverse();
{let b=0,m=1e9;K.forEach((q,i)=>{const d=Math.hypot(q[0]-173,q[1]+149);if(d<m){m=d;b=i}});K=K.slice(b).concat(K.slice(0,b));K.push(K[0]);K=K.map(q=>[CX+q[0]*KS,CY+q[1]*KS])}
const SH={line:shape([[CX-1000,LY],[CX+1000,LY]]),web:shape(rrect(CX,CY,860,960,52)),vid:shape(rrect(CX,860,620,940,56)),ring:shape(dbl(CX,CY,190)),nudo:shape(K)};
function mix(A,B,p){const o=[[0,0]],L=Math.exp(lerp(Math.log(A.L),Math.log(B.L),p))/N;let x=0,y=0,mx=0,my=0;
  for(let i=0;i<N;i++){const a=lerp(A.th[i],B.th[i],p);x+=L*Math.cos(a);y+=L*Math.sin(a);o.push([x,y]);mx+=x;my+=y}
  mx/=N+1;my/=N+1;const cx=lerp(A.c[0],B.c[0],p),cy=lerp(A.c[1],B.c[1],p);return o.map(q=>[q[0]-mx+cx,q[1]-my+cy])}
function cross(p,step=1){const r=[];const n=p.length-1;for(let i=0;i<n;i+=step)for(let j=i+12;j<n;j+=step){if(i<6&&j>n-7)continue;const a=p[i],b=p[Math.min(n,i+step)],c=p[j],d=p[Math.min(n,j+step)];
  if(Math.max(a[0],b[0])<Math.min(c[0],d[0])||Math.max(c[0],d[0])<Math.min(a[0],b[0])||Math.max(a[1],b[1])<Math.min(c[1],d[1])||Math.max(c[1],d[1])<Math.min(a[1],b[1]))continue;
  const D=(b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0]);if(!D)continue;const u=((c[0]-a[0])*(d[1]-c[1])-(c[1]-a[1])*(d[0]-c[0]))/D,v=((c[0]-a[0])*(b[1]-a[1])-(c[1]-a[1])*(b[0]-a[0]))/D;
  if(u>=0&&u<1&&v>=0&&v<1)r.push([i+u*step,j+v*step])}return r}
// arriba/abajo alternado, como en el logo: el cruce más cercano al inicio va por abajo
const CR=[];cross(K.slice()).forEach(c=>CR.push(...c));
if(CR.length<6){/* el cruce en la unión cae justo en el punto 0 */const all=[];for(let j=30;j<N-30;j++)all.push([Math.hypot(K[j][0]-K[0][0],K[j][1]-K[0][1]),j]);all.sort((a,b)=>a[0]-b[0]);CR.push(0,all[0][1])}
CR.sort((a,b)=>a-b);const near0=CR[0]<N-CR[5]?0:5;
function depth(i){let b=0,m=1e9;CR.forEach((c,k)=>{const d=Math.min(Math.abs(c-i),N-Math.abs(c-i));if(d<m){m=d;b=k}});return((b-near0)%2+2)%2}
function linePts(t){
  let p;
  if(t<1.62)p=mix(SH.line,SH.line,0);
  else if(t<3.7)p=mix(SH.line,SH.web,expo(pr(t,1.6,2.35)));
  else if(t<5.9)p=mix(SH.web,SH.vid,io(pr(t,3.7,4.15)));
  else if(t<8.3)p=mix(SH.vid,SH.ring,io(pr(t,5.88,6.4)));
  else if(t<11.1)p=mix(SH.ring,SH.nudo,io(pr(t,8.3,9.6)));
  else p=mix(SH.nudo,SH.line,io(pr(t,11.08,11.9)));
  // cuerda: se hunde y vibra con cada rebote
  if(t<2.2){const f=1-pr(t,1.65,2.1);for(const[h,A]of[[.5,105],[1,125],[1.5,185]]){const d=t-h;if(d<0)continue;const w=lerp(210,420,cl(d/.2)),k=Math.exp(-5.2*d)*Math.sin(TAU*4.5*d)*A*f/.75;p.forEach(q=>{const x=(q[0]-CX)/w;q[1]+=k*Math.exp(-Math.abs(x)*Math.sqrt(Math.abs(x)+.02))})}}
  // golpes elásticos
  let s=1,cy=CY;
  if(t>3.5&&t<5.8){s=1-.05*spring(t-3.5,3,7)-.05*spring(t-4.5,3,7);cy=880}
  if(t>=6.4&&t<8.3)s=1+.13*(spring(t-6.5,2.5,7)+spring(t-7,2.5,7)+1.5*spring(t-7.5,2.5,6))-.25*inn(pr(t,8,8.3));
  if(t>=8.3&&t<9.6)s=lerp(.75,1,out(pr(t,8.3,8.9)));
  if(t>=10)s=1+(.16*spring(t-10,2.6,5.5)+.05*spring(t-10.5,2.5,7)+.05*spring(t-11,2.5,9))*(1-pr(t,11.3,11.8));
  if(s!==1)p=p.map(q=>[CX+(q[0]-CX)*s,cy+(q[1]-cy)*s]);
  if(t>=8.3&&t<9.6){const a=-TAU*(1-out(pr(t,8.3,9.6)));const c=Math.cos(a),n=Math.sin(a);p=p.map(q=>{const x=q[0]-CX,y=q[1]-CY;return[CX+x*c-y*n,CY+x*n+y*c]})}
  return p}
const KW=CURVA.ancho*KS,lineW=t=>kf(t,[[1.6,26],[2.3,20],[5.85,20],[6.4,26],[8.4,26],[9.6,KW],[11.05,KW],[11.75,26]]);
function path(c,p,a=0,b=p.length-1,close){c.beginPath();const g=i=>p[((i%N)+N)%N];for(let i=a;i<=b;i++){const q=(a<0||b>N)?g(i):p[i];i===a?c.moveTo(...q):c.lineTo(...q)}if(close)c.closePath()}
let lp,lt=-1;
function strand(t,col){
  if(lt!==t){lp=linePts(t);lt=t}
  const p=lp,w=lineW(t),n=N,closed=Math.hypot(p[0][0]-p[n][0],p[0][1]-p[n][1])<3;
  S.clearRect(0,0,W,H);S.lineJoin='round';S.lineCap=closed?'butt':'round';S.strokeStyle=col;S.lineWidth=w;path(S,p,0,n,closed);S.stroke();
  const g=kf(t,[[8.6,0],[9.4,1],[11.1,1],[11.32,0]]);
  if(g>0){S.lineCap='butt';let cs=cross(p);if(closed&&cs.length<3)cs.push([CR[near0],CR.find((c,k)=>k!==near0&&Math.hypot(p[Math.round(c)%N][0]-p[Math.round(CR[near0])%N][0],p[Math.round(c)%N][1]-p[Math.round(CR[near0])%N][1])<20*KS)||0]);
    const ds=mix.len=(()=>{let L=0;for(let i=0;i<n;i++)L+=Math.hypot(p[i+1][0]-p[i][0],p[i+1][1]-p[i][1]);return L/n})();
    for(const[i,j]of cs){const o=Math.round(depth(i)>=depth(j)?i:j),h=Math.round(w*1.18/ds);let a=o-h,b=o+h;if(!closed){a=Math.max(0,a);b=Math.min(n,b)}
      S.globalCompositeOperation='destination-out';S.lineWidth=w+2*31*KS*g*(w/KW);path(S,p,a,b);S.stroke();S.globalCompositeOperation='source-over';S.lineWidth=w;
      let a2=a-3,b2=b+3;if(!closed){a2=Math.max(0,a2);b2=Math.min(n,b2)}path(S,p,a2,b2);S.stroke()}}
  X.drawImage(sc,0,0)}

// ---------- la semilla ----------
const D2=Math.PI/180,SDP=new Path2D('M-76 -40Q0 -46 76 -40Q42 24 0 81Q-42 24 -76 -40Z'); // semilla redibujada limpia (la vectorizada tiembla en grande)
function seed(t){
  let x=CX,y,s=1.5,r=0,sq=0;const tip=92*1.5,flo=LY-13-tip;
  const air=(a,b,top)=>{const p=pr(t,a,b);return flo-(flo-top)*4*p*(1-p)};
  const sink=(h,A)=>Math.exp(-5.2*(t-h))*Math.sin(TAU*4.5*(t-h))*A/.75;
  if(t<.5){y=lerp(620,flo,quadI(pr(t,0,.5)));sq=-.12*quadI(pr(t,0,.5))}
  else if(t<.611){y=flo+sink(.5,105);sq=.3*Math.sin(Math.PI*pr(t,.5,.611))}
  else if(t<1){y=air(.611,1,790);r=120*io(pr(t,.6,.98))}
  else if(t<1.111){y=flo+sink(1,125);sq=.34*Math.sin(Math.PI*pr(t,1,1.111));r=120}
  else if(t<1.5){y=air(1.111,1.5,700);r=120+240*io(pr(t,1.11,1.48))}
  else if(t<1.611){y=flo+sink(1.5,185);sq=.42*Math.sin(Math.PI*pr(t,1.5,1.611));r=360}
  else if(t<3.7){ // sale disparada y se vuelve cursor
    x=kf(t,[[1.611,CX],[2.4,690,io],[2.55,690],[2.9,330],[3.05,330],[3.42,575]]);
    y=kf(t,[[1.611,flo],[2.0,560,quadO],[2.4,740,io],[2.55,740],[2.9,985],[3.05,985],[3.42,1262]]);
    s=kf(t,[[1.7,1.5],[2.35,.72]]);r=kf(t,[[1.65,360],[2.4,495]]);s*=1-.25*Math.sin(Math.PI*pr(t,3.42,3.6))}
  else if(t<6){ // play, y después cabezal de la línea de tiempo
    x=kf(t,[[3.7,575],[4.1,CX+12],[4.52,CX+12],[4.8,300],[5.85,760,lin],[6,790,lin]]);
    y=kf(t,[[3.7,1262],[4.1,860],[4.52,860],[4.8,1440]]);
    s=kf(t,[[3.7,.72],[4.1,1.7,back],[4.4,1.7],[4.5,1.35,quadO],[4.56,1.6],[4.8,.5]]);r=kf(t,[[3.7,495],[4.1,630]])}
  else if(t<8.3){x=kf(t,[[6,790],[6.35,CX]]);y=kf(t,[[6,1440],[6.35,CY]]);r=kf(t,[[6,630],[6.4,720]]);
    s=kf(t,[[6,.5],[6.4,1,back]])+.35*(spring(t-6.5,2.5,7)+spring(t-7,2.5,7)+1.6*spring(t-7.5,2.5,6))}
  else if(t<9.55){ // orbita y enrolla la línea
    const p=pr(t,8.3,9.55),a=-90-720*io(p)*1,R=470*Math.sin(Math.PI/2*cl(p*2.6));x=CX+R*Math.cos(a*D2);y=CY+R*Math.sin(a*D2)*lerp(1,1,p);r=720-720*io(p);s=lerp(1,.62,cl(p*3))}
  else if(t<10){const p=pr(t,9.55,10);y=p<.45?lerp(CY-470,CY-560,quadO(p/.45)):lerp(CY-560,CY,quadI((p-.45)/.55));s=lerp(.62,KS,io(p));sq=-.2*quadI(p)}
  else if(t<11.08){y=CY+0;s=KS*(1+.3*spring(t-10,2.6,5.5)+.14*spring(t-10.5,2.5,7));sq=.12*pr(t,10.92,11.08)}
  else{const p=pr(t,11.08,12);y=kf(t,[[11.08,CY],[11.55,560,quadO],[12,620,io]]);s=lerp(KS,1.5,io(cl(p*1.6)));sq=.12*(1-cl(p*6))-.12*Math.sin(Math.PI*cl(p*2));r=360*io(cl(p*1.15))}
  return{x,y,s,r,sq}}
function drawSeed(t){const q=seed(t);X.save();X.translate(q.x,q.y);const v=92*q.s*q.sq;X.translate(0,v);X.scale(1+q.sq*.8,1-q.sq);X.rotate(q.r*D2);X.scale(q.s,q.s);X.fillStyle=GREEN;X.fill(SDP);X.strokeStyle=GREEN;X.lineWidth=24;X.lineJoin='round';X.stroke(SDP);X.restore()}

// ---------- utilería ----------
const rr=(x,y,w,h,r)=>{X.beginPath();X.roundRect(x,y,w,h,r)};
function pop(t,a,z,cx,cy,f,k=1){let b=back((t-a)/.28);if(b>1)b=1+(b-1)*k;const s=b*(1-inn(pr(t,z,z+.2)));if(t<a||s<=0)return;X.save();X.translate(cx,cy);X.scale(s,s);X.translate(-cx,-cy);f();X.restore()}
const disc=(x,y,r)=>{X.beginPath();X.arc(x,y,Math.max(0,r),0,TAU)};
function ringFx(t,a,x,y,r0,r1,w,d,col){const p=pr(t,a,a+d);if(p<=0||p>=1)return;disc(x,y,lerp(r0,r1,out(p)));X.lineWidth=w*(1-p);X.strokeStyle=col;X.stroke()}
function sparks(t,a,x,y,n,R,col,up){const p=pr(t,a,a+.5);if(p<=0||p>=1)return;X.fillStyle=col;for(let i=0;i<n;i++){const g=up?(-160+140*i/(n-1))*D2:TAU*i/n+.3,d=R*(.6+.4*((i*7)%5)/4)*out(p);disc(x+Math.cos(g)*d,y+Math.sin(g)*d+(up?170*p*p:0),11*(1-p));X.fill()}}
function web(t,P){if(t<2||t>4.1)return;
  [0,1,2].forEach(i=>pop(t,2.2+i*.05,3.74,176+i*40,486,()=>{X.fillStyle=P.fg;disc(176+i*40,486,12);X.fill()}));
  pop(t,2.3,3.74,620,486,()=>{X.fillStyle=P.mid;rr(330,462,580,48,24);X.fill()});
  pop(t,2.45,3.78,CX,680,()=>{X.save();rr(160,555,760,270,28);X.fillStyle=P.mid;X.fill();X.clip();const y=lerp(140,0,out(pr(t,2.5,3)));X.fillStyle=P.fg;disc(760,650+y*1.3,46);X.fill();X.fillStyle=P.soft;X.beginPath();X.moveTo(120,840+y);X.lineTo(360,630+y);X.lineTo(600,840+y);X.fill();X.fillStyle=P.fg;X.beginPath();X.moveTo(380,840+y*1.6);X.lineTo(560,700+y*1.6);X.lineTo(760,840+y*1.6);X.fill();X.restore()},.3);
  [0,1,2].forEach(i=>{const x=160+i*262;pop(t,2.86+i*.07,3.8+i*.03,x+118,950,()=>{X.fillStyle=P.mid;rr(x,855,236,190,24);X.fill();X.fillStyle=i==1?P.fg:P.soft;if(i==0){disc(x+118,950,44);X.fill()}else if(i==1){rr(x+76,908,84,84,18);X.fill()}else{X.beginPath();X.moveTo(x+118,902);X.lineTo(x+168,990);X.lineTo(x+68,990);X.fill()}})});
  const k=1-.14*Math.sin(Math.PI*pr(t,3.45,3.62));
  pop(t,3.2,3.84,CX,1220,()=>{X.translate(CX,1220);X.scale(k,k);X.fillStyle=P.fg;rr(-210,-58,420,116,58);X.fill();X.fillStyle=P.bg;rr(-80,-9,160,18,9);X.fill()});
  ringFx(t,3.5,CX,1220,60,520,26,.6,GREEN)}
function cup(t,u){X.fillStyle=INK;X.fillRect(-400,-500,800,1000);X.save();X.translate(0,60+30*(1-out(cl(u*3))));X.rotate(.05*spring(u,3,6));X.strokeStyle=CREAM;X.lineCap='round';
  X.lineWidth=30;X.beginPath();X.arc(150,-10,62,-1.5,1.6);X.stroke();X.fillStyle=CREAM;X.beginPath();X.roundRect(-160,-110,310,250,[14,14,120,120]);X.fill();rr(-210,165,420,30,15);X.fill();
  X.lineWidth=16;X.strokeStyle='#8A867C';for(let i=-1;i<2;i++){X.beginPath();for(let k=0;k<=20;k++){const y=-160-k*8*out(cl(u*4)),x=-5+i*80+18*Math.sin(k*.42+u*11+i);k?X.lineTo(x,y):X.moveTo(x,y)}X.stroke()}X.restore()}
function plant(t,u){X.fillStyle='#DCD4C0';X.fillRect(-400,-500,800,1000);X.save();X.translate(0,90);
  for(let i=0;i<7;i++){const a=(-66+i*22)*D2,g=back((u-.03*Math.abs(i-3))/.3),L=(300-Math.abs(i-3)*34)*g;X.save();X.translate(0,40);X.rotate(a+.06*spring(u-.1,2.5,5));X.fillStyle=i%2?'#8A867C':INK;X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(L*.24,-L*.55,0,-L);X.quadraticCurveTo(-L*.24,-L*.55,0,0);X.fill();X.restore()}
  X.fillStyle=INK;X.beginPath();X.moveTo(-120,40);X.lineTo(120,40);X.lineTo(88,230);X.lineTo(-88,230);X.fill();rr(-140,10,280,56,12);X.fill();X.restore()}
function shop(t,u){X.fillStyle=INK;X.fillRect(-400,-500,800,1000);X.save();X.translate(0,40);const q=back(u/.25);
  X.fillStyle='#8A867C';X.fillRect(-190,-90,380,320);X.fillStyle=CREAM;X.fillRect(-155,-10,170,150);X.fillStyle=INK;X.fillRect(50,-10,105,240);X.fillStyle=CREAM;disc(72,120,8);X.fill();
  X.fillStyle=INK;disc(-105,105,24);X.fill();rr(-66,70,54,60,8);X.fill();X.fillStyle=CREAM;rr(-240,225,480,22,11);X.fill();
  X.translate(0,-190);X.scale(1,q);for(let i=0;i<6;i++){X.fillStyle=i%2?'#2A2A2C':CREAM;const x=-228+i*76;X.beginPath();X.moveTo(-180+i*60,0);X.lineTo(-120+i*60,0);X.lineTo(x+76,120);X.arc(x+38,120,38,0,Math.PI);X.fill()}X.restore()}
function video(t){if(t<4.45||t>6.15)return;const o=pr(t,5.76,5.9);
  if(lt!==t){lp=linePts(t);lt=t}
  X.save();if(t<5.9){path(X,lp,0,N,true);X.clip()}else{X.beginPath();X.rect(0,0,0,0);X.clip()}
  const A=[[4.5,cup],[5,plant],[5.5,shop]];const z=1-inn(o);X.translate(CX,860);
  A.forEach(([a,f],i)=>{if(t<a||t>a+.75&&i<2)return;const u=t-a,p=out(pr(u,0,.2));X.save();if(i==0){disc(0,0,900*p);X.clip()}else if(i==1)X.translate(660*(1-p),0);else X.translate(0,960*(1-p));
    X.beginPath();X.rect(-330,-480,660,960);X.clip();X.save();const s=1.12-.09*cl(u/1);X.scale(s,s);f(t,u);X.restore();X.restore()});
  if(o>0){X.fillStyle=CREAM;disc(0,0,800*out(o));X.fill()}
  X.restore();
  const a=out(pr(t,4.55,4.85)),b=io(pr(t,5.9,6.1));if(a>0&&b<1){const x0=lerp(300,780,b),x1=lerp(300,780,a);X.lineCap='round';X.lineWidth=14;X.strokeStyle='#DCD4C0';X.beginPath();X.moveTo(x0,1440);X.lineTo(x1,1440);X.stroke();
    const h=cl(seed(t).x,x0,x1);X.strokeStyle=INK;X.beginPath();X.moveTo(x0,1440);X.lineTo(h,1440);X.stroke();}}
const AV=[[-90,430],[-32,425],[8,390],[48,455],[90,440],[134,455],[172,390],[212,425]],ORD=[0,4,2,6,1,5,3,7];
function people(t,P){if(t<6.2||t>8.35)return;const suck=inn(pr(t,7.97,8.3));
  ORD.forEach((k,i)=>{const[a0,R0]=AV[k],a=(a0+5*Math.sin(t*1.6+k)*pr(t,6.2,7)-120*suck)*D2,b=6.5+i*.125,e=back((t-b)/.3);if(t<b)return;
    const hop=1+.35*spring(t-7.62-.0*i,2.5,6),R=R0*(1-suck),x=CX+Math.cos(a)*R,y=CY+Math.sin(a)*R*1.06,s=e*hop*(1-suck*.8);
    X.strokeStyle=P.fg;X.lineWidth=7*(1-suck);X.lineCap='round';const g=out(pr(t,b-.12,b+.1)),r0=203;if(R*g>r0&&!suck){X.beginPath();X.moveTo(CX+Math.cos(a)*r0,CY+Math.sin(a)*r0*1.0);X.lineTo(lerp(CX+Math.cos(a)*r0,x,g),lerp(CY+Math.sin(a)*r0,y,g));X.stroke()}
    const on=t>7.62;X.save();X.translate(x,y);X.scale(s,s);disc(0,0,78);X.fillStyle=on?P.fg:P.bg;X.fill();X.save();X.clip();X.fillStyle=on?P.bg:P.fg;disc(0,-16,25);X.fill();X.beginPath();X.ellipse(0,64,52,46,0,0,TAU);X.fill();X.restore();disc(0,0,78);X.strokeStyle=P.fg;X.lineWidth=9;X.stroke();X.restore()});
  ringFx(t,6.5,CX,CY,200,330,14,.45,GREEN);ringFx(t,7,CX,CY,200,330,14,.45,GREEN);ringFx(t,7.5,CX,CY,190,760,46,.7,GREEN)}
function guides(t,P){if(t<8.7||t>10.4)return;const f=1-pr(t,10,10.25);X.save();X.globalAlpha=.55*f;X.strokeStyle=P.soft;X.lineWidth=3;
  [[0,-172,227],[165,122,227],[-165,122,227]].forEach(([x,y,r],i)=>{const p=io(pr(t,8.75+i*.25,9.35+i*.2)),a=-Math.PI/2+i*TAU/3;X.beginPath();X.arc(CX+x*KS,CY+y*KS,r*KS*(1+.6*inn(pr(t,10,10.25))),a,a+TAU*p);X.stroke()});
  for(let i=0;i<3;i++){const p=out(pr(t,8.9+i*.1,9.4+i*.1)),a=(-90+i*120)*D2;X.beginPath();X.moveTo(CX-Math.cos(a)*700*p,CY-Math.sin(a)*700*p);X.lineTo(CX+Math.cos(a)*700*p,CY+Math.sin(a)*700*p);X.stroke()}
  X.restore()}
function world(t,P){X.fillStyle=P.bg;X.fillRect(0,0,W,H);
  guides(t,P);web(t,P);video(t);people(t,P);
  if(t>=10&&t<10.9){ringFx(t,10,CX,CY,300,1050,60,.8,P.fg);ringFx(t,10.12,CX,CY,300,900,24,.75,GREEN);sparks(t,10,CX,CY,18,640,P.fg)}
  strand(t,P.fg);
  if(t<2.2){sparks(t,.55,CX,LY,7,230,P.fg,1);sparks(t,1.05,CX,LY,7,260,P.fg,1);sparks(t,1.55,CX,LY,9,330,P.fg,1)}}
function draw(t){t=((t%DUR)+DUR)%DUR;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;
  const a=pr(t,3.5,4),b=pr(t,8,8.3);
  if(a<=0||b>=1)world(t,P_DARK);
  else if(a>=1&&b<=0)world(t,P_LIGHT);
  else{world(t,P_DARK);X.save();a<1?disc(CX,1220,1450*io(a)):disc(CX,CY,1150*(1-io(b)));X.clip();world(t,P_LIGHT);X.restore()}
  drawSeed(t)}
