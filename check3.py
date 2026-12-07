import re
ST={"mp4","pdf","from","new","allam","dr","kb","mb","gb","copy","telegram","file"}
isn=lambda t:any(len(x)>=3 and x.isalpha() and x.lower() not in ST for x in re.split("[^A-Za-z0-9]+",t))
D={}
for l in open("/tmp/dry3.txt"):
    if not l.startswith("DIFF "): continue
    p=l.split(" | now: "); ch,mid=p[0].split()[1],p[0].split()[2]
    now=p[1].split(" | want: ")[0] if len(p)>1 else ""
    want=p[1].split(" | want: ")[1].rstrip("\n") if len(p)>1 else ""
    D[mid]=(ch,now,want)
ST2={}
for l in open("/tmp/audit.log"):
    p=l.split()
    if p and p[0] in ("ORIG","TITLE","FIXED","FIXFAIL","RESTORED","MISSING"): ST2[p[2]]=p[0]
codes=[k for k in D if not isn(D[k][1])]
named=[k for k in D if isn(D[k][1])]
left=[k for k in codes if ST2.get(k)=="ORIG"]
L=open("/tmp/check.log","w")
for k in left:
    ch,now,want=D[k]; L.write("CODELEFT %s %s cur=%s want=%s\n"%(ch,k,now,want))
L.write("CHECK rows=%d codes=%d named=%d codes_titled=%d codes_left=%d\n"%(len(D),len(codes),len(named),len(codes)-len(left),len(left)))
L.close()
print(open("/tmp/check.log").read())
