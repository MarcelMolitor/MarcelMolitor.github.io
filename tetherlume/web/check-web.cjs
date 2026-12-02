// Run with Node.js: node tetherlume/web/check-web.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
const js = fs.readFileSync(path.join(__dirname,'app.js'),'utf8');
let passed=0;
function test(name, fn) { fn(); passed++; console.log('PASS '+name); }
function extract(name) {
  const start=js.indexOf('function '+name+'(');
  const end=js.indexOf('\n}',start);
  assert(start>=0 && end>start,'Missing helper '+name);
  return vm.runInNewContext(js.slice(start,end+2)+'\n'+name);
}
const ids=[...html.matchAll(/\sid="([^"]+)"/g)].map(m=>m[1]);
test('Unique HTML IDs',()=>assert.equal(new Set(ids).size,ids.length));
test('All literal app DOM references exist',()=>{for(const m of js.matchAll(/\$\("([^"]+)"\)/g)) assert(ids.includes(m[1]),m[1]);});
test('Version and cache key agree',()=>{const v=js.match(/const VERSION = "([^"]+)"/);assert(v);assert(html.includes('src="app.js?v='+v[1]+'"'));});
test('Application syntax',()=>new vm.Script(js));
test('Inline script syntax',()=>{for(const m of html.matchAll(/<script>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);});
const point=extract('point');
const target={width:100,height:200,getBoundingClientRect:()=>({left:0,top:0,width:300,height:200})};
test('Center coordinate',()=>{const p=point({clientX:150,clientY:100},target);assert.equal(p.x,50);assert.equal(p.y,100);assert(p.inside);});
test('Letterbox is outside',()=>assert.equal(point({clientX:10,clientY:100},target).inside,false));
test('Zero dimension rejected',()=>assert.equal(point({clientX:150,clientY:100},{...target,width:0}),null));
test('Nonfinite coordinate rejected',()=>assert.equal(point({clientX:NaN,clientY:0},target),null));
test('Outside coordinate clamped',()=>assert.equal(point({clientX:300,clientY:300},target).x,99));
const safe=extract('safeTransferName');
test('Unicode filename preserved',()=>assert.equal(safe('Foto ä.png'),'Foto ä.png'));
test('Unsafe separators replaced',()=>assert.equal(safe('a"/b.txt'),'a__b.txt'));
for(const n of ['.','..',' '])test('Reject filename '+JSON.stringify(n),()=>assert.throws(()=>safe(n)));
const time=extract('recordingTime');
for(const [ms,expected] of [[0,'00:00'],[999,'00:00'],[59000,'00:59'],[60000,'01:00'],[300000,'05:00']])test('Timer '+ms,()=>assert.equal(time(ms),expected));
const advice=extract('performanceAdvice');
for(const [state,expected] of [[{},"normal"],[{"connected":false},"offline"],[{"stopping":true},"offline"],[{"mode":"fallback"},"fallback"],[{"mode":"none"},"waiting"],[{"health":"quiet","lowSamples":5},"quiet"],[{"health":"waiting"},"waiting"],[{"lowSamples":4},"normal"],[{"lowSamples":5},"lower"],[{"lowSamples":5,"economy":true},"economy"]])test('Performance advice '+expected,()=>assert.equal(advice({...{"connected":true,"stopping":false,"mode":"live","health":"active","lowSamples":0,"economy":false},...state}),expected));
const battery=extract('parseBatteryLevel');
for(const [raw,expected] of [['  level: 0',0],['level: 100',100],['level: 101',null],['level: 73\n',73],['other: 55',null],['level: -1',null],['level: 50%',null],['',null]])test('Battery '+JSON.stringify(raw),()=>assert.equal(battery(raw),expected));
const shortcut=extract('navigationShortcut');
const altLeft={altKey:true,key:'ArrowLeft'};
for(const [event,enabled,expected] of [[altLeft,true,4],[{...altLeft,key:'ArrowUp'},true,3],[{...altLeft,key:'ArrowRight'},true,187],[altLeft,false,null],[{...altLeft,ctrlKey:true},true,null],[{...altLeft,repeat:true},true,null],[{...altLeft,isComposing:true},true,null],[{...altLeft,key:'a'},true,null],[{...altLeft,getModifierState:()=>true},true,null]])test('Navigation shortcut '+JSON.stringify(event)+' enabled='+enabled,()=>assert.equal(shortcut(event,enabled),expected));
const dashboard=extract('dashboardValues');
const connected={connected:true,stopping:false,connecting:false,mode:'live',fps:'24 FPS',recording:false};
for(const [state,expected] of [[{},['Verbunden','Live','24 FPS','Inaktiv']],[{connected:false},['Nicht verbunden','—','—','Inaktiv']],[{connected:false,connecting:true},['Verbinde …','—','—','Inaktiv']],[{stopping:true},['Trennt …','—','—','Inaktiv']],[{mode:'fallback',recording:true},['Verbunden','Einzelbilder','—','Aktiv / Abschluss']]])test('Dashboard '+JSON.stringify(state),()=>assert.equal(JSON.stringify(dashboard({...connected,...state})),JSON.stringify(expected)));
async function recoveryChecks() {
  const start=js.indexOf('async function recoverVideo(');
  const end=js.indexOf('\nasync function startLive(',start);
  assert(start>=0 && end>start,'Missing recovery helper');
  function harness(overrides={}) {
    const calls={fallback:[],closed:0,disposed:0,recording:0};
    const buttons={};
    const ctx={epoch:7,adb:{},stopping:false,mode:'live',canvas:{},
      client:{close:async()=>{calls.closed++;}},
      decoder:{dispose:()=>{calls.disposed++;}},
      ui:{fps:{},screen:{replaceChildren(){}},placeholder:{}},
      $:id=>buttons[id]??(buttons[id]={}),
      stopRecording:()=>calls.recording++,syncRecordingButton:()=>{},
      message:()=>{},startFallback:token=>calls.fallback.push(token),...overrides};
    const recover=vm.runInNewContext(js.slice(start,end)+'\nrecoverVideo',ctx);
    return {ctx,calls,recover,buttons};
  }
  async function check(name,fn){await fn();passed++;console.log('PASS '+name);}
  await check('Recovery runs once for concurrent stream failures',async()=>{
    const h=harness();await Promise.all([h.recover(7,'failure'),h.recover(7,'failure')]);
    assert.deepEqual(h.calls.fallback,[8]);assert.equal(h.calls.closed,1);
    assert.equal(h.calls.disposed,1);assert.equal(h.calls.recording,1);
    assert.equal(h.ctx.epoch,8);assert(h.ctx.adb);
    assert.equal(h.buttons['btn-restart'].disabled,false);
  });
  await check('Stale recovery token ignored',async()=>{
    const h=harness();await h.recover(6,'stale');assert.equal(h.calls.closed,0);assert.equal(h.calls.fallback.length,0);
  });
  await check('Disconnected or stopping session ignored',async()=>{
    for(const state of [{adb:undefined},{stopping:true},{mode:'fallback'}]){
      const h=harness(state);await h.recover(7,'ignored');assert.equal(h.calls.fallback.length,0);assert.equal(h.ctx.epoch,7);
    }
  });
  await check('Disconnect during cleanup prevents fallback',async()=>{
    let release;const h=harness({client:{close:()=>new Promise(resolve=>{release=resolve;})}});
    const pending=h.recover(7,'failure');h.ctx.epoch++;h.ctx.adb=undefined;release();await pending;
    assert.equal(h.calls.fallback.length,0);
  });
  await check('Cleanup failure still permits fallback',async()=>{
    const h=harness({client:{close:async()=>{throw Error('close failed');}},decoder:{dispose:()=>{throw Error('dispose failed');}}});
    await h.recover(7,'failure');assert.deepEqual(h.calls.fallback,[8]);
  });
}
async function authenticationChecks() {
  const start=js.indexOf('async function connect()');
  const end=js.indexOf('\nasync function loadDeviceInfo()',start);
  assert(start>=0 && end>start);
  async function check(name,fn){await fn();passed++;console.log('PASS '+name);}
  function harness(){
    let resolveAuth,timeout;
    const calls={closed:0,late:0,live:0,stopped:0,cleared:0};
    const connection={close:async()=>{calls.closed++;}};
    const transport={close:async()=>{calls.late++;}};
    const ctx={connecting:false,stopping:null,adb:undefined,epoch:0,device:undefined,pendingConnection:undefined,cancelAuthentication:undefined,english:true,
      manager:{requestDevice:async()=>({serial:'mock',connect:async()=>connection})},
      ui:{connect:{},disconnect:{}},showHelp(){},setState(){},message(){},tr:t=>t,enable(){},loadDeviceInfo(){},
      startLive:async()=>{calls.live++;},stop:async()=>{calls.stopped++;ctx.epoch++;},
      console:{error(){}},setTimeout:(fn,ms)=>{assert.equal(ms,60000);timeout=fn;return 1;},clearTimeout:()=>calls.cleared++,
      L:{CredentialStore:class{},Adb:class{constructor(t){this.transport=t;}},AdbDaemonTransport:{authenticate:()=>new Promise(resolve=>{resolveAuth=resolve;})}}};
    const connect=vm.runInNewContext(js.slice(start,end)+'\nconnect',ctx);
    return {ctx,calls,connect,success:()=>resolveAuth(transport),timeout:()=>timeout()};
  }
  async function begin(h){const pending=h.connect();for(let i=0;i<12&&!h.ctx.cancelAuthentication;i++)await Promise.resolve();assert.equal(typeof h.ctx.cancelAuthentication,'function');return {pending};}
  await check('Authentication success activates only one session',async()=>{
    const h=harness();const {pending}=await begin(h);await h.connect();h.success();await pending;
    assert.equal(h.calls.live,1);assert.equal(h.calls.cleared,1);assert(h.ctx.adb);assert.equal(h.ctx.connecting,false);
  });
  await check('Authentication timeout closes connection and rejects late transport',async()=>{
    const h=harness();const {pending}=await begin(h);h.timeout();await pending;h.success();for(let i=0;i<8;i++)await Promise.resolve();
    assert.equal(h.calls.closed,1);assert.equal(h.calls.late,1);assert.equal(h.calls.live,0);assert.equal(h.ctx.connecting,false);
  });
  await check('Cancelled authentication cannot activate late transport',async()=>{
    const h=harness();const {pending}=await begin(h);h.ctx.epoch++;h.ctx.cancelAuthentication();await pending;h.success();for(let i=0;i<8;i++)await Promise.resolve();
    assert.equal(h.calls.closed,1);assert.equal(h.calls.late,1);assert.equal(h.calls.live,0);assert.equal(h.ctx.ui.connect.disabled,false);
  });
}
recoveryChecks().then(authenticationChecks).then(()=>console.log(passed+' checks passed. No real USB device or browser tested.')).catch(error=>{console.error(error);process.exitCode=1;});

