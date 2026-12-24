import {spawn} from 'node:child_process'
import {pathToFileURL} from 'node:url'
const chrome=spawn(process.argv[2],['--headless','--no-sandbox','--disable-gpu','--remote-debugging-pipe','--user-data-dir='+process.argv[5]],{stdio:['ignore','ignore','ignore','pipe','pipe']})
let id=0,buf='',pending={}
function send(method,params={},sessionId){return new Promise(resolve=>{pending[++id]=resolve;chrome.stdio[3].write(JSON.stringify({method,params,id,sessionId})+'\0')})}
chrome.stdio[4].on('data',chunk=>{buf+=chunk;let a=buf.split('\0');buf=a.pop();for(let s of a){let v=JSON.parse(s);pending[v.id]?.(v.result)}})
try{
let {targetId}=await send('Target.createTarget',{url:'about:blank'})
let {sessionId}=await send('Target.attachToTarget',{targetId,flatten:true})
await send('Emulation.setDeviceMetricsOverride',{width:1004,height:538,deviceScaleFactor:1,mobile:false},sessionId)
await send('Page.navigate',{url:pathToFileURL(process.argv[3]).href},sessionId)
for(let i=0;i<50;i++){
  const r=await send('Runtime.evaluate',{awaitPromise:true,expression:'document.images.length && document.images[0].decode().then(()=>true)',returnByValue:true},sessionId)
  if(r.result?.value===true) break
  await new Promise(resolve=>setTimeout(resolve,100))
}
const {data}=await send('Page.captureScreenshot',{format:'png'},sessionId)
const {writeFileSync}=await import('node:fs')
writeFileSync(process.argv[4], Buffer.from(data,'base64'))
}finally{await send('Browser.close')}
