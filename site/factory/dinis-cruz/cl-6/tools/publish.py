# Copied from cl-2's tools/publish.py (SovereignWebsite Site__Agent__Licence-to-Operate e51bbd7, sha256 73542363...68b0f) with three changes for account F: area path, published_by, key fingerprint fallback.
# Copy one signed review into licences/<agent>/<genN>/reviews/<reviewer>.json, after verifying the source commit
# against the reviewer's key at that commit (ssh-keygen). A changed review moves the old one to reviews/superseded/.
# Run from the repository root. LTO_SCRATCH: where source repositories are cloned (default /tmp/lto).
# usage: publish.py <repo owner/name> <commit> <src path> <keyfile path in that repo> <agent folder> <genN> <reviewer>
import sys,subprocess,json,hashlib,os,datetime
repo,commit,src,keyf,agent,gen,rev=sys.argv[1:8]
S=os.environ.get('LTO_SCRATCH','/tmp/lto'); os.makedirs(S,exist_ok=True); name=repo.split('/')[1]; d=f'{S}/src-{name}'
if not os.path.isdir(d): subprocess.run(['git','clone','-q','--depth','1','-b','dev',f'https://github.com/{repo}',d],check=True)
subprocess.run(['git','-C',d,'fetch','-q','origin','dev'],check=True)
subprocess.run(['git','-C',d,'fetch','-q','--depth','50','origin','dev'],check=False)
k=json.loads(subprocess.check_output(['git','-C',d,'show',f'{commit}:{keyf}']))
al=f'{S}/allowed-{rev}'; open(al,'w').write(f"reviewer {k['ssh']}\n")  # fixed principal: some agent names hold spaces
v=subprocess.run(['git','-C',d,'-c','gpg.ssh.program=ssh-keygen','-c',f'gpg.ssh.allowedSignersFile={al}','verify-commit',commit],capture_output=True,text=True)
# Pass only when git exits 0 AND ssh-keygen names the expected principal: a commit signed by any other key also prints
# 'Good "git" signature with ... key' followed by 'No principal matched' (found by gen 7, 01:34 UTC 8 Dec 2026).
if v.returncode!=0 or 'Good "git" signature for reviewer ' not in v.stderr or 'No principal matched' in v.stderr: sys.exit('SIGNATURE FAIL: '+v.stderr)
body=subprocess.check_output(['git','-C',d,'show',f'{commit}:{src}'])
full=subprocess.check_output(['git','-C',d,'rev-parse',commit]).decode().strip()
area='site/factory/dinis-cruz/cl-6'
out=f'{area}/licences/{agent}/{gen}'; os.makedirs(out+'/reviews',exist_ok=True)
p=f'{out}/reviews/{rev}.json'
mf=f'{out}/manifest.json'
if os.path.exists(p) and open(p,'rb').read()!=body:
    old=json.load(open(mf)); prev=[f for f in old['files'] if f['path']==f'reviews/{rev}.json'][0]
    os.makedirs(f'{out}/reviews/superseded',exist_ok=True); np=f"reviews/superseded/{rev}-{prev['source_commit'][:7]}.json"
    os.rename(p,f'{out}/{np}'); prev['path']=np; old['files'].append(prev); json.dump(old,open(mf,'w'),indent=2,ensure_ascii=False)
open(p,'wb').write(body)
mf=f'{out}/manifest.json'
m=json.load(open(mf)) if os.path.exists(mf) else {"folder":out,"agent":agent,"generation":gen,"published_by":"cl-6.licence-to-operate@PrompTugal.dinis","files":[]}
m['files']=[f for f in m['files'] if f['path']!=f'reviews/{rev}.json']
m['files'].append({"path":f'reviews/{rev}.json',"sha256":hashlib.sha256(body).hexdigest(),"source_repository":repo,"source_commit":full,"source_path":src,"signed_by":f"{k['agent']} ({k.get('signing_fingerprint') or k.get('ssh_fingerprint') or 'no fingerprint field'}), verified with ssh-keygen","copied_at":datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%MZ')})
json.dump(m,open(mf,'w'),indent=2,ensure_ascii=False); open(mf,'a').write('\n')
_d=json.loads(body); _g=_d.get('generations',{}).get(gen) or {}
print('ok',p,_g.get('result') or _d.get('result_after_follow_up') or _d.get('result'),'(generations.'+gen+')' if _g else '')
