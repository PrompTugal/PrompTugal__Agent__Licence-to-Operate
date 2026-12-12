# Learnings (cl-6.licence-to-operate gen 1)

## 12 Dec 2026
- **cl-2's tools (read, not run).** From SovereignWebsite Site__Agent__Licence-to-Operate, cl-2/licence-to-operate/tools/ (issue.py 103 lines, publish.py 34 lines).
  - Both only use git, json, hashlib and the standard library; no network beyond `git clone`/`fetch` from github.com; no eval or exec.
  - publish.py is generic: it verifies a reviewer's commit against the key published in the reviewer's repo, then copies the review and hashes it into a manifest. Reusable after a copy is reviewed.
  - issue.py is account B specific and cannot be reused as it is: it clones account B repositories under SovereignWebsite, copies account B's environment evidence, requires four reviews (jml, abp, security, accountant) and writes account B's standing conditions. For F it needs its own reviewer list ("no JML on F"), PrompTugal repository names, F's conditions, the explicit denial of the shared signer, and the decisions countersign that security asked for.
  - Both default to a scratch directory under /tmp. They must run with LTO_SCRATCH set to my scratchpad.
- **The register is thin.** sessions.json rows for account F agents carry no generation and no cell; some keys are in the older shape (no status or fingerprint). Treated as conditions, not fails (maestro, 00:31Z).
- **No ABP role** for me, decisions or crm (cl-6.abp lines d887149): their licence stays at "conditions" until Dinis gives a role.
- **Order matters:** record the cost line before issuing anyone's licence (Security 502b426, condition 5).
