# Draft a licence for an account F agent (cl-6.licence-to-operate gen 1). Writes a DRAFT only: state "draft".
# It reads files you point it at (a key file and the ABP lines file); it runs no network call and no git push.
# usage: python3 -I draft_licence.py <agent-json> <outdir>
import json,sys,hashlib,subprocess,datetime,os
spec=json.load(open(sys.argv[1])); out=sys.argv[2]
SHARED="SHA256:32dP45eSMmVSt/G/CGvcxl/P+MO3Nwj9xeTh/GSA2wc"   # the shared platform signer, full fingerprint from cl-6.security (5e762c8)
T=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
lic={
 "schema":"lto.licence/2-f-draft",
 "licence_id":f"cl-6/{spec['agent']}/"+("gen%s"%spec['generation'] if str(spec['generation']).isdigit() else "gen-unset"),
 "state":"draft",
 "drafted_at":T,
 "agent":{"id":spec['agent'],"generation":spec['generation'],"session_id":spec['session_id'],"cell":spec['cell']},
 "issuer":{"id":"cl-6.licence-to-operate@PrompTugal.dinis","generation":1,"session_id":"session_016CrbJLamCiQ3uPgm3HvAQn",
           "key":{"repo":"PrompTugal/PrompTugal__Agent__Licence-to-Operate","path":"site/keys/cl-6.licence-to-operate.json","ssh_fingerprint":"SHA256:8FziyCzigLxXEWVsG5TpgVyaMHsFPGnYTy/pT5VEh8U"}},
 "key":spec['key'],
 "deny_signers":[{"ssh_fingerprint":SHARED,"why":"shared platform signer; any commit by it is refused"}],
 "validity":{"until_event":"session_archived_or_key_change","expires_at":None},
 "reviews":spec['reviews'],
 "denials":{"source":spec['abp_source'],"ids":["abp:R%d"%i for i in range(1,16)]},
 "conditions":spec['conditions'],
 "countersign":{"required":"cl-6.decisions record citing the agent's lane words","state":"not yet"},
 "check":{"ledger":"site/factory/dinis-cruz/cl-6/ledger.json","act_if":{"state":"issued","halt":None}},
}
os.makedirs(out,exist_ok=True)
json.dump(lic,open(out+'/licence.draft.json','w'),indent=2,ensure_ascii=False); open(out+'/licence.draft.json','a').write('\n')
print(out+'/licence.draft.json',hashlib.sha256(open(out+'/licence.draft.json','rb').read()).hexdigest())
