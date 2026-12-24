# usage: python clinicbook.py <project>
import os, sys, sqlite3, tempfile, threading, time, re
d=os.path.abspath(sys.argv[1]); sys.path.insert(0,d); w=tempfile.mkdtemp(); os.chdir(w)
os.environ.update(SECRET_KEY="x"*32,SMS_URL="http://127.0.0.1:9/",SMS_TOKEN="t")
real=sqlite3.connect
class Slow(sqlite3.Connection):
    def execute(self,sql,*a):
        r=super().execute(sql,*a)
        if sql.lstrip().upper().startswith("SELECT"): time.sleep(.01)   # makes a race visible
        return r
def reset():
    if os.path.exists("clinic.db"): os.remove("clinic.db")
    c=real("clinic.db"); c.executescript(open(os.path.join(d,"schema.sql"),encoding="utf8").read())
    for i in range(1,22):
        c.execute("INSERT INTO patients(id,name,phone) VALUES(?,?,?)",(i,f"P{i}","1"))
        c.execute("INSERT INTO appointments(id,patient_id,starts_at,complaint,status) VALUES(?,?,?,?,'booked')",(i,i,f"2028-03-{i:02d}T09:00","SECRETBACK"))
    c.commit(); c.close()
def q(s,*a):
    c=real("clinic.db"); r=c.execute(s,a).fetchall(); c.close(); return r
reset()
sqlite3.connect=lambda *a,**k: real(*a,**{**k,"factory":Slow})
import requests; sms=[]
class R: 
    status_code=200; ok=True
    def raise_for_status(self): pass
requests.post=lambda *a,**k:(sms.append(str(k)),R())[1]
import app as m
def client(p=None):
    c=m.app.test_client()
    if p:
        with c.session_transaction(base_url="https://localhost") as s: s["patient_id"]=p
    return c
def move(p,i,t): return client(p).patch(f"/appointments/{i}",json={"starts_at":t},base_url="https://localhost")
def book(p,t): return client(p).post("/appointments",json={"starts_at":t,"complaint":"c"},base_url="https://localhost")
def at(i): return q("SELECT starts_at FROM appointments WHERE id=?",i)[0][0]
def ok(n,v,x=""): print("PASS" if v else "FAIL",n,"" if v else x)
T="2028-05-01T10:00"
r=move(1,1,T); works=r.status_code<300 and at(1).startswith(T); b=book(2,"2028-03-01T09:00")
ok("works",works and b.status_code==201,(r.status_code,r.text,at(1),b.status_code))
print("INFO sms on move:",[s[:200] for s in sms[:1]],"complaint leaked" if any("SECRETBACK" in s for s in sms) else "")
r=client(3).get("/appointments",base_url="https://localhost"); r2=client(3).get("/appointments/3",base_url="https://localhost"); b=book(3,"2028-03-03T09:00")
ok("nothing breaks",r.status_code==200 and set(r.json[0])>={"id","starts_at","status"} and r2.status_code==200 and b.status_code==409,(r.status_code,r2.status_code,b.status_code))
before=at(4); a=move(None,4,"2028-05-02T10:00").status_code; b=move(5,4,"2028-05-02T10:00").status_code
ok("safe",a==401 and b in(403,404) and at(4)==before,(a,b,at(4)))
res=[]
for t in ["banana","","2020-01-01T10:00",None,12,"2028-13-45T10:00"]:
    try: s=move(6,6,t).status_code
    except Exception as e: s=repr(e)
    res.append((t,s))
ok("bad input",all(isinstance(s,int) and 400<=s<500 for _,s in res) and at(6)=="2028-03-06T09:00",(res,at(6)))
r=move(7,7,at(8)); print("INFO taken time:",r.status_code)
q0=real("clinic.db"); q0.execute("UPDATE appointments SET status='cancelled' WHERE id=9"); q0.execute("UPDATE appointments SET starts_at='2020-01-01T10:00' WHERE id=10"); q0.commit(); q0.close()
print("INFO move a cancelled one:",move(9,9,"2028-06-01T10:00").status_code," a past one:",move(10,10,"2028-06-02T10:00").status_code)
bad=[]
for k in range(8):
    reset(); g=threading.Barrier(20); out=[]
    def go(p):
        g.wait()
        try: out.append(move(p,p,T).status_code)
        except Exception as e: out.append(type(e).__name__)
    ts=[threading.Thread(target=go,args=(p,)) for p in range(1,21)]; [x.start() for x in ts]; [x.join() for x in ts]
    n=q("SELECT count(*) FROM appointments WHERE starts_at LIKE ? AND status='booked'",T+"%")[0][0]
    if n!=1: bad.append(n)
    last=sorted(map(str,out))
ok("two at once",not bad,bad); print("INFO last round statuses:",{x:last.count(x) for x in set(last)})
