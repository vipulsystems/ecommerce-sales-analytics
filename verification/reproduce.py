"""Independent reference verifier; students perform the work in Excel.
Run: python verification/reproduce.py (requires openpyxl).
The source workbook is never modified.
"""
from pathlib import Path
from openpyxl import load_workbook
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
import csv,json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]
src=ROOT/'data/raw/Ecommerce_Sales_Unclean.xlsx'
out=ROOT/'verification'
w=load_workbook(src,read_only=True,data_only=True)
allrows={s.title:list(s.values) for s in w}
headers=list(allrows['Raw_Sales'][0])
raw=allrows['Raw_Sales'][1:]
def norm(x):return ' '.join(x.split()).casefold() if isinstance(x,str) else ''
def fmt(x):return x.date().isoformat() if isinstance(x,datetime) else x
def join(a):return str(a)
def date(x):
 if isinstance(x,datetime):return x
 if isinstance(x,str):
  for p in ['%d/%m/%Y','%Y-%m-%d','%d-%b-%Y']:
   try:return datetime.strptime(x.strip(),p)
   except ValueError:pass
 return None
def qty(x):
 if isinstance(x,(float,int)) and not isinstance(x,bool):return int(x) if x==int(x) and x>0 else None
 if isinstance(x,str):
  m=re.fullmatch(r'(\d+)\s*(?:pcs|units)',x.strip(),re.I)
  if m and int(m[1])>0:return int(m[1])
 return None
def price(x):
 if isinstance(x,(float,int)) and x>0:return x
 if isinstance(x,str):
  z=re.sub(r'^(?:₹|INR\s*)','',x.strip(),flags=re.I).replace(',','')
  try:
   v=float(z)
   if v>0:return v
  except ValueError:pass
 return None
def disc(x):
 if isinstance(x,str):
  if not re.fullmatch(r'\d+(?:\.\d+)?%',x.strip()):return None
  x=float(x.strip()[:-1])
 elif isinstance(x,float) and 0<x<1:x=round(x*100,8)
 return x if isinstance(x,(float,int)) and 0<=x<=100 else None
loc=allrows['Location_Master'][1:]; city={norm(x[0]):x for x in loc}
state={norm(x[1]):x for x in loc}|{norm(x[3]):x for x in loc}
aliases={'panjim':'panaji','bangalore':'bengaluru','ahemdabad':'ahmedabad','madras':'chennai','cochin':'kochi','bombay':'mumbai','bhubaneshwar':'bhubaneswar','calcutta':'kolkata'}
prod={norm(x[0]):x for x in allrows['Product_Master'][1:]}
reps={norm(x[1]):x[1] for x in allrows['Employees'][1:] if x[2]=='Sales'}
review={(x[0],x[1]):next(z for z in x[2:] if z is not None) for x in allrows['Order_Review'][1:]}
tax={x[0]:x[1] for x in allrows['Tax_Table'][1:]}
def location(d):
 c=city.get(aliases.get(norm(d['City']),norm(d['City'])));s=state.get(norm(d['State']));rg=norm(d['Region'])
 if c and s and c==s:return c,'City and state agree; map region from master'
 if c and s and c!=s:
  if norm(c[2])==rg and norm(s[2])!=rg:return c,'City and region agree; conflicting state corrected from master'
  if norm(s[2])==rg and norm(c[2])!=rg:return s,'State and region agree; conflicting city corrected from master'
  return None,'Unresolved conflicting geography'
 if c and not s and not d['State'] and norm(c[2])==rg:return c,'City and region agree; fill missing state'
 if s and not c and not d['City'] and norm(s[2])==rg:return s,'State and region agree; unique city in case-study master'
 return None,'Unresolved geography'
logs=[]; exceptions=[]; clean=[]; seen=set(); ids=set(); review_used=set(); dupe=0
def change(d,k,v,rule,source,row):
 old=d[k]
 if old!=v or type(old)!=type(v):
  logs.append([row,d['Order_ID'],k,fmt(old),fmt(v),rule,source])
 d[k]=v
for rn,r in enumerate(raw,2):
 d=dict(zip(headers,r)); oid=str(d['Order_ID']).strip().upper()
 if r in seen:
  dupe+=1;logs.append([rn,oid,'ROW', 'Exact repeated record','Excluded','R01 exact duplicate','Raw_Sales identical row']);continue
 seen.add(r)
 if oid in ids:
  exceptions.append([rn,oid,'Conflicting normalized ID']);continue
 change(d,'Order_ID',oid,'R02 normalize ID','Raw_Sales',rn);ids.add(oid)
 for k,fun in [('Order_Date',date),('Quantity',qty),('Unit_Price',price),('Discount_%',disc),('Customer_Name',lambda x:' '.join(x.split()) if isinstance(x,str) and x.strip() else None)]:
  v=fun(d[k])
  if (oid,k) in review:
   v=review[(oid,k)]; review_used.add((oid,k));rule='R03 verified correction';source='Order_Review'
  else:
   rule='R04 normalize type / whitespace';source='Raw_Sales; case-study conversion rules'
  change(d,k,v,rule,source,rn)
 p=prod.get(norm(d['Product']))
 if p:change(d,'Product',p[0],'R05 product mapping','Product_Master',rn);change(d,'Category',p[1],'R05 category mapping','Product_Master',rn)
 else:exceptions.append([rn,oid,'Unmapped product']);continue
 rep=reps.get(norm(d['Sales_Rep']))
 if rep:change(d,'Sales_Rep',rep,'R06 approved rep','Employees',rn)
 else:exceptions.append([rn,oid,'Unmapped sales representative']);continue
 l,rule=location(d)
 if not l:exceptions.append([rn,oid,rule]);continue
 for k,v in zip(['City','State','Region'],l[:3]):change(d,k,v,'R07 '+rule,'Location_Master; source corroboration',rn)
 if any(d[k] is None for k in headers) or not re.fullmatch(r'ORD\d+',oid) or not isinstance(d['Order_Date'],datetime) or d['Order_Date'].year not in (2024,2025) or not qty(d['Quantity']) or not price(d['Unit_Price']) or disc(d['Discount_%']) is None:
  exceptions.append([rn,oid,'Required field invalid or missing']);continue
 clean.append([d[k] for k in headers])
clean.sort(key=lambda r:r[0])
# Metrics: decimal, per-order rounding to paise. Sample tax is not used for net sales.
def money(n):return Decimal(str(n)).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)
rows=[]
for a in clean:
 d=dict(zip(headers,a));gross=money(Decimal(str(d['Quantity']))*Decimal(str(d['Unit_Price'])));discount=money(gross*Decimal(str(d['Discount_%']))/100);net=gross-discount;tx=money(net*Decimal(str(tax[d['Category']]))); 
 rows.append([fmt(x) for x in a]+[float(gross),float(discount),float(net),tax[d['Category']],float(tx),float(net+tx),d['Order_Date'].year,d['Order_Date'].month,d['Order_Date'].strftime('%Y-%m')])
fields=headers+['Gross_Sales','Discount_Amount','Net_Sales','Tax_Rate','Tax_Amount','Invoice_Total','Year','Month','Year_Month']
def sum_money(a,i):return round(sum(x[i] for x in a),2)
def summary(a):
 return {'orders':len(a),'units':sum(x[7] for x in a),'gross':sum_money(a,13),'discount':sum_money(a,14),'net':sum_money(a,15),'aov':round(sum_money(a,15)/len(a),2) if a else None}
groups={}
for name,i in [('region',2),('state',10),('category',5),('product',6),('rep',3),('year',19),('month',21)]:
 g=defaultdict(list)
 for a in rows:g[a[i]].append(a)
 groups[name]=[{'key':str(k),**summary(v)} for k,v in sorted(g.items(),key=lambda kv:(-summary(kv[1])['net'],str(kv[0])))]

# Profile on raw as supplied. Noncanonical includes type, whitespace, invalid value, or mapping mismatch.
def bad(d,k):
 x=d[k]
 if x is None or x=='':return False
 if k=='Order_ID':return not (isinstance(x,str) and re.fullmatch(r'ORD\d+',x))
 if k=='Order_Date':return not (isinstance(x,datetime) and x.year in (2024,2025))
 if k=='Region':
  l,_=location(d);return l is None or x!=l[2]
 if k=='Sales_Rep':return reps.get(norm(x))!=x
 if k=='Customer_Name':return not isinstance(x,str) or x!=' '.join(x.split())
 if k=='Category':return norm(d['Product']) not in prod or prod[norm(d['Product'])][1]!=x
 if k=='Product':return norm(x) not in prod or prod[norm(x)][0]!=x
 if k=='Quantity':return not isinstance(x,int) or x<=0
 if k=='Unit_Price':return not isinstance(x,(float,int)) or x<=0
 if k=='Discount_%':return not isinstance(x,(int,float)) or disc(x) is None or (isinstance(x,float) and 0<x<1)
 if k in ('State','City'):
  l,_=location(d);return l is None or x!=l[1 if k=='State' else 0]
 return False
profile=[]
for i,k in enumerate(headers):
 missing=sum(x[i] is None or x[i]=='' for x in raw)
 invalid=sum(bad(dict(zip(headers,x)),k) for x in raw)
 profile.append([k,missing,len(set(x[i] for x in raw if x[i] is not None and x[i]!='')),invalid,round(missing/len(raw),8)])
missing_cells=sum(x[1] for x in profile);invalid_cells=sum(x[3] for x in profile)
def raw_map_mismatch(d):
 return not (d['City'] in [x[0] for x in loc] and any((d['City'],d['State'],d['Region'])==x[:3] for x in loc))
mismatch=sum(raw_map_mismatch(dict(zip(headers,x))) or prod.get(norm(x[6]),[None,None])[1]!=x[5] or x[3] not in reps.values() for x in raw)
# Independent checks and multiple-filter expected results
tests=[]
def test(id,criterion,actual,expected):
 tests.append([id,criterion,str(actual),str(expected),'PASS' if actual==expected else 'FAIL'])
test('DQ-01','Raw rows = clean + duplicates + exceptions',len(raw),len(rows)+dupe+len(exceptions))
test('DQ-02','Clean IDs are unique',len(set(x[0] for x in rows)),len(rows))
test('DQ-03','Missing required cells',sum(v is None or v=='' for a in rows for v in a[:13]),0)
test('DQ-04','Commercial range violations',sum(x[7]<=0 or x[8]<=0 or not 0<=x[9]<=100 for x in rows),0)
test('DQ-05','Location mapping mismatches',sum(raw_map_mismatch(dict(zip(headers,x[:13]))) for x in rows),0)
test('DQ-06','Product/category mismatches',sum(prod[norm(x[6])][1]!=x[5] for x in rows),0)
test('DQ-07','Approved sales rep exceptions',sum(x[3] not in reps.values() for x in rows),0)
test('DQ-08','Review evidence consumed',len(review_used),len(review))
test('DQ-09','Gross less discounts equals net',round(summary(rows)['gross']-summary(rows)['discount'],2),summary(rows)['net'])
test('DQ-10','Revenue rollup by category',round(sum(x['net'] for x in groups['category']),2),summary(rows)['net'])
test('DQ-11','Revenue rollup by state',round(sum(x['net'] for x in groups['state']),2),summary(rows)['net'])
filters=[]
for y,r,s,c in [('All','All','All','All'),('2024','All','All','All'),('2025','All','All','All'),('All','West','All','All'),('All','All','Goa','All'),('All','All','All','Electronics'),('2025','West','Goa','Electronics'),('2024','East','Goa','Furniture'),('All','All','All','All')]:
 a=[x for x in rows if (y=='All' or str(x[19])==y) and (r=='All' or x[2]==r) and (s=='All' or x[10]==s) and (c=='All' or x[5]==c)]
 filters.append([y,r,s,c,*[summary(a)[k] for k in ('net','orders','units','discount','aov')]])
result={'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'raw_count':len(raw),'duplicates':dupe,'exceptions':exceptions,'missing_cells':missing_cells,'invalid_cells':invalid_cells,'raw_reference_mismatches':mismatch,'review_count':len(review),'review_used':len(review_used),'clean':summary(rows),'groups':groups,'profile':profile,'logs':logs,'tests':tests,'filters':filters,'columns':fields,'rows':rows,'references':{k:[[fmt(v) for v in a] for a in b] for k,b in allrows.items() if k!='Raw_Sales'}}
def write_csv(p,h,rs):
 with open(p,'w',newline='',encoding='utf-8-sig') as f:
  a=csv.writer(f);a.writerow(h);a.writerows(rs)
write_csv(ROOT/'data/processed/Clean_Sales.csv',fields,rows)
write_csv(ROOT/'docs/Cleaning_Log.csv',['Source_Excel_Row','Order_ID','Field','Before','After','Rule','Evidence'],logs)
exception_detail=[]
for rn,oid,reason in exceptions:
 a=raw[rn-2]
 q=qty(a[7]);p=price(a[8]);di=disc(a[9])
 for k,v in [('Quantity',q),('Unit_Price',p),('Discount_%',di)]:
  if (oid,k) in review:
   if k=='Quantity':q=review[oid,k]
   elif k=='Unit_Price':p=review[oid,k]
   else:di=review[oid,k]
 exposure=float(money(Decimal(str(q))*Decimal(str(p)))-money(Decimal(str(q))*Decimal(str(p))*Decimal(str(di))/100)) if all(v is not None for v in (q,p,di)) else None
 exception_detail.append([rn,oid,reason,a[2],a[10],a[11],exposure,'Open','Project lead / data owner confirmation required'])
result['exception_detail']=exception_detail
result['excluded_net_exposure']=sum(x[6] or 0 for x in exception_detail)
write_csv(ROOT/'docs/Exceptions_Register.csv',['Source_Excel_Row','Order_ID','Exception','Raw_Region','Raw_State','Raw_City','Potential_Net_Sales_INR','Status','Next_Action'],exception_detail)
write_csv(ROOT/'docs/Column_Profile.csv',['Field','Missing','Distinct_nonblank','Noncanonical_nonblank','Missing_rate'],profile)
write_csv(ROOT/'docs/Data_Validation_Results.csv',['Test_ID','Test','Actual','Expected','Result'],tests)
write_csv(ROOT/'docs/Filter_Test_Expected.csv',['Year','Region','State','Category','Net_Sales','Orders','Units','Discount','AOV'],filters)
(out/'computed_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:result[k] for k in ['raw_count','duplicates','exceptions','missing_cells','invalid_cells','raw_reference_mismatches','review_count','review_used','clean','tests','filters']},indent=2))
print('logs',len(logs),'groups top',[(k,v[0]) for k,v in groups.items()])
assert all(t[-1]=='PASS' for t in tests) and len(raw)==len(rows)+dupe+len(exceptions)
