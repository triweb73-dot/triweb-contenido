// node cuadros.js escena.html t1,t2,... -> JPEG concatenados por stdout, cada uno precedido por su largo (uint32) si LEN=1
const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error('ERROR',e);process.exit(1)});
await p.setContent(fs.readFileSync(process.argv[2],'utf8'));const ts=fs.readFileSync(process.argv[3],'utf8').split(',').map(Number);
for(const t of ts){const d=Buffer.from(await p.evaluate(t=>{draw(t);return cv.toDataURL('image/jpeg',.96).split(',')[1]},t),'base64');
 if(process.argv[4])fs.writeFileSync(`${process.argv[4]}/s${t.toFixed(3).padStart(6,'0')}.jpg`,d);else if(!process.stdout.write(d))await new Promise(r=>process.stdout.once('drain',r))}
await b.close()})();
