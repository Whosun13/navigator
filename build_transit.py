import json,math,re,sys
D='/mnt/project-files/navigator/data/'
routes=json.load(open(D+'toshkent-avtobus-yonalishlari-2024-09-13.geojson'))['features']
stops=json.load(open(D+'toshkent-avtobus-bekatlari.geojson'))['features']
metro=json.load(open(D+'toshkent-metro-liniyalari.geojson'))['features']
K=math.cos(math.radians(41.3))*111320;KY=110574
xy=lambda p:(p[0]*K,p[1]*KY)
def dist(a,b):return math.hypot((a[0]-b[0])*K,(a[1]-b[1])*KY)
def simplify(pts,tol):
    if len(pts)<3:return pts
    P=[xy(p) for p in pts];keep=[False]*len(P);keep[0]=keep[-1]=True;st=[(0,len(P)-1)]
    while st:
        i,j=st.pop();ax,ay=P[i];bx,by=P[j];dx,dy=bx-ax,by-ay;l2=dx*dx+dy*dy;best=-1;bk=-1
        for k in range(i+1,j):
            px,py=P[k]
            t=((px-ax)*dx+(py-ay)*dy)/l2 if l2 else 0;t=max(0,min(1,t))
            d=math.hypot(px-ax-t*dx,py-ay-t*dy)
            if d>best:best=d;bk=k
        if best>tol:keep[bk]=True;st+=[(i,bk),(bk,j)]
    return [p for p,k in zip(pts,keep) if k]
def enc(pts):
    out=[];pl=0;pn=0
    for lon,lat in pts:
        la=round(lat*1e5);lo=round(lon*1e5)
        for v in (la-pl,lo-pn):
            v=~(v<<1) if v<0 else (v<<1)
            while v>=0x20:out.append(chr((0x20|(v&0x1f))+63));v>>=5
            out.append(chr(v+63))
        pl,pn=la,lo
    return ''.join(out)
def cum(pts):
    c=[0]
    for i in range(1,len(pts)):c.append(c[-1]+dist(pts[i-1],pts[i]))
    return c
# grid index for stops
SP=[(f['geometry']['coordinates'][0],f['geometry']['coordinates'][1]) for f in stops]
grid={}
for i,p in enumerate(SP):grid.setdefault((int(p[0]*K//200),int(p[1]*KY//200)),[]).append(i)
def near(p,r):
    gx,gy=int(p[0]*K//200),int(p[1]*KY//200);n=int(r//200)+1;res=[]
    for x in range(gx-n,gx+n+1):
        for y in range(gy-n,gy+n+1):res+=grid.get((x,y),[])
    return res
used=set();R=[];warn=0;flipped=0
for f in routes:
    pr=f['properties'];line=f['geometry']['coordinates']
    line=[tuple(p[:2]) for p in line]
    def proc(line):
        s=simplify(line,6);c=cum(s);P=[xy(p) for p in s]
        # project candidate stops
        cand={}
        for i in range(len(s)-1):
            (ax,ay),(bx,by)=P[i],P[i+1];dx,dy=bx-ax,by-ay;l2=dx*dx+dy*dy
            mid=((s[i][0]+s[i+1][0])/2,(s[i][1]+s[i+1][1])/2);seg=math.sqrt(l2)
            for k in near(mid,seg/2+40):
                px,py=xy(SP[k]);t=((px-ax)*dx+(py-ay)*dy)/l2 if l2 else 0;t=max(0,min(1,t))
                d=math.hypot(px-ax-t*dx,py-ay-t*dy)
                if d<=25:
                    # bus stops are on the right side of travel direction (right-hand traffic): cross product < 0 means right
                    cr=dx*(py-ay)-dy*(px-ax)
                    along=c[i]+t*seg
                    if k not in cand or d<cand[k][1]:cand[k]=(along,d,cr)
        return s,c,cand
    s,c,cand=proc(line)
    tot=len(cand);right=sum(1 for v in cand.values() if v[2]<=0)
    if tot>=6 and right/tot<0.35:
        s,c,cand=proc(line[::-1]);flipped+=1
    lst=sorted((a,k,cr) for k,(a,d,cr) in cand.items())
    # prefer stops on right side; drop left-side stops if a right-side stop is within 80m along
    out=[]
    for a,k,cr in lst:
        if cr>0 and any(abs(a-a2)<80 and cr2<=0 for a2,k2,cr2 in lst):continue
        if out and a-out[-1][0]<40:continue
        out.append((a,k))
    if len(out)<2:warn+=1;continue
    for a,k in out:used.add(k)
    R.append({'n':str(pr['route_number']).strip(),'nm':(pr.get('route_name') or '').strip(),'d':pr['route_direction'],'g':enc(s),'st':[k for a,k in out],'a':[round(a) for a,k in out]})
print('routes',len(R),'skipped',warn,'flipped',flipped,'avg stops',sum(len(r['st']) for r in R)/len(R),file=sys.stderr)
# remap stops
ids=sorted(used);rm={k:i for i,k in enumerate(ids)}
for r in R:r['st']=[rm[k] for k in r['st']]
S=[[round(SP[k][1]*1e5),round(SP[k][0]*1e5),stops[k]['properties']['name'] or 'Bekat'] for k in ids]
# metro lines: merge multi parts
COL={"Chilonzor":'#d7262e',"O'zbekiston":'#1f5fae',"Yunusobod":'#15924a',"halqa":'#f39200'}
ML=[]
for f in metro:
    nm=f['properties']['name_oz'];parts=[[tuple(p[:2]) for p in c] for c in f['geometry']['coordinates']]
    while len(parts)>1:
        a=parts.pop();best=None
        for i,b in enumerate(parts):
            for ra in (False,True):
                for rb in (False,True):
                    A=a[::-1] if ra else a;B=b[::-1] if rb else b
                    d=dist(B[-1],A[0])
                    if best is None or d<best[0]:best=(d,i,B+A)
        parts[best[1]]=best[2];print('merged gap',round(best[0]),file=sys.stderr)
    key=next(k for k in COL if k.lower() in nm.lower())
    short={'Chilonzor':"Chilonzor yo'li","O'zbekiston":"O'zbekiston yo'li","Yunusobod":"Yunusobod yo'li","halqa":"Halqa yo'li"}[key]
    ML.append({'nm':short,'c':COL[key],'g':enc(simplify(parts[0],5))})
# fallback stations from bus stop names
cl={}
for f in stops:
    n=f['properties']['name'] or ''
    if not re.search('metro',n,re.I):continue
    base=re.sub(r'\s*(metrosi|metro)\b.*$','',n,flags=re.I).strip()
    cl.setdefault(base,[]).append(f['geometry']['coordinates'])
FS=[[round(sum(p[1] for p in v)/len(v)*1e5),round(sum(p[0] for p in v)/len(v)*1e5),k] for k,v in cl.items()]
out={'v':1,'date':'2024-09-13','src':'opendata.tashkent.uz','stops':S,'routes':R,'metro':ML,'mstations':FS}
js='window.TRANSIT='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';'
open(sys.argv[1],'w').write(js);print('bytes',len(js),'stops',len(S),'fallback stations',len(FS),file=sys.stderr)
