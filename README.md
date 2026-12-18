# Career Launchpad (GCC)

**Evidence-based job search for the UAE and Gulf: targeting, CVs, portfolios, interviews, offers and negotiation, and employment basics.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Careers). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Never invents experience. Labour-law points are general information; confirm with MoHRE or the relevant free zone.

## What's inside

```
career-launchpad-gcc/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/ats-facts.md` | Applicant tracking systems: facts vs myths |
| `references/cv.md` | CV |
| `references/interviews.md` | Interviews |
| `references/linkedin.md` | LinkedIn |
| `references/offers-negotiation.md` | Offers and negotiation |
| `references/portfolio.md` | Portfolios |
| `references/sources.md` | Sources |
| `references/targeting.md` | Targeting |
| `references/uae-employment-volatile.md` | UAE employment basics — VOLATILE (checked December 2026; verify on mohre.gov.ae / u.ae) |

| Script | What it does |
|---|---|
| `scripts/gratuity.py` | UAE private-sector end-of-service gratuity estimate under Federal Decree-Law 33/2021 (Art. 51). |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/career-launchpad-gcc ~/.claude/skills/career-launchpad-gcc
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/career-launchpad-gcc .claude/skills/career-launchpad-gcc
```

**Claude.ai / Claude desktop app**: download [`dist/career-launchpad-gcc.skill`](dist/career-launchpad-gcc.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Rewrite my CV bullets with results.

> Prepare STAR answers for a project engineer interview.

> How do I negotiate this offer's basic salary?

> Estimate my end-of-service gratuity.

> What should my AI engineering portfolio contain?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
