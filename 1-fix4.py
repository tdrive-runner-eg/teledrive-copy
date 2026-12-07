import json,os,shutil,time
from telethon.sync import TelegramClient
from telethon.errors import FloodWaitError
CH=5865703163
W={154:"Hepatology - lecture 1 (540p)",155:"Hepatology - lecture 2 (540p)",156:"Hepatology - lecture 3 (540p)",157:"Hepatology - lecture 4 (540p)",159:"Hepatology - lecture 5 (540p)",160:"Hepatology - lecture 6 (540p)",161:"Hepatology - lecture 7 (540p)",163:"Hepatology - lecture 8 (540p)",164:"Hepatology - lecture 9 (540p)",168:"Hepatology - lecture 10 (540p)",169:"Hepatology - lecture 11 (540p)",165:"Pulmonary - lecture 1 (720p)",166:"Pulmonary - lecture 2 (540p)",170:"Pulmonary - lecture 3 (1080p)",171:"Pulmonary - lecture 4 (720p)",172:"Pulmonary - lecture 5 (720p)",173:"Pulmonary - lecture 6 (720p)",177:"Pulmonary - lecture 7 (720p)",178:"Pulmonary - lecture 8 (720p)",189:"Nephrology - lecture 1 (1080p)",203:"Nephrology - lecture 2 (1080p)",206:"Nephrology - lecture 3 (720p)",207:"Nephrology - lecture 4 (1080p)",210:"Nephrology - lecture 5 (1080p)",213:"Nephrology - lecture 6 (1080p)",24:"Procedure clip (no title card)"}
SESS="/workspaces/tdx/session/telegram.session"
CR="/workspaces/teledrive-copy/tdx_creds.json"
os.makedirs("/tmp/pkg",exist_ok=True)
loc="/tmp/pkg/s11.session"
if not os.path.exists(loc): shutil.copy2(SESS,loc)
C=json.load(open(CR))
c=TelegramClient(loc,int(C["api_id"]),C["api_hash"]);c.connect()
ent=c.get_entity(CH)
L=open("/tmp/fix4.log","a")
def w(*a):
    L.write(" ".join(str(x) for x in a)+"\n"); L.flush()
ids=sorted(W)
got={}
for m in c.get_messages(ent,ids=ids):
    if m is not None: got[m.id]=m
ren=alr=fail=0; fails=[]
for k in ids:
    want=W[k]; m=got.get(k)
    if m is None:
        w("MISSING",k); fail+=1; fails.append(k); continue
    cur=m.message or ""
    if cur==want:
        w("ALREADY",k); alr+=1; continue
    ok=False
    for i in (1,2):
        try:
            c.edit_message(ent,k,want); ok=True; break
        except FloodWaitError as e:
            w("FLOOD",k,e.seconds); time.sleep(min(e.seconds+2,90))
        except Exception as e:
            w("FAIL",k,type(e).__name__,str(e)[:60]); break
    if ok:
        w("RENAMED",k,"old:",cur[:45].replace("\n"," "),"new:",want); ren+=1; time.sleep(1.2)
    else:
        fail+=1; fails.append(k)
w("FIX4 DONE RENAMED=%d ALREADY=%d FAIL=%d FAILED=%s"%(ren,alr,fail,",".join(str(x) for x in fails) or "none"))
time.sleep(2)
got2={}
for m in c.get_messages(ent,ids=ids):
    if m is not None: got2[m.id]=m
okc=sum(1 for k in ids if got2.get(k) is not None and (got2[k].message or "")==W[k])
bad=[k for k in ids if got2.get(k) is None or (got2[k].message or "")!=W[k]]
w("VERIFY ok=%d of %d bad=%s"%(okc,len(ids),",".join(str(x) for x in bad) or "none"))
