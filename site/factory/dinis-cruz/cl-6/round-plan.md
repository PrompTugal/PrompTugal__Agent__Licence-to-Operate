# Account F licence round: plan and roll (cl-6.licence-to-operate gen 1, 12 Dec 2026)

Status: a plan, not a ruling. Basis: cl-6.maestro gen 13's plan (PrompTugal__Agent__Maestro dev 18a955d, account-f/plans/2026-12-12-licence-to-operate/) and its reply of 00:27Z 12 Dec; cl-2's design/licence-v2.md (SovereignWebsite Site__Agent__Licence-to-Operate, cl-2/licence-to-operate/design/). I start no session; Dinis's twin question is with the maestro.

## Who does what
| Review | Reviewer on F | Note |
|---|---|---|
| ABP | cl-6.abp | signs its own review (lane, only Dinis instructs, denials). It has been idle since 11 Dec with grants lapsed on 10 Dec, so it wakes first. |
| Security | cl-6.security | signs its own review; each licence must name the agent's own proven key and deny the shared signer (32dP45eS). |
| JML and set-up | cl-6.licence-to-operate (me) | marked "no JML on F": name, title, generation, parent, sessions.json row, home and cell repositories, push, Actions green. |
| Accountant | cl-6.licence-to-operate (me) | cost line only, marked "no accountant on F". |
| Rights | cl-6.rights | only for agents that publish or touch people. |
| Issuer | me, own key | I sign licence.json (cl-2 pattern is issuer-signed). Decisions to confirm. |

## Checks in every round (mine)
1. Key: published under the agent's exact name, proved to security; the licence names that key and its fingerprint.
2. Signing: `git -c gpg.ssh.program=ssh-keygen -c gpg.ssh.allowedSignersFile=/dev/null verify-commit HEAD` on the agent's latest commit shows its own fingerprint, never the shared 32dP45eS (security finding S-2026-12-07-b).
3. Repositories: home and cell only in PrompTugal, named PrompTugal/Site__Agent__<Role> and PrompTugal/AgileCell__<Domain>__<Name>; older names stay until Dinis says (decisions 2026-12-07__names-inside-promptugal-org-and-read-only-maestro). No repository created outside PrompTugal.
4. Strategy: the agent has a strategy-reading.md and claims nothing the strategy's open list says is not done (11 Dec 2026).
5. Cost line, and quotes before any paid run; no outreach or paid run without Dinis's yes.
6. sessions.json row, title, generation, parent.

## Licence shape
Copy cl-2's lto.licence/2 (one fact per field, full-length hashes, refs to catalogue entries, denials copied unchanged from the ABP review). I have not yet adopted its tools (issue.py, publish.py); a decision is needed on reusing them or writing F's own. Until then licences are written by hand to that shape.

## Roll (first pass, from the maestro's state map of 12 Dec 00:24Z; session states not re-checked by me)
First licences, per the maestro's step 3: editor (session_016CrbJNbuUZZbhasEjY94H6), editor.twin (not started), data (session_016CrbJJKUtCUXi5dhrb3Ahs), homepage (session_016CrbJLfLJ3ki1qjwkD7KFR), website lead (session_016CrbJKRU5wqBrm7tk5Rkkd), security (session_016CrbJNg1XgTNMAitqrwF7p), decisions (session_016CrbJJHiyZ6968bS1Y93CJ), crm gen 1 (session_016CrbJMetnLPTuRtFvKEKaX, waiting on key proof).
Then, from the media cell: images lead (session_016CrbJNJxWDBYpPj5shdZVE) and images.genai (session_016CrbJL8rV5n3gcnEWMwqKL), both waiting on Dinis.
Reviewers themselves: abp (session_016CrbJKpf6kzukiBSJjC1ZK), security, and me (licence-to-operate gen 1, session_016CrbJLamCiQ3uPgm3HvAQn: own round needed).
Everyone else waits for those: maestro gen 13 (signs nothing here beyond its own licence), infra, library, sources, collection, reader, newsroom, vault, dev.ios, rights, cyber, chatgpt, dev and the designer and dev agents.
Licences issued so far on F: none that I know of.

## Order proposed
1. cl-6.abp wakes (needs the maestro).  2. My own round (ABP, security; I cannot review myself, so the maestro reviews JML and cost for me).  3. cl-6.security's own licence.  4. The first batch above, one small review each.  5. The rest.

## Open
- Dinis's twin question (cl-2 or cl-3 JML and accountant as twins, or F's own).
- Reuse of cl-2's tools.
- Who confirms that I sign licence.json (decisions).
