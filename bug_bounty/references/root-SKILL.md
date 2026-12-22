---
name: bug-bounty
description: Complete bug bounty workflow — recon (subdomain enumeration, asset discovery, fingerprinting, HackerOne scope, source audit), pre-hunt learning (disclosed reports, tech-stack research, mind maps, threat modeling), vulnerability hunting (IDOR, SSRF, XSS, auth bypass, CSRF, race conditions, SQLi, XXE, file upload, business logic, GraphQL, HTTP smuggling, cache poisoning, OAuth/OIDC, timing side-channels, SSTI, subdomain takeover, cloud misconfig, ATO chains), LLM/AI testing (chatbot IDOR, prompt/indirect injection, ASCII smuggling, exfil channels, code-tool RCE, system-prompt extraction, ASI01-ASI10), A-to-B chaining, bypass tables, language-specific grep, and reporting (7-Question Gate, validation gates, human-tone writing, platform templates, CVSS 3.1, PoC generation, always-rejected list, conditional chains, submission checklist). Use for ANY bug bounty task — starting a target, recon, hunting specific vulns, auditing source, testing AI features, validating findings, or writing reports. 中文触发词：漏洞赏金、安全测试、渗透测试、漏洞挖掘、信息收集、子域名枚举、XSS测试、SQL注入、SSRF、安全审计、漏洞报告
---

# Bug Bounty Master Workflow

Full pipeline: Recon -> Learn -> Hunt -> Validate -> Report. Exact commands, payloads, bypass tables, and templates are in the detail files at the end.

## The Only Question That Matters

> **"Can an attacker do this RIGHT NOW against a real user who has taken NO unusual actions -- and does it cause real harm (stolen money, leaked PII, account takeover, code execution)?"**
>
> If the answer is NO -- **STOP. Do not write. Do not explore further. Move on.**

Kill these immediately: "could theoretically allow..." (not exploitable = not a bug); attacks needing X, Y, Z preconditions; wrong-but-harmless implementations; bugs in dead code; source maps without secrets; SSRF with DNS-only callback (need data exfil or internal access); open redirect alone (need ATO or OAuth chain); "could be used in a chain if..." (build the chain first, then report).

**Demonstrate actual harm. "Could" is not a bug. Prove it works or drop it.**

## Critical Rules

1. **Read full scope first** -- verify every asset/domain is owned by the target org.
2. **No theoretical bugs** -- steal funds, leak PII, take over an account, or execute code right now, or stop.
3. **Kill weak findings fast** -- run the 7-Question Gate before writing any report.
4. **Validate before writing** -- check CHANGELOG, design docs, and deployment scripts first.
5. **One bug class at a time** -- go deep, don't spray.
6. **Verify data isn't already public** -- check the web UI in incognito before reporting an API "leak".
7. **5-minute rule** -- nothing after 5 min probing (all 401/403/404)? Move on.
8. **Impact-first hunting** -- ask "what's the worst thing if auth was broken?" If nothing valuable, skip the target.
9. **Credential leaks need exploitation proof** -- finding keys isn't enough; prove what they access.
10. **Stop shallow recon spirals** -- don't probe 403s, grep for analytics keys, or chase staging domains that lead nowhere.
11. **Business impact over vuln class** -- severity depends on context, not just type.
12. **Understand the target deeply** -- learn the app like a real user before hunting.
13. **Don't over-rely on automation** -- scans hit WAFs, trigger rate limits, and find the same bugs everyone else finds.
14. **Hunt less-saturated classes** -- XSS/SSRF/XXE have the most competition; expand into cache poisoning, Android/mobile, business logic, race conditions, OAuth/OIDC chains, CI/CD pipeline attacks.
15. **One-hour rule** -- stuck on one target for an hour with no progress? Switch context.
16. **Two-eye approach** -- systematic checklist testing plus anomaly detection.
17. **T-shaped knowledge** -- deep in one area, broad across everything else.

For the full hunting methodology (5-phase non-linear workflow, developer psychology, session discipline, tool routing, Wide/Deep selection) see `skills/bb-methodology/SKILL.md`.

## A->B Bug Signal Method (Cluster Hunting)

When you find bug A, systematically hunt for B and C nearby. Single bugs pay; chains pay 3-10x more.

| Bug A (Signal) | Hunt for Bug B | Escalate to C |
|---|---|---|
| IDOR (read) | PUT/DELETE on same endpoint | Full account data manipulation |
| SSRF (any) | Cloud metadata 169.254.169.254 | IAM credential exfil -> RCE |
| XSS (stored) | Check if HttpOnly is set on session cookie | Session hijack -> ATO |
| Open redirect | OAuth redirect_uri accepts your domain | Auth code theft -> ATO |
| S3 bucket listing | Enumerate JS bundles | Grep for OAuth client_secret -> OAuth chain |
| Rate limit bypass | OTP brute force | Account takeover |
| GraphQL introspection | Missing field-level auth | Mass PII exfil |
| Debug endpoint | Leaked environment variables | Cloud credential -> infrastructure access |
| CORS reflects origin | Test with credentials: include | Credentialed data theft |
| Host header injection | Password reset poisoning | ATO via reset link |

Cluster protocol: 1) confirm A with an HTTP request; 2) map sibling endpoints in the same controller/module/API group; 3) apply the same pattern to every sibling; 4) chain A + B if a sibling has a different class; 5) quantify ("affects N users", "exposes $X", "N records"); 6) report one report per chain, not per bug. Worked examples (Coinbase S3->bundle->secret->OAuth; Vienna chatbot debug->HTML render->stored XSS) are in the mindset detail file.

## Mindset: Hunt Like the Top 1%

Average hunters run tools and give up after 30 min. Top hunters build a mental model of the app's internals: not "what does this endpoint do?" but "what business decision led a developer to build it this way, and what shortcut might they have taken?"

- **Crown jewels first**: the one action that causes most damage -- drain funds (financial), PII/HIPAA leak (healthcare), tenant crossing or admin takeover (SaaS), full SSO compromise (auth provider).
- **Developer empathy**: simplest implementation? 2am shortcut? Where is auth checked -- controller, middleware, DB layer? What happens calling endpoint B without going through A first?
- **Trust boundaries**: client -> CDN -> load balancer -> app server -> database; find where the app stops trusting input and where it assumes input is already validated.
- **Feature interactions**: does the new feature reuse old auth or roll its own? Does mobile share web auth logic? Same team or third-party?

Pre-hunt checklist: core business model known; used the app as a real user 15+ minutes; tech stack known (language, framework, auth, caching); at least 3 disclosed reports read; 2 test accounts ready (attacker + victim); one crown jewel defined for today.

Rules: hunt the feature, not the endpoint (test interactions between its endpoints); authorization inconsistency is your friend (auth checked in 9 places, missing in the 10th); new == unreviewed (features <30 days old have lowest security maturity); think second-order (URL saved then fetched by cron; stored clean, rendered unsafely in admin); follow the money (payments, billing, credits, refunds); the mobile app's API is an older, lower-maturity surface; diffs find bugs (old vs new docs, mobile vs web, free request vs paid response).

## Phase 1: Recon

Subdomains (subfinder, assetfinder) -> resolve and probe live hosts (dnsx, httpx with status/title/tech) -> collect URLs (katana, waybackurls, gau) -> nuclei (critical/high/medium) -> JS secrets (SecretFinder) -> GitHub dorking if the target has public repos. Also enumerate cloud assets (S3 name brute) and API endpoints (ffuf), and pull HackerOne scope via its GraphQL API before testing anything.

Quick wins to check on every target: subdomain takeover; exposed `.git/config`; exposed `.env`/`.env.local`; default credentials on admin panels; JS secrets; open redirects (`?redirect=`, `?next=`, `?url=`); CORS misconfig (evil Origin + credentials); public S3/cloud buckets; GraphQL introspection; Spring actuators (`/actuator/env`, `/actuator/heapdump`); Firebase open read (`/.json`). Fingerprint the stack from cookies/headers/body markers, then hit framework quick wins (Laravel `/horizon`, `/telescope`, logs; WordPress `/wp-json/wp/v2/users`, `/xmlrpc.php`; Node `/.env`, `/graphql`, `/_debug`; Cognito `/oauth2/userInfo`).

For source code: read SECURITY.md/CHANGELOG/git security history, grep TODO/FIXME/HACK/UNSAFE, then dangerous patterns per language (JS prototype pollution/postMessage/RCE sinks and `===` token compares; Python pickle/`yaml.load`/eval/subprocess; PHP unserialize/type juggling/LFI; Go `template.HTML`; Ruby `YAML.load`/mass assignment; Rust network-input `unwrap`/`unsafe`/unchecked casts; Solidity `tx.origin`/`delegatecall`/`selfdestruct`/`block.timestamp`). Tool tables, semgrep configs, ffuf techniques (always `-ac` to auto-calibrate noise), and every exact command are in the tools/recon detail file.

## Phase 2: Learn (Pre-Hunt Intelligence)

Read disclosed reports for the program, then use the "What Changed" method: find a disclosed report on similar tech, get the fix commit, read the diff for the anti-pattern, grep your target for the same anti-pattern. Fill in a threat model (crown jewels; unauthenticated, authenticated, cross-tenant, and admin surfaces; highest priority = crown jewel x easiest entry) -- template in the detail file.

Six patterns from top reports: 1) feature complexity = bug surface (imports, integrations, multi-tenancy, multi-step workflows); 2) developer inconsistency is the strongest evidence (`timingSafeEqual` in one place, `===` elsewhere); 3) the "else branch" bug (proxy/gateway passes a raw token without validation in the else path); 4) import/export = SSRF (every "import from URL" feature has historically had it); 5) secondary/legacy endpoints have no auth (`/api/v1/` guarded, `/api/` not); 6) race windows in financial ops (check-then-deduct as two DB operations = double-spend).

## Phase 3: Hunt

Never hunt without notes: leads, dead ends (don't revisit), anomalies, time-boxed rabbit holes (max 15 min each), confirmed bugs -- template in the hunt detail file.

Subdomain type sets strategy: dev/staging/test -> debug endpoints, disabled auth, verbose errors; admin/internal -> default creds, IP-bypass headers (`X-Forwarded-For: 127.0.0.1`); api/api-v2 -> kiterunner, older unprotected versions; auth/sso -> OAuth misconfig, `redirect_uri` open redirect; upload/cdn -> CORS, path traversal, stored XSS.

CVE-seeded audit: collect 5-10 prior CVEs for the codebase, reproduce the old pattern in older code, pattern-match it forward in current code, focus on wide surfaces (JS engines, parsers, untrusted external input).

Rust/blockchain lessons: `unwrap()` on an encoding path is not attacker-triggerable -- only panics decoding network input count; a "known TODO" comment (`// Votes are not signed for now`) is not a mitigation; hunt by pattern from confirmed findings (broken `verify_signed_vote` -> check `verify_signed_proposal`, `verify_commit_signature`).

### Vulnerability class index

Full checklists, variants, bypass tables, and payloads for each class are in the hunt detail file. Test focus per class:

- **IDOR** (#1 paid web2 class, ~30% of paid submissions): 10 variants (direct, body param, GraphQL node, batch, nested, file path, predictable IDs, method swap, version rollback, header injection); two accounts, replay with swapped IDs on every method; write/admin/ATO chains raise severity.
- **SSRF**: cloud metadata, internal services (Redis/Elasticsearch/MongoDB), 11 IP bypasses, protocol bypass (`file://`, `dict://`, `gopher://`); look in webhooks, import-from-URL, avatar URL, PDF generators, XML parsers. Impact ladder: DNS-only = informational (don't submit), internal service = medium, metadata readable = high, metadata + exfiltrated keys or Docker API = critical.
- **OAuth/OIDC**: missing `state`, wildcard `redirect_uri`, missing PKCE, implicit-flow token leakage, post-auth open redirect; 11 open-redirect bypasses for chaining into code theft.
- **File upload**: double extension, case variation, alternative extensions, Content-Type spoof, magic bytes, `.htaccess`, SVG XSS, upload-execute race, polyglots, zip slip.
- **Race conditions**: coupons, gift cards, transfers/withdrawals, voting limits, OTP brute; parallel requests or Turbo Intruder single-packet attack.
- **Business logic**: negative quantities, price tampering, workflow skip, role escalation via registration fields, privilege persistence after downgrade.
- **XSS**: sinks `innerHTML`/`outerHTML`/`document.write`/eval/string `setTimeout`/`new Function`, plus `src`/`href`/`location` assignment; escalate via sensitive page, CSRF-token theft, service worker persistence, fake-login credential theft, chatbot stored XSS.
- **SQLi**: quote/UNION/error detection (`1/0`), WAF bypasses (comment, case, encoding, unicode apostrophe).
- **GraphQL**: introspection alone is informational but maps the surface; `node()` field-level auth bypass; batching to bypass rate limits.
- **LLM/AI**: prompt injection, indirect injection via processed documents/URLs, chat-history IDOR, system-prompt extraction, code-tool RCE, ASCII smuggling; agentic targets get the ASI01-ASI10 table in the detail file. Triage rule: ASI alone = informational; chain to IDOR/exfil/RCE/ATO for a paid bounty.
- **Cache poisoning/deception**: unkeyed headers (`X-Forwarded-Host`, `X-Original-URL`, `X-Rewrite-URL`), parameter cloaking, fat GET, `/account/settings.css`-style deception, Param Miner.
- **HTTP smuggling**: CL.TE, TE.CL, H2.CL downgrade, TE obfuscation; Burp HTTP Request Smuggler.
- **Android/mobile**: pinning bypass (Frida/objection), exported components, deep-link injection, cleartext storage, WebView JS bridges, older mobile API versions.
- **CI/CD**: `pull_request_target` checking out PR code, secrets in logs, artifact poisoning, branch/tag command injection, OIDC token theft.
- **SSTI**: detection payloads per engine (`{{7*7}}`, `${7*7}`, `<%= 7*7 %>`, `#{7*7}`, `*{7*7}`, `{{7*'7'}}`); test profile fields, email/PDF templates, error messages, URL params, search; RCE payloads for Jinja2/Twig/Freemarker/ERB in the detail file.
- **Subdomain takeover**: dangling CNAMEs to GitHub Pages/Heroku/Azure/Netlify/S3, provider fingerprints; escalate via `.target.com` cookies, registered OAuth redirect_uri, or CSP inclusion.
- **ATO**: reset-link host-header poisoning, token leak via Referer, predictable/short reset tokens, non-expiring or reusable tokens, email change without re-authentication, OAuth linking abuse, session fixation.
- **Cloud/infra**: public S3/GCS/Azure buckets; metadata endpoints for AWS/GCP/Azure via SSRF; Firebase open read/write; exposed Jenkins/Grafana/Kibana/Swagger/phpMyAdmin/actuator; unauthenticated Kubernetes/Docker APIs.

## Phase 4: Validate

### The 7-Question Gate (before writing any report; all 7 must be YES)

1. Can I exploit this right now with a real PoC? Write the exact HTTP request; if you cannot, kill it.
2. Does it affect a real user who took no unusual actions? No five-precondition victims.
3. Is the impact concrete (money, PII, ATO, RCE)? "I read the victim's SSN" is impact; "technically possible" is not.
4. Is it in scope per the program policy? Check the exact domain/endpoint.
5. Did I check Hacktivity/changelog for duplicates?
6. Is it not on the always-rejected list below (or chained past it)?
7. Would a tired triager at 5pm on a Friday say "yes, that's a real bug"?

Then run the 4 pre-submission gates (reality check, impact validation, deduplication, report quality) and score with CVSS 3.1 -- gate checklists and typical scores by class are in the validate/report detail file.

### Always rejected -- never submit alone

Missing CSP/HSTS/security headers; missing SPF/DKIM/DMARC; GraphQL introspection alone; banner/version disclosure without a working CVE exploit; clickjacking on non-sensitive pages; tabnabbing; CSV injection; CORS wildcard without credential-exfil PoC; logout CSRF; self-XSS; open redirect alone; OAuth client_secret in a mobile app; SSRF DNS-ping only; host header injection alone; no rate limit on non-critical forms; session not invalidated on logout; concurrent sessions; internal IP disclosure; mixed content; SSL weak ciphers; missing HttpOnly/Secure flags alone; broken external links; pre-account takeover (usually); autocomplete on password fields.

**N/A hurts your validity ratio. Informative is neutral. Only submit what passes the 7-Question Gate.**

Conditionally valid when chained: open redirect + OAuth code theft = ATO; clickjacking + sensitive action + PoC; CORS wildcard + credentialed exfil = data theft; CSRF + sensitive state change = ATO; no rate limit + OTP brute force = ATO; DNS-only SSRF + internal access proof; host header injection + password-reset poisoning = ATO; self-XSS + login CSRF = stored XSS on victim.

## Phase 5: Report

Title formula: `[Bug Class] in [exact endpoint/feature] allows [attacker role] to [impact] [victim scope]` -- e.g. "IDOR in /api/v2/invoices/{id} allows authenticated user to read any customer's invoice data". Never "IDOR vulnerability found" or "Security issue in API".

Impact first paragraph: "An [attacker with X access] can [exact action] by [method], resulting in [business harm]. This requires [prerequisites] and leaves [detection/reversibility]."

Human tone: lead with impact, not the vuln name; write for a smart developer, not a textbook; "I found that...", active voice; one concrete example beats three abstract sentences; no em dashes, no "comprehensive/leverage/seamless/ensure".

60-second pre-submit checklist: title follows the formula; first sentence states exact impact; steps have a copy-pasteable HTTP request; response evidence included (screenshot or body, not just a 200); two test accounts used; CVSS calculated; fix is one sentence; endpoint/parameter names typo-free; report under 600 words; claimed severity matches described impact (don't overclaim).

HackerOne and Bugcrowd templates, title examples, and severity-escalation counters ("requires authentication" -> "only a free account"; "limited impact" -> N users/PII/$; "already known" -> show the report number; "by design" -> show the documentation; "low CVSS" -> business impact) are in the validate/report detail file.

## Detail Files

Open with `muse.read` when the topic comes up; each holds the exact tables, commands, and payloads behind the summaries above.

- `~/workspace/custom-skills/bug_bounty/detail-mindset-and-chains.md` -- worked A->B->C chain examples and the full top-1% mindset framework; open when planning a hunt or extending a found bug into a chain.
- `~/workspace/custom-skills/bug_bounty/detail-tools-recon-learn.md` -- tool/install tables, semgrep and ffuf commands, recon pipeline, cloud/API enumeration, HackerOne scope and disclosed-report queries, quick wins, fingerprinting, framework wins, source-code and language grep patterns, What Changed method, threat-model template, six top-report patterns; open during recon, source audit, and pre-hunt learning.
- `~/workspace/custom-skills/bug_bounty/detail-hunt-checklists.md` -- note-taking template, subdomain strategy, CVE-seeded audit, Rust lessons, and every per-class checklist with bypass tables and payloads (IDOR, SSRF, OAuth/open redirect, upload, race, business logic, XSS, SQLi, GraphQL, LLM/ASI01-ASI10, cache, smuggling, Android, CI/CD, SSTI, takeover, ATO, cloud/infra); open when hunting a specific class.
- `~/workspace/custom-skills/bug_bounty/detail-validate-report-resources.md` -- 4 pre-submission gates, CVSS 3.1 guide and typical scores, HackerOne/Bugcrowd templates, title examples, impact formula, 60-second checklist, severity-escalation counters, resource/wordlist/payload links, and installation commands; open when validating, scoring, or writing a report.
