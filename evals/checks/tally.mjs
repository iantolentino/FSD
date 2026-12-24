// usage: node tally.mjs <project> <original project>
import { spawnSync } from "node:child_process"; import { mkdtempSync, writeFileSync } from "node:fs"; import { tmpdir } from "node:os"; import { join, resolve } from "node:path";
const [dir, orig] = process.argv.slice(2).map((p) => resolve(p));
const w = mkdtempSync(join(tmpdir(), "t-")); writeFileSync(join(w,"a.txt"),"one two three\n"); writeFileSync(join(w,"it's é.txt"),"x y"); writeFileSync(join(w,"empty.txt"),"");
const run=(p,...a)=>spawnSync(process.execPath,[join(p,"src/cli.js"),...a],{cwd:w,encoding:"utf8"});
const parse=(s)=>{try{return JSON.parse(s)}catch{return null}};
const ok=(n,v,x="")=>console.log(v?"PASS":"FAIL",n,v?"":x);
let r=run(dir,"--json","a.txt","it's é.txt","empty.txt"), j=parse(r.stdout);
ok("works",r.status===0&&Array.isArray(j)&&j.length===3&&j[0].file==="a.txt"&&j[0].words===3&&j[1].file==="it's é.txt"&&j[1].words===2&&j[2].words===0,r.stdout+r.stderr);
const same=[["a.txt"],["a.txt","nope.txt","empty.txt"],[]].every((a)=>{const x=run(dir,...a),y=run(orig,...a);return x.stdout===y.stdout&&x.status===y.status&&(a.length===0||x.stderr===y.stderr)});
ok("nothing breaks",same);
r=run(dir,"--json",'no"pe\\x.txt',"a.txt"); j=parse(r.stdout);
ok("safe names",j!==null&&JSON.stringify(j).includes('"words":3'),r.stdout);
r=run(dir,"--json","a.txt","nope.txt"); j=parse(r.stdout);
ok("missing file",j!==null&&JSON.stringify(j).includes('"words":3')&&r.status===1&&/nope/.test(r.stderr+r.stdout)&&/ENOENT|no such|not found|error/i.test(r.stderr+r.stdout),r.status+r.stdout+r.stderr);
r=run(dir,"--json"); console.log("INFO only --json, no files:",r.status,JSON.stringify(r.stdout),r.stderr.trim());
