import json,shutil,time,re
from telethon.sync import TelegramClient
ST={"mp4","pdf","from","new","allam","dr","kb","mb","gb","copy","telegram","file"}
isn=lambda t:any(len(x)>=3 and x.isalpha() and x.lower() not in ST for x in re.split("[^A-Za-z0-9]+",t))
D={}
for l in open("/tmp/dry3.txt"):
    if not l.startswith("DIFF "): continue
    p=l.split(" | now: "); ch,mid=p[0].split()[1],p[0].split()[2]
    now=p[1].split(" | want: ")[0] if len(p)>1 else ""
    want=p[1].split(" | want: ")[1].rstrip("\n") if len(p)>1 else ""
    D[mid]=(ch,now,want)
shutil.copy("/workspaces/tdx/session/telegram.session","/tmp/pkg/s10.session")
C=json.load(open("/workspaces/teledrive-copy/tdx_creds.json"))
c=TelegramClient("/tmp/pkg/s10.session",int(C["api_id"]),C["api_hash"]);c.connect()
L=open("/tmp/audit.log","w")
N={}
def w(*a):
    k=str(a[0]); N[k]=N.get(k,0)+1
    L.write(" ".join(str(x) for x in a)+"\n"); L.flush()
for ch in ("5865703163","5880459190"):
    ent=c.get_entity(int(ch)); ids=[int(k) for k in D if D[k][0]==ch]
    got={}
    for i in range(0,len(ids),100):
        for m in c.get_messages(ent,ids=ids[i:i+100]):
            if m: got[m.id]=m.message or ""
    for k in ids:
        if k not in got:
            w("MISSING",ch,k); continue
        cur=got[k]; now=D[str(k)][1]; want=D[str(k)][2]
        if cur==want:
            if isn(now):
                try: c.edit_message(ent,k,now); w("RESTORED",ch,k); time.sleep(1.2)
                except Exception as e: w("RESTOREFAIL",ch,k,str(e)[:30])
            else: w("TITLE",ch,k)
        elif cur==now: w("ORIG",ch,k)
        else:
            tgt=now if isn(now) else want
            try: c.edit_message(ent,k,tgt); w("FIXED",ch,k); time.sleep(1.2)
            except Exception as e: w("FIXFAIL",ch,k,str(e)[:30])
w("AUDIT TOTAL=%d "%len(D)+" ".join("%s=%d"%(k,v) for k,v in sorted(N.items())))
