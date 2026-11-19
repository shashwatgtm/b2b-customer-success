# Customer Success: Churn and QBRs

By Helix GTM Consulting (https://gtmhelix.com), built by Shashwat Ghosh, Co-Founder and Fractional CMO.

Five Claude skills for B2B customer success managers. They help you decide which accounts are at risk of churn and why, what to show in a QBR, how to onboard a new customer, when to pitch an upsell and how to save a renewal. You give them your notes, a CRM export or a plain conversation; you get a health score, a plan, a review brief or a conversation guide. Built on the GUARD method by Shashwat Ghosh, Helix GTM Consulting.

This plugin runs in Claude Code and Claude Cowork. The same skills are also bundled in the Helix GTM Suite for Gemini CLI and Antigravity: https://github.com/shashwatgtm/helix-gtm-suite

Plugin page with install steps for Claude Code and Cowork, and real example outputs from each skill: https://tools.gtmhelix.com/plugins/b2b-customer-success/

| Skill | What it does | Use it when |
|---|---|---|
| `account-health-check` (Gauge) | Scores account health with a 6-signal weighted model and prioritises a portfolio | An account went quiet, usage or NPS dropped, or you are reviewing your book of business |
| `upsell-and-expansion` (Uplift) | Finds expansion signals and plans the conversation | A customer is hitting limits, a new team is interested, or you are planning upsell |
| `onboarding-plan` (Activate) | Builds a 4-phase, 90-day onboarding success plan | A customer just signed, onboarding stalled, or you need a kickoff plan |
| `qbr-prep` (Review) | Prepares a 7-section QBR or EBR brief and recap | A quarterly or executive business review is coming up |
| `renewal-save-plan` (Defend) | Assesses renewal risk and builds a save plan on a 180-day cadence | A renewal is approaching, a champion left, or the customer is evaluating a competitor |

## Install

In Claude Code:

```
/plugin marketplace add shashwatgtm/b2b-customer-success
/plugin install b2b-customer-success@b2b-customer-success
```

## Example prompts

*Example only: Kissflow is a real company used to show how this skill works, using public information from its own website. It is not a customer, partner or endorser of Helix GTM Consulting, and nothing here is advice to or about it.*

In these prompts you are a customer success manager at Kissflow, which describes itself as "a unified digital operations platform to build apps, automate workflows, manage cases, and integrate systems" (https://kissflow.com/platform/). The account in each prompt is an unnamed mid-market manufacturer, and every number is a made-up test input, not a fact about Kissflow or any real customer.

1. "I am a customer success manager at Kissflow. Here are my notes on one of our accounts, a mid-market manufacturer (hypothetical numbers): usage down 30% over two months, champion changed roles, NPS 6, renewal in 5 months, ARR 80k. How healthy is this account and what should I do first?"
2. "A mid-market manufacturer (hypothetical, 200 seats) signed with us at Kissflow yesterday. The sales handoff notes are below. Build the 90-day onboarding success plan."
3. "Prepare a QBR brief for one of our Kissflow accounts, a mid-market manufacturer (hypothetical). Here is last quarter's usage, the goals we agreed at kickoff, and two open support escalations."
4. "The renewal for one of our Kissflow accounts, a mid-market manufacturer (hypothetical), is in 120 days and they mentioned a competitor evaluation. Assess the renewal risk and give me a save strategy."

The skills work only from what you give them. Where data is missing they write `[Missing: ...]` or `[Assumption: ...]` instead of inventing it.

## Privacy

This plugin sends no data to Helix GTM Consulting or anyone else. It contains skill instructions, reference files, one claim ledger script per skill, all run on your computer; no server and no MCP server. Account data you paste into Claude is handled under your own Claude account terms.

## Security

Report security problems privately to shashwat@gtmhelix.com with the subject "Security report: b2b-customer-success". Please do not open a public issue for a security problem.

## Licence

Released under the MIT License. See [LICENSE](LICENSE). Copyright (c) 2026 Shashwat Ghosh / Helix GTM Consulting.

## Support

Shashwat Ghosh, Helix GTM Consulting: shashwat@gtmhelix.com
