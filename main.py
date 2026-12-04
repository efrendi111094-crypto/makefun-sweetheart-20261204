import json,os,re
M={}
for s in "happy:yay wonderful delighted celebrate glad sunshine;sad:sorry hug comfort gentle tissues heart;tired:rest nap cozy recharge cheer pillow;anxious:breathe steady safe calm slowly grounded;angry:vent unfair fuming rant frustrating steam;excited:thrilling buzzing woohoo eager ecstatic hype;lonely:company together friend beside alone visit;bored:game puzzle adventure explore riddle quest".split(";"):
 k,v=s.split(":");M[k]=v.split()
W=re.compile(r"[^\W_]+")
def w(s):return W.findall(s)
def n(s):return [x for x in w(s)if x!="I"and x[0].isupper()]
def l(s):return [x.lower()for x in w(s)]
I=os.environ.get("MAKEFUN_INPUT_DIR","/input");O=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
 if f.endswith(".in"):
  with open(os.path.join(I,f),encoding="utf-8")as j:d=json.load(j)
  a,m,g,h=d["name"],d["mood"],d["message"],d["history"]
  q={x.lower()for x in w(g)if len(x)>=3}
  u=[x[6:]for x in h if x.startswith("user: ")]
  c=[x[11:]for x in h if x.startswith("companion: ")]
  r=[]
  for x in u:
   if any(y.lower()in q and len(y)>2 for y in w(x)):
    for z in n(x):
     if z not in r:r.append(z)
  b=[M[m][0]]
  while 1:
   t=f"Oh {a}, {' '.join(b)}!"
   t+=" I remember "+" and ".join(r)+"." if r else " Tell me more."
   if not c or l(t)!=l(c[-1]):break
   b.append(M[m][len(b)]if len(b)<6 else "again")
  e=([f"name is {a}"]+[f"{z} was mentioned"for z in n(g)])[:10]
  with open(os.path.join(O,f[:-3]+".out"),"w",encoding="utf-8")as o:o.write(json.dumps({"reply":t,"remember":e},ensure_ascii=False)+"\n")
