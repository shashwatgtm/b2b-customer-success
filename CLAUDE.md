# CLAUDE.md: B2B Customer Success Skills (GUARD Framework)

## What This Is

A Claude Code Marketplace plugin containing 5 Customer Success skills built on the GUARD Framework:

1. **account-health-check**: Account health scoring (6-signal weighted model)
2. **upsell-and-expansion**: Expansion signal analysis & business case builder
3. **onboarding-plan**: Onboarding success plan builder (4-phase, 90-day)
4. **qbr-prep**: QBR/EBR preparation (7-section template)
5. **renewal-save-plan**: Renewal risk assessment & save strategy (180-day cadence)

## Architecture

```
b2b-customer-success/
├── .claude-plugin/marketplace.json          ← Level 1: Marketplace
├── CLAUDE.md
└── plugins/b2b-customer-success/
    ├── .claude-plugin/plugin.json           ← Level 2: Plugin (directory listing fields)
    └── skills/                              ← Each skill has its own references/ folder
        ├── account-health-check/
        ├── upsell-and-expansion/
        ├── onboarding-plan/
        ├── qbr-prep/
        └── renewal-save-plan/
```

Every skill folder carries its own copy of `references/input-rules.md`, `references/cs-metrics-glossary.md` and `references/health-scoring-model.md`. Each folder except `account-health-check` also carries one skill-specific reference file. There is no shared references folder at plugin level.

## Non-Negotiable Rules

- Never fabricate data. Use `[Missing: X]` and `[Assumption: Y]` flags
- Question Budget: maximum 2 clarifying questions per skill invocation
- plugin.json carries the directory listing fields: name, displayName, version, description, author, homepage, documentationUrl, supportUrl, privacyPolicyUrl, termsOfServiceUrl, repository, license, keywords (owner approved, 4 Oct 2026)
- marketplace.json plugin entries carry: name, source, displayName, description
- Skills auto-discovered from `plugins/*/skills/*/SKILL.md`
- Apply 8-gate SOP to every skill modification

## 8-Gate SOP Status

| Gate | Status | Notes |
|------|--------|-------|
| G1: Understand (10+ scenarios) | ✅ | 50+ scenarios across 5 modes |
| G2: Plan reusable contents | ✅ | 3 shared + 4 skill-specific references |
| G3: Initialize | ✅ | Full 2-level plugin hierarchy |
| G4: Build (8 mandatory sections) | ✅ | All 5 SKILL.md files complete; handoff Issues 1-3 resolved (CS JTBD, MCP connector setup, Data Handling rule) |
| G5: Recursive 5-layer audit | ⬜ | Pending |
| G6: ToT+ReAct (10-15 scenarios) | ⬜ | Pending |
| G7: Self-Consistency (5Q×3P + L2M) | ⬜ | Pending |
| G8: Package and deliver | ⬜ | Pending |

## Data Handling

- At runtime, users MUST provide real customer data, including real account names, real ARR and real NPS scores. The skill cannot function without real data.
- SKILL.md examples use descriptive patterns (e.g. "mid-market HR tech, $95K ARR, 200 employees"). Never use fictional company names or fabricated metrics in these examples.
- The skill processes real data in-conversation only. It does not persist, store, or log customer data beyond the active session.
- Never commit real customer data to SKILL.md files, reference files, or any file pushed to GitHub.
- No API keys, tokens, or credentials in any file.

## Publishing Checklist

1. Run `/plugin marketplace update` to validate structure
2. Run `/plugin install` to test locally
3. Verify all 5 skills trigger correctly
4. Push to GitHub (repo: shashwatgtm/b2b-customer-success)
5. Submit to Claude Code Marketplace

## Author

Shashwat Ghosh, Co-Founder and Fractional CMO, Helix GTM Consulting
GitHub: shashwatgtm | Contact: shashwat@gtmhelix.com
