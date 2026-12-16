import {spawn} from 'node:child_process'
import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
assert.equal(process.argv.length,6)
const chrome=spawn(process.argv[2],['--headless','--no-sandbox','--disable-gpu','--remote-debugging-pipe','--user-data-dir='+process.cwd()+'/.tmp/browser'],{stdio:['ignore','ignore','ignore','pipe','pipe']})
let id=0,buf='',pending={}
function send(method,params={},sessionId){return new Promise(resolve=>{pending[++id]=resolve;chrome.stdio[3].write(JSON.stringify({method,params,id,sessionId})+'\0')})}
chrome.stdio[4].on('data',chunk=>{buf+=chunk;let a=buf.split('\0');buf=a.pop();for(let s of a){let v=JSON.parse(s);pending[v.id]?.(v.result)}})
try{
let {targetId}=await send('Target.createTarget',{url:'about:blank'})
let {sessionId}=await send('Target.attachToTarget',{targetId,flatten:true})
const stations = readFileSync(process.argv[3],'utf8').split('\n')
    .filter(s=>s.includes('cap over')).map(s=>s.trim().split(' ').slice(4,6).map(Number))
assert.equal(stations.length,6)
await send('Emulation.setDeviceMetricsOverride',{width:1200,height:1200,deviceScaleFactor:1,mobile:false},sessionId)
for(const [i,file] of process.argv.slice(4).entries()){
    const svg=readFileSync(file,'utf8')
    const expression=`(()=>{
        document.body.style.margin='0'
        document.body.innerHTML=${JSON.stringify(svg)}
        const path=document.querySelector('#A-blouse-placket-0')
        const mid=path.getPointAtLength(path.getTotalLength()/2)
        return ${JSON.stringify(stations)}.concat([[mid.x,mid.y]]).map(([x,y]) =>
            document.elementsFromPoint(x,y).includes(path))
    })()`
    const reply=await send('Runtime.evaluate',{expression,returnByValue:true},sessionId)
    const flags=reply.result.value
    console.log(file,flags)
    assert.deepEqual(flags,[...Array(6).fill(i===0),true])
}
}finally{chrome.kill(); chrome.stdio[3].destroy(); chrome.stdio[4].destroy()}
