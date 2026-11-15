import pandas as pd, ast, re, csv, json, collections, sys
SUB=str.maketrans("₀₁₂₃₄₅₆₇₈₉","0123456789")
df=pd.read_csv(sys.argv[1], quoting=csv.QUOTE_MINIMAL)
df.at[423,'Text']=df.at[423,'Text'].replace('AlCl₃)₃','Al(NO₃)₃')
df.at[323,'Labels']=df.at[323,'Labels'].replace('"PRECURSOR_CONCENTRATION": "0.1 M"','"PRECURSOR_CONCENTRATION": "0.15 M"')
def prep(s):
    s=s.translate(SUB); s=re.sub(r'(\w+)\s*}$', r'\1"}', s); return s.replace('TER":','"PRECURSOR":')
out=[];problems=[];rel=collections.Counter()
for i,(t,l) in enumerate(zip(df.Text,df.Labels)):
    text=t.translate(SUB)
    try: lab=ast.literal_eval(prep(l))
    except Exception as e: problems.append((i,'parse',l)); continue
    spans=[]
    for k,v in lab.items():
        if not v: continue
        k2=k
        if k=='GAS_SENSITIVITY':
            if re.search(r'\b(ppm|ppb)\b',v): rel['ppm response label removed']+=1; continue
            k2='SENSOR_RESPONSE'
            if v.endswith(' ratio'): v=v[:-6]; rel['ratio word dropped']+=1
            elif v.endswith('%'): rel['percentage kept']+=1
        if k=='PH': 
            v2=re.sub(r'^pH\s*','',v)
            if v2!=v: rel['PH word dropped']+=1
            v=v2
        vals=[x.strip() for x in v.split(',')] if ',' in v else [v]
        for vv in vals:
            if k=='PH':
                m=re.search(r'pH\s*('+re.escape(vv)+r')(?!\d)(?!\.\d)',text); st=m.start(1) if m else None
            else:
                ms=[m for m in re.finditer(re.escape(vv),text)
                    if (m.start()==0 or not text[m.start()-1].isalnum()) and (m.end()==len(text) or not text[m.end()].isalnum())]
                if len(ms)>1: problems.append((i,f'{k}={vv!r} occurs {len(ms)}x (first used)',text))
                st=ms[0].start() if ms else None
            if st is None: problems.append((i,f'UNMATCHED {k}={vv!r}',text)); continue
            spans.append({'start':st,'end':st+len(vv),'label':k2,'text':vv})
    out.append({'id':f'T{i:03d}','text':text,'spans':sorted(spans,key=lambda s:s['start'])})
print(len(out),'relabels',dict(rel),'problems',len(problems))
for p in problems[:30]: print(p)
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
