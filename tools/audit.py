#!/usr/bin/env python3
"""Offline catalog and evidence-ledger utilities (Python 3.9+). No scanning or network."""
import argparse, csv, json, sys, pathlib, collections
ROOT=pathlib.Path(__file__).resolve().parents[1]
FIELDS=['control_id','component','environment','flow','method','acceptance','status','evidence','finding_ids','limitation','next_action']
STATUSES=('PASS','FAIL','PARTIAL','NOT TESTED','NOT APPLICABLE')
CAT_FIELDS={'id','domain','domain_title','agent','control','verification','acceptance','evidence_gate','references','mapping','origin'}
def catalog():
    rows=json.loads((ROOT/'catalog/controls.json').read_text(encoding='utf-8'))
    assert len(rows)==665, 'Unexpected control count for release 1.0'
    assert len({c['id'] for c in rows})==len(rows), 'Duplicate IDs'
    assert len({c['control'].casefold().strip() for c in rows})==len(rows),'Duplicate requirement text'
    for c in rows:
        assert CAT_FIELDS <= c.keys() and all(c[k] for k in CAT_FIELDS), f'Incomplete control: {c.get("id")}'
        assert c['id'].startswith(c['domain']+'-')
        assert (ROOT/'agents'/f"{c['agent']}.md").is_file()
        assert (ROOT/'checklists'/f"{c['domain'].lower()}.md").is_file()
    with (ROOT/'catalog/controls.csv').open(encoding='utf-8',newline='') as f:
        csv_rows=list(csv.DictReader(f))
    assert [r['id'] for r in csv_rows]==[c['id'] for c in rows], 'CSV IDs/order mismatch'
    return rows
def init_ledger(path,components,environment):
    path=pathlib.Path(path)
    if not components or len(set(components))!=len(components) or any(not c.strip() for c in components):
        raise ValueError('Provide nonempty unique component IDs.')
    with path.open('x',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader()
        for component in components:
            for c in catalog():
                w.writerow({'control_id':c['id'],'component':component,'environment':environment,'flow':'inventory-pending','method':'','acceptance':'','status':'NOT TESTED','limitation':'Not evaluated; scope and acceptance pending'})
def validate(path):
    ids={c['id'] for c in catalog()}; errors=[]; counts=collections.Counter(); domains=collections.defaultdict(collections.Counter); seen=set(); keys=set()
    with pathlib.Path(path).open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if not reader.fieldnames or not set(FIELDS)<=set(reader.fieldnames):
            raise ValueError('Missing required ledger columns')
        for n,r in enumerate(reader,2):
            def err(s): errors.append(f'line {n}: {s}')
            if None in r or any(r.get(k) is None for k in FIELDS): err('malformed CSV row'); continue
            r={k:r[k].strip() for k in FIELDS}; cid=r['control_id']; status=r['status']
            if cid not in ids:err('unknown control ID')
            seen.add(cid); key=(cid,r['component'],r['environment'],r['flow'])
            if not all(key):err('missing scope instance field')
            if key in keys:err('duplicate scope instance')
            keys.add(key)
            if status not in STATUSES:err('invalid status');continue
            counts[status]+=1;domains[cid.split('-')[0]][status]+=1
            if status in ('PASS','FAIL'):
                if not all(r[k] for k in ('method','acceptance','evidence')):err('PASS/FAIL require method, acceptance and evidence')
                if r['flow']=='inventory-pending':err('resolve scope before PASS/FAIL')
            if status=='FAIL' and not r['finding_ids']:err('FAIL requires finding IDs')
            if status in ('PARTIAL','NOT TESTED','NOT APPLICABLE') and not r['limitation']:err('limitation/reason required')
            if status=='PARTIAL' and not r['evidence']:err('PARTIAL requires partial evidence; otherwise NOT TESTED')
            if status=='NOT APPLICABLE' and r['flow']=='inventory-pending':err('resolve scope before NOT APPLICABLE')
    absent=ids-seen
    if absent: errors.append(f'{len(absent)} catalog IDs absent: '+', '.join(sorted(absent)))
    applicable=sum(counts[s] for s in STATUSES if s!='NOT APPLICABLE')
    def pct(n):return round(100*n/applicable,2) if applicable else None
    return {'valid':not errors,'errors':errors,'catalog_ids_present':len(ids&seen),'instance_counts':{s:counts[s] for s in STATUSES},'by_domain':{d:dict(v) for d,v in sorted(domains.items())},'assessed_pct':pct(counts['PASS']+counts['FAIL']+counts['PARTIAL']),'definitive_pct':pct(counts['PASS']+counts['FAIL']),'verified_pass_pct':pct(counts['PASS']),'limitations':'Structural validation only; does not validate truth/quality of evidence, component exhaustiveness, CVSS, security or readiness.'}
def main():
    p=argparse.ArgumentParser(description=__doc__);subs=p.add_subparsers(dest='command',required=True)
    subs.add_parser('validate-catalog')
    i=subs.add_parser('init');i.add_argument('output');i.add_argument('--component',action='append',required=True);i.add_argument('--environment',default='local-source')
    v=subs.add_parser('validate-ledger');v.add_argument('ledger')
    a=p.parse_args()
    try:
        if a.command=='validate-catalog':
            rows=catalog(); print(json.dumps({'controls':len(rows),'domains':len({c['domain'] for c in rows})},indent=2));return 0
        if a.command=='init':init_ledger(a.output,a.component,a.environment);print('Created untested ledger:',a.output);return 0
        result=validate(a.ledger);print(json.dumps(result,indent=2));return 0 if result['valid'] else 2
    except (OSError,ValueError,AssertionError,KeyError) as e:
        print(f'Error: {e}',file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
