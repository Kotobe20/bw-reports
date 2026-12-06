import json,glob,statistics as st
from datetime import datetime as D
from collections import defaultdict,Counter
def p(x):return D.fromisoformat(x)
def rows(prefix):
    out=[]
    for f in sorted(glob.glob(prefix+'[0-9]*.json')):
        out+=json.load(open(f))['data']
    return out
calls=rows('calls');sms=rows('sms')
print(len(calls),len(sms))
leads={l['id']:l for l in json.load(open('leads_all.json'))}
firstcall={};firstsms={};answered={}
for c in calls:
    if c.get('direction')!='outbound':continue
    t=p(c['date_created']);l=c['lead_id']
    if l not in firstcall or t<firstcall[l]:firstcall[l]=t
for s in sms:
    if s.get('direction')!='outbound' or s.get('status')!='sent':continue
    t=p(s['date_created']);l=s['lead_id']
    if l not in firstsms or t<firstsms[l]:firstsms[l]=t
cut=p('2026-11-22T00:00:00+00:00')
res=[]
for i,l in leads.items():
    t0=p(l['date_created'])
    if t0<cut: continue
    n=l.get('display_name','').lower()
    if 'test' in n: continue
    fc=firstcall.get(i);fs=firstsms.get(i)
    res.append((i,t0,(fc-t0).total_seconds()/60 if fc else None,(fs-t0).total_seconds()/60 if fs else None))
print('new leads since Nov22',len(res))
ca=[r[2] for r in res if r[2] is not None and r[2]>=0];sa=[r[3] for r in res if r[3] is not None and r[3]>=0]
print('first call: leads',len(ca),'median min',round(st.median(ca),1),'<=1min',sum(1 for x in ca if x<=1),'<=5',sum(1 for x in ca if x<=5),'<=60',sum(1 for x in ca if x<=60))
print('first sms: leads',len(sa),'median',round(st.median(sa),1),'<=1',sum(1 for x in sa if x<=1),'<=5',sum(1 for x in sa if x<=5))
print('no outbound call at all',sum(1 for r in res if r[2] is None),'no sms',sum(1 for r in res if r[3] is None))
anyc=[min(x for x in (r[2],r[3]) if x is not None and x>=0) for r in res if any(x is not None and x>=0 for x in (r[2],r[3]))]
print('first touch any',len(anyc),'median',round(st.median(anyc),1),'<=1',sum(1 for x in anyc if x<=1),'<=5',sum(1 for x in anyc if x<=5),'>60',sum(1 for x in anyc if x>60),'>1440',sum(1 for x in anyc if x>1440))
print('never touched',len(res)-len(anyc))
h=Counter((r[1].hour-5)%24 for r in res);print(sorted(h.items()))

# --- extras: out-of-hours share and booked rate by first-touch speed ---
oh=sum(1 for r in res if not (8<=((r[1].hour-5)%24)<20))
print('created outside 8a-8p ET',oh,'of',len(res),round(100*oh/len(res)))
def bucket(m):
    return '<=5min' if m<=5 else '5-60min' if m<=60 else '1-24h' if m<=1440 else '>24h'
from collections import defaultdict
b=defaultdict(lambda:[0,0])
for r in res:
    l=leads[r[0]]
    cands=[x for x in (r[2],r[3]) if x is not None and x>=0]
    if not cands: continue
    k=bucket(min(cands)); b[k][0]+=1
    if str(l['custom'].get('In-home appt booked?','')).lower()=='yes': b[k][1]+=1
for k in ['<=5min','5-60min','1-24h','>24h']: print(k,b[k][0],'booked',b[k][1],round(100*b[k][1]/max(1,b[k][0]),1))
# first CALL speed buckets (human dial) vs booked
b2=defaultdict(lambda:[0,0])
for r in res:
    if r[2] is None or r[2]<0: continue
    k=bucket(r[2]); b2[k][0]+=1
    if str(leads[r[0]]['custom'].get('In-home appt booked?','')).lower()=='yes': b2[k][1]+=1
for k in ['<=5min','5-60min','1-24h','>24h']: print('call',k,b2[k][0],'booked',b2[k][1],round(100*b2[k][1]/max(1,b2[k][0]),1))

conv=set()
for c in calls:
    if c.get('direction')=='outbound' and (c.get('duration') or 0)>=30: conv.add(c['lead_id'])
newids={r[0] for r in res}
print('new leads with a >=30s outbound call (Close-logged):',len(newids&conv),'of',len(newids),round(100*len(newids&conv)/len(newids),1))
inb=set(c['lead_id'] for c in calls if c.get('direction')=='inbound')
print('new leads with any inbound call',len(newids&inb))
ext=sum(1 for c in calls if c.get('source')=='External'); print('external calls',ext,'of',len(calls))

first_conv={}
for c in calls:
    if c.get('direction')=='outbound' and (c.get('duration') or 0)>=30:
        t=p(c['date_created']);l=c['lead_id']
        if l not in first_conv or t<first_conv[l]: first_conv[l]=t
w10=sum(1 for r in res if r[0] in first_conv and 0<=(first_conv[r[0]]-r[1]).total_seconds()/60<=10)
w60=sum(1 for r in res if r[0] in first_conv and 0<=(first_conv[r[0]]-r[1]).total_seconds()/60<=60)
print('live convo (>=30s) within 10 min:',w10,round(100*w10/len(res),1),'% ; within 60 min:',w60,round(100*w60/len(res),1))
