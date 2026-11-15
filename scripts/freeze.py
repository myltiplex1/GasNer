import json, hashlib, sys, collections, datetime
real=json.load(open('real99_audit_v1.json')); tmpl=json.load(open('templated_v1_draft.json'))
SCHEMA=['MATERIAL','TEMPERATURE','REACTION_TIME','PRECURSOR','PRECURSOR_CONCENTRATION','PRESSURE','PH',
        'SENSOR_RESPONSE','ADSORPTION_ENERGY']
def check(items):
    for it in items:
        for s in it['spans']:
            assert s['label'] in SCHEMA, s
            assert it['text'][s['start']:s['end']]==s['text'], (it.get('id'),s)
        sp=sorted(it['spans'],key=lambda s:s['start'])
        for a,b in zip(sp,sp[1:]): assert a['end']<=b['start'], (it.get('id'),a,b)
r_out=[{'id':f"R{o['n']:02d}",'n':o['n'],'paper_id':o['paper_id'],'source':o['source'],'verification':o['verification'],
        'text':o['text'],'spans':o['proposed_spans'],'record_type':o['record_type'],'change':o['change'],'evidence':o['evidence']} for o in real]
check(r_out); check(tmpl)
# folds by paper_id: greedy, largest paper first, into the currently smallest fold
groups=collections.defaultdict(list)
for o in r_out: groups[o['paper_id']].append(o['id'])
folds=[[] for _ in range(5)]
for pid,ids in sorted(groups.items(),key=lambda kv:(-len(kv[1]),kv[0])):
    min(folds,key=len).extend(ids)
pid_of={o['id']:o['paper_id'] for o in r_out}
for i,f in enumerate(folds):
    tr={pid_of[x] for j,g in enumerate(folds) if j!=i for x in g}
    assert not tr & {pid_of[x] for x in f}
fold_json={'n_folds':5,'grouping':'paper_id','folds':[sorted(f) for f in folds]}
files={'real99_v1.json':r_out,'templated_v1.json':tmpl,'real99_folds_v1.json':fold_json}
man={'version':'v1','created':datetime.date.today().isoformat(),'status':'PENDING SIGN-OFF BY BOTH ANNOTATORS','schema':SCHEMA,'files':{}}
for fn,obj in files.items():
    b=json.dumps(obj,ensure_ascii=False,indent=1).encode(); open('frozen/'+fn,'wb').write(b)
    man['files'][fn]=hashlib.sha256(b).hexdigest()
json.dump(man,open('frozen/MANIFEST.json','w'),indent=1)
print([len(f) for f in folds]); print(json.dumps(man,indent=1))
