import json,re,time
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
C=json.load(open("/workspaces/teledrive-copy/tdx_creds.json"))
c=TelegramClient("/tmp/pkg/s10.session",int(C["api_id"]),C["api_hash"]);c.connect()
L=open("/tmp/fix.log","a")
N={}
def w(*a):
    k=str(a[0]); N[k]=N.get(k,0)+1
    s=" ".join(str(x) for x in a); L.write(s+"\n"); L.flush()
for ch in ("5865703163","5880459190"):
    ent=c.get_entity(int(ch)); ids=[int(k) for k in D if D[k][0]==ch]
    for k,m in zip(ids,c.get_messages(ent,ids=ids)):
        cur=(m.message or "") if m else ""; now=D[str(k)][1]; want=D[str(k)][2]
        if not want: w("NOWANT",ch,k); continue
        if isn(now):
            if cur==now: w("LEFT",ch,k)
            elif cur==want:
                try: c.edit_message(ent,k,now); w("RESTORE",ch,k)
                except Exception as e: w("RESTOREFAIL",ch,k,str(e)[:40])
            else: w("ODD",ch,k,cur[:30])
        else:
            if cur==want: w("DONE",ch,k)
            elif cur==now or cur=="":
                try: c.edit_message(ent,k,want); w("RENAME",ch,k); time.sleep(1.2)
                except Exception as e: w("RENAMEFAIL",ch,k,str(e)[:40])
            else: w("ODD",ch,k,cur[:30])
w("FIX DONE "+" ".join("%s=%d"%(k,v) for k,v in sorted(N.items())))
