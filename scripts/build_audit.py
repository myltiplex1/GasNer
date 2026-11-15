import json, re, csv, hashlib, sys
rows = json.load(open(sys.argv[1]))
SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
FULLTEXT = {
 26:"The TiO2/MoSe2 sensor exhibited high sensitivity to SO2; the response to 100 ppm of SO2 reached as high as 59.3, with a significantly shorter response and recovery time (15 s/13 s), as well as excellent repeatability, selectivity, and long-term stability.",
 86:"In this study, we developed a feasible hydrothermal technique for the synthesis of a hierarchical dendritic CuO/Co3O4 nanowire heterostructure, which exhibits a strong affinity for ethylene glycol (EG) adsorption.",
 87:"Various nanocomposites such as Mxene/GO, Mxene/ZnO, Mxene/CuO, Mxene/GO/ZnO, Mxene/GO/CuO, Mxene/ZnO/CuO, and Mxene/GO/ZnO/CuO were synthesized via the hydrothermal method and used as NH3 sensing materials in room-temperature gas sensors.",
 88:"In this paper, we report on a facile hydrothermal approach combined with a subsequent annealing process for the controllable synthesis of a single-crystalline WO3\u2013rGO porous nanocomposite.",
 90:"NiO/ZnO p\u2013n heterostructures were successfully synthesized by using a hydrothermal method followed by calcination.",
 93:"V2O5 nanowires decorated with SnO2 nanoparticles are prepared by two-step mild hydrothermal reaction, and the gas sensor device is fabricated by coating the nanowires as a thick film on the alumina tube.",
 98:"In this paper, the pure WO3 and CeO2-modified WO3 nanocubes were prepared by a simple hydrothermal method, and their gas-sensing characteristics in dry and humid atmospheres were investigated.",
}
TEXTFIX = {26:"restored the full published sentence (record had been cut short)",86:"restored the full published sentence (record had been cut short)",
 87:"restored the full published sentence (record had been cut short)",93:"restored the full published sentence (record had been cut short)",
 98:"restored the full published sentence (record had been cut short)",88:"restored the source's en dash in WO3\u2013rGO",90:"restored the source's en dash in p\u2013n",
 30:"replaced with the matching abstract sentence"}
RECORD_TYPE = {25:"passage of three consecutive sentences"}
NEW30 = ("The experimental tests showed that the Rb-loaded ZnO/In2O3 sensor achieved an excellent response "
         "value of 24.2 for 1 ppm NO2, with response and recovery times of 55 and 21 s, respectively.")
M,T,R,P,PC,PH,G,A,PR = "MATERIAL","TEMPERATURE","REACTION_TIME","PRECURSOR","PRECURSOR_CONCENTRATION","PH","SENSOR_RESPONSE","ADSORPTION_ENERGY","PRESSURE"
# Proposed labels under the recommended guide (None = keep original)
prop = {
 4:[(M,"CeO2-doped SnO2"),(P,"SnCl2·2H2O"),(P,"Ce(NO3)3·6H2O")],
 5:[(M,"CeO2-SnO2"),(G,"252.2")],
 8:[(G,"53.6")], 9:[(G,"53.6"),(G,"38.3"),(G,"17.0")],
 13:[(G,"3.4")], 14:[(G,"59.9")],
 15:[(P,"Na2WO4 · 2H2O"),(PH,"1.")],
 16:[(T,"120°C"),(T,"160°C"),(T,"200°C"),(R,"12 h")],
 17:[(G,v) for v in ["7.98","17.89","18.21","31.45","40.55","66.22"]],
 18:[(G,"17.48")], 19:[(T,"200°C"),(G,"17.89")],
 20:[(M,"ZnO"),(A,"−0.746 eV"),(A,"−0.279 eV")],
 21:[(M,"Sn-doped ZnO"),(A,"−0.438 eV"),(A,"−1.105 eV")],
 22:[(M,"Sn-doped ZnO"),(A,"−0.187 eV")],
 26:[(M,"TiO2/MoSe2"),(G,"59.3")],
 28:[(G,"10.9"),(G,"4 ±")],
 30:[(M,"Rb-loaded ZnO/In2O3"),(G,"24.2")],
 34:[(PH,"10")], 35:[(M,"n-ZnO/p-NiO")],
 36:[(P,"H2PtCl6·6H2O"),(PH,"7.0")],
 37:[(M,"CuO/ZnO")], 38:[(M,"N-doped NiO")], 42:[(M,"hematite"),(M,"α-Fe2O3")], 47:[(PR,"25 atm")],
 44:[(G,"50.6")], 46:[(M,"indium oxide"),(M,"In2O3")], 48:[(A,"2.62"),(A,"0.16 eV")],
 49:[(M,"In2O3")], 50:[(M,"ZnO-Pt/Ru")], 51:[(G,"3.3")], 53:[],
 54:[(M,"NiO"),(M,"ZnO")], 55:[(M,"CuO")], 58:[(M,"WO3")], 59:[(M,"copper oxide")],
 60:[(M,"pCNH decorated Co3O4"),(M,"Co3O4/pCNH")], 61:[(M,"Co3O4")], 64:[(M,"In2O3")], 67:[(M,"ZnO")], 68:[], 69:[(M,"Copper-Oxide"),(M,"CuO")],
 72:[(M,"V2CTx")], 73:[(M,"SnO2"),(M,"NiO")], 76:[(M,"ZnO")], 77:[(M,"SnO2")],
 78:[(M,"α-Fe2O3")], 79:[(M,"CuO")], 80:[(M,"In2O3")], 81:[(M,"PbSnS"),(M,"SnO2")],
 82:[(M,"SnO2")], 84:[(M,"Pd-doped rGO/ZnO-SnO2")], 85:[(M,"CuO")], 86:[(M,"CuO/Co3O4")],
 87:[(M,v) for v in ["Mxene/GO","Mxene/ZnO","Mxene/CuO","Mxene/GO/ZnO","Mxene/GO/CuO","Mxene/ZnO/CuO","Mxene/GO/ZnO/CuO"]],
 88:[(M,"WO3\u2013rGO")], 66:[(M,"nickel ferrite"),(M,"NiFe2O4")], 89:[(M,"WO3 decorated TiO2")], 90:[(M,"NiO/ZnO")], 91:[(M,"SnO2")],
 92:[(M,"ZnO")], 93:[(M,"V2O5"),(M,"SnO2")], 94:[(M,"N-doped tin oxide")], 95:[(M,"SnO2")],
 96:[(M,"ZnFe2O4"),(M,"ZnO")], 97:[(M,"ZnO")], 98:[(M,"WO3"),(M,"CeO2-modified WO3")], 99:[(M,"SnO2"),(M,"ZnO")],
}
why = {
 4:"MATERIAL widened to full name; second precursor Ce(NO3)3·6H2O was unlabelled",
 5:"310 °C is operating temperature (not synthesis); GAS_SENSITIVITY = response value",
 8:"275 °C is operating temperature; GAS_SENSITIVITY = response value",
 9:"275 °C is operating temperature; three response values were unlabelled",
 13:"GAS_SENSITIVITY = response value, not gas concentration", 14:"span trimmed to the response value",
 15:"3 M is the HCl concentration, not a precursor; pH 1 was unlabelled",
 16:"'160°C and 200°C' was one span covering two values; now one span per value",
 17:"bare numbers matched the wrong places; GAS_SENSITIVITY = the six response values",
 18:"185°C is operating temperature; response value 17.48", 19:"200°C is the synthesis temperature (was missed); 185°C is operating",
 20:"second adsorption energy (−0.279 eV) was unlabelled", 21:"'and' span split into two values; material added",
 22:"material added", 26:"material is the TiO2/MoSe2 composite; response value 59.3",
 28:"150 °C is operating temperature; response values 10.9 and 4", 30:"sentence wording did not match the source; replaced with the abstract sentence",
 34:"PH = numeric value only", 35:"MATERIAL without morphology word", 36:"NaOH and its 1 mol/L are not a metal precursor",
 37:"MATERIAL without morphology word", 38:"MATERIAL without morphology word", 42:"name and formula labelled as two mentions", 47:"'~' excluded from the span",
 44:"300 °C is operating temperature", 46:"name and formula labelled as two mentions", 48:"'2.62 eV' does not occur; label '2.62' and '0.16 eV'",
 49:"'500 ppb ethanol' is a concentration, not a response value; removed", 50:"'25-50 ppm H2S' is a concentration, not a response value; 198 °C is operating",
 51:"ZnO does not occur in the sentence; 330 °C is operating", 53:"Pd-ZnO does not occur; 230 °C is operating; no entities remain (negative example)",
 54:"'NiO/ZnO' does not occur; two separate materials", 55:"MATERIAL without morphology word", 58:"MATERIAL without morphology word",
 59:"MATERIAL without morphology word", 60:"both mentions labelled; first keeps its modifier (pCNH decorated Co3O4)", 61:"glucose is an additive, not a metal precursor", 64:"MATERIAL without morphology word",
 67:"500 °C / 2 h is calcination, not hydrothermal synthesis", 68:"SnO2/ZnO does not occur; no entities remain",
 69:"name and formula labelled as two mentions", 72:"V2CTx is the synthesised material, not a precursor", 73:"non-contiguous composite; two separate materials",
 76:"MATERIAL without morphology word", 77:"MATERIAL without morphology word", 78:"MATERIAL without morphology word",
 79:"MATERIAL without morphology word", 80:"MATERIAL without morphology word", 81:"'PbSnS/SnO2' does not occur; two separate materials",
 82:"MATERIAL without morphology word", 84:"500 °C / 2 h is calcination", 85:"MATERIAL without morphology word",
 86:"MATERIAL without morphology word", 87:"Mxene/GO was unlabelled", 88:"MATERIAL without morphology word",
 89:"MATERIAL without morphology word", 90:"MATERIAL without morphology word", 91:"biuret is an additive, not a metal precursor",
 92:"MATERIAL without morphology word", 93:"MATERIAL without morphology word; two materials", 66:"chemical name labelled as a second mention ('inverse spinel' is a structural descriptor and is left out)",
 95:"MATERIAL without morphology word", 96:"'ZnFe2O4/ZnO nanoheterostructures' does not occur; two separate materials",
 97:"MATERIAL without morphology word", 98:"pure WO3 and CeO2-modified WO3 kept as separate mentions", 99:"'SnO2 nanoparticles' does not occur; two separate materials",
}
EVID = {25: 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11721998/ (Section 2.2)', 26: 'https://www.mdpi.com/2079-4991/15/1/25 (abstract)', 27: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7221834 (Section 2.1, PDF copy)', 28: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7221834 (Section 3.2, PDF copy)', 29: 'https://www2.mdpi.com/1424-8220/11/11/10603 (Section 2)', 30: 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11359272/ (abstract)', 85: 'https://pubs.rsc.org/en/Content/ArticleLanding/2014/RA/C4RA09083G (abstract)', 86: 'https://pure.ecnu.edu.cn/en/publications/boosting-ethylene-glycol-sensing-performance-with-dendritic-hiera/ (abstract)', 87: 'https://peeref.com/works/27895051 (abstract)', 88: 'https://pubs.rsc.org/is/content/articlehtml/2017/ra/c6ra28379a (abstract)', 89: 'https://pubs.rsc.org/en/content/articlehtml/2016/ra/c6ra09195d (abstract)', 90: 'https://pubs.rsc.org/en/content/articlehtml/2016/ra/c6ra19520b (abstract)', 91: 'https://pubs.rsc.org/en/content/articlehtml/2014/ra/c4ra03121k (abstract)', 92: 'https://pubs.rsc.org/en/content/articlehtml/2015/ra/c5ra00581g (abstract)', 93: 'https://pubs.rsc.org/en/content/getauthorversionpdf/C5RA00530B (abstract)', 94: 'https://pubs.rsc.org/en/content/articlehtml/2024/en/d3en00679d (abstract)', 95: 'https://pubs.rsc.org/en/content/articlehtml/2015/ra/c5ra22755k (abstract)', 96: 'https://pubs.rsc.org/en/content/articlehtml/2015/ra/c4ra14033h (abstract)', 97: 'https://pubs.rsc.org/en/content/articlepdf/2014/nr/c3nr04519f (abstract)', 98: 'https://pubs.rsc.org/en/content/articlepdf/2024/ra/d4ra01862a (abstract)', 99: 'https://pubs.rsc.org/en/content/articlehtml/2015/ra/c4ra12747a (abstract)'}
verif = {**{n:"confirmed verbatim against source" for n in [25,26,27,28,29]+list(range(85,100))},
         30:"wording differs from source; replaced with abstract sentence"}
def bound(t,s,e):
    ok=lambda c: not (c.isalnum() or c in "/-·")
    after_ok = e==len(t) or ok(t[e]) or (t[e]=='-' and e+1<len(t) and t[e+1].islower() and t[e+1:e+7]!='doped')
    return (s==0 or ok(t[s-1])) and after_ok
def spans(text, items):
    cands=[]
    for lab,v in items:
        found=False
        for m in re.finditer(re.escape(v), text):
            s,e=m.start(),m.end()
            if v.endswith(" ±"): e-=2
            if v.endswith("."): e-=1
            if bound(text,s,e): cands.append((s,e,lab)); found=True
        if not found: raise ValueError(f"UNMATCHED: {v!r} in {text!r}")
    cands.sort(key=lambda x:-(x[1]-x[0])); out=[]
    for c in cands:
        if all(c[1]<=o[0] or c[0]>=o[1] for o in out): out.append(c)
    return sorted(out)
out=[]
for r in rows:
    n=r['n']; text=(NEW30 if n==30 else FULLTEXT.get(n, r['text_norm']))
    items = prop[n] if n in prop else [(sp['label'],sp['value']) for sp in r['spans']]
    sp = spans(text, items)

    out.append({'n':n,'paper_id':r['paper_id'],'source':r['source'],'text':text,
                'verification': verif.get(n, "marked verified=True in the original batch; not re-checked in this audit" if r['verified'] is True else str(r['verified'])),
                'original_labels':"; ".join(f"{s['label']}={s['value']}" for s in r['spans']),
                'proposed_spans':[{'start':s,'end':e,'label':l,'text':text[s:e]} for s,e,l in sp],
                'change': "; ".join(x for x in [TEXTFIX.get(n), why.get(n)] if x) or "no change", 'label_change': n in why, 'text_change': n in TEXTFIX, 'record_type': RECORD_TYPE.get(n,'single sentence'), 'evidence': EVID.get(n,'')})
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
with open(sys.argv[3],'w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['n','paper_id','record_type','source','verification','evidence_checked','text','original_labels','proposed_labels','label_change','text_change','change'])
    for o in out:
        w.writerow([o['n'],o['paper_id'],o['record_type'],o['source'],o['verification'],o['evidence'],o['text'],o['original_labels'],
                    "; ".join(f"{s['label']}={s['text']} [{s['start']}:{s['end']}]" for s in o['proposed_spans']),'yes' if o['label_change'] else 'no','yes' if o['text_change'] else 'no',o['change']])
import collections
c=collections.Counter(s['label'] for o in out for s in o['proposed_spans'])
print('label changes',sum(o['label_change'] for o in out),'text changes',sum(o['text_change'] for o in out),'entities',sum(c.values()),dict(c))
print('sha256',hashlib.sha256(open(sys.argv[2],'rb').read()).hexdigest()[:16])
