# Customer success release check

**Base**  `shashwatgtm/b2b-customer-success` on `main` at `4bdee978a777dba320dd0af9d9f643b92ebabdde` (2026-11-19).

**Report branch**  `codex/release-check-b2b-customer-success-20261224`.

**Recommendation**  Correct the published script claim and the scoring instructions before relying on these results. Live plugin checks remain blocked.

| Step | Result |
| --- | --- |
| 1. Inventory | 31 tracked files, 5 skills, 19 references, 2 manifests, 0 scripts and 0 assets. |
| 2. Frontmatter | 5 parse and fit. All 5 omit exclusions. |
| 3. Triggers | 92 body phrases, 10 pairs, 0 exact duplicates, 6 semantic risks and 5 possible suite duplicates. |
| 4. Execution | 0 executable tests, 0 script runs and 7 blocked Claude checks. |
| 5. Links | 1 relative link and 22 inline paths resolve. 10 unique external URLs. 5 promised scripts absent and 1 undefined pattern. |
| 6. Owner rules | 158 punctuation hits on 143 lines. No other confirmed violation. |
| 7. Claims | 28 evidence groups and 20 additional groups of internal figures and examples. |
| 8. Manifests | 1 version, 0 conflicts, 5 discovered skills and 1 missing directory field. |
| 9. Report | 8 proposed fixes. No skill change. |

## 1. Inventory

The base contains 31 files and 22,595 words. Five skill folders contain five instructions and 19 references. There are no scripts, asset folders, executable files, Codex manifests, test files or workflow files. The two Claude manifests are listed below.

Each letter stands for the full folder under `plugins/b2b-customer-success/`. For example, `A/SKILL.md` means `plugins/b2b-customer-success/skills/account-health-check/SKILL.md`. Dates are the last committer dates for the paths at the base. Counts include Markdown, YAML and JSON tokens separated by whitespace.

| Key | Skill folder | Files | Words | Last commit |
| --- | --- | --- | --- | --- |
| A | `skills/account-health-check` | 4 | 3560 | 2026-11-05 |
| O | `skills/onboarding-plan` | 5 | 4410 | 2026-11-05 |
| Q | `skills/qbr-prep` | 5 | 4066 | 2026-11-05 |
| R | `skills/renewal-save-plan` | 5 | 4620 | 2026-11-05 |
| U | `skills/upsell-and-expansion` | 5 | 4188 | 2026-11-05 |

| Skill or scope | File | Words | Last commit |
| --- | --- | --- | --- |
| Manifest | `.claude-plugin/marketplace.json` | 130 | 2026-11-05 |
| Root | `.gitignore` | 2 | 2026-10-16 |
| Root | `CLAUDE.md` | 482 | 2026-10-04 |
| Root | `LICENSE` | 173 | 2026-09-24 |
| Root | `README.md` | 682 | 2026-11-19 |
| Manifest | `plugins/b2b-customer-success/.claude-plugin/plugin.json` | 109 | 2026-11-05 |
| Plugin | `plugins/b2b-customer-success/LICENSE` | 173 | 2026-09-26 |
| A | `SKILL.md` | 1546 | 2026-11-05 |
| A | `references/cs-metrics-glossary.md` | 559 | 2026-10-04 |
| A | `references/health-scoring-model.md` | 985 | 2026-10-04 |
| A | `references/input-rules.md` | 470 | 2026-10-04 |
| O | `SKILL.md` | 1351 | 2026-11-05 |
| O | `references/cs-metrics-glossary.md` | 559 | 2026-10-04 |
| O | `references/health-scoring-model.md` | 985 | 2026-10-04 |
| O | `references/input-rules.md` | 470 | 2026-10-04 |
| O | `references/onboarding-plan-template.md` | 1045 | 2026-10-04 |
| Q | `SKILL.md` | 1460 | 2026-11-05 |
| Q | `references/cs-metrics-glossary.md` | 559 | 2026-10-04 |
| Q | `references/health-scoring-model.md` | 985 | 2026-10-04 |
| Q | `references/input-rules.md` | 470 | 2026-10-04 |
| Q | `references/qbr-structure.md` | 592 | 2026-10-04 |
| R | `SKILL.md` | 1652 | 2026-11-05 |
| R | `references/cs-metrics-glossary.md` | 559 | 2026-10-04 |
| R | `references/health-scoring-model.md` | 985 | 2026-10-04 |
| R | `references/input-rules.md` | 470 | 2026-10-04 |
| R | `references/renewal-playbook.md` | 954 | 2026-10-04 |
| U | `SKILL.md` | 1300 | 2026-11-05 |
| U | `references/cs-metrics-glossary.md` | 559 | 2026-10-04 |
| U | `references/expansion-signals.md` | 874 | 2026-10-04 |
| U | `references/health-scoring-model.md` | 985 | 2026-10-04 |
| U | `references/input-rules.md` | 470 | 2026-10-04 |

Each of the three common references has five identical copies. The other four are unique. `CLAUDE.md:29,45` expects five additional references. A uses the common health model and has no fourth file. No instruction names a missing fourth path.

## 2. Frontmatter

All five YAML headers parse. Names on line 2 match the folders and use lowercase letters and single internal hyphens. The repository sets no stricter size limit. I used the Claude skill limits of 64 characters for the name and 1,024 for the description, including the final newline of each folded value. No reserved name or XML tag was found. The exclusion check comes from this review request.

| Skill file and description lines | Name length | Description length | Use case lines | Finding |
| --- | --- | --- | --- | --- |
| `A/SKILL.md:3 to 12` | 20 | 811 | 8 to 11 | Missing exclusion for onboarding and active saves |
| `O/SKILL.md:3 to 12` | 15 | 839 | 7 to 11 | Missing exclusion for routine reviews after onboarding |
| `Q/SKILL.md:3 to 11` | 8 | 749 | 7 to 10 | Missing exclusion for health triage and renewal work |
| `R/SKILL.md:3 to 12` | 17 | 832 | 7 to 11 | Missing exclusion for general health questions |
| `U/SKILL.md:3 to 11` | 20 | 703 | 7 to 10 | Missing exclusion for accounts at risk of churn |

## 3. Trigger review

All 92 phrases under Trigger Phrases are distinct across the ten local pairs after case folding. The descriptions also contain routing cues. The tables retain both sets so a maintainer can compare what the loader sees with the instructions it opens.

| Location | Count | Body phrases |
| --- | --- | --- |
| `A/SKILL.md:48 to 53` | 16 | `account health`, `health score`, `health check`, `which accounts need attention`, `portfolio review`, `book of business`, `should I be worried about`, `is this account healthy`, `risk signals`, `churn signals`, `early warning`, `NPS dropped`, `usage declined`, `customer went quiet`, `prioritize my accounts`, `triage my book` |
| `O/SKILL.md:47 to 53` | 21 | `new customer`, `just signed`, `onboarding`, `onboarding plan`, `success plan`, `first 90 days`, `kickoff call`, `sales handoff`, `what did sales promise`, `implementation`, `time to value`, `activation`, `go-live`, `stalled onboarding`, `customer not logging in`, `not started yet`, `implementation notes`, `status update for customer`, `messy notes to update`, `training schedule`, `rollout plan` |
| `Q/SKILL.md:45 to 50` | 16 | `QBR`, `quarterly business review`, `EBR`, `executive business review`, `business review prep`, `QBR deck`, `review meeting`, `value recap`, `what to present to customer`, `QBR for at-risk account`, `QBR with C-suite`, `post-QBR recap`, `QBR follow-up email`, `QBR action items`, `first QBR`, `90-day review` |
| `R/SKILL.md:47 to 53` | 22 | `renewal`, `renewal risk`, `renewal strategy`, `renewal forecast`, `churn`, `customer threatening to churn`, `save strategy`, `save this account`, `champion left`, `executive sponsor departed`, `key contact changed`, `competitor evaluation`, `RFP for replacement`, `looking at alternatives`, `downgrade request`, `budget cut`, `vendor review`, `contract restructuring`, `contract renewal in X months`, `renewal coming up`, `how do I keep this customer`, `they want to cancel` |
| `U/SKILL.md:46 to 51` | 17 | `upsell`, `upsell opportunity`, `expansion`, `cross-sell`, `customer hitting limits`, `usage growing`, `approaching plan limits`, `new department interested`, `they asked about [feature]`, `how to pitch expansion`, `when to upsell`, `expansion business case`, `NRR improvement`, `net revenue retention`, `grow the account`, `they're ready for more`, `natural expansion moment` |

| Skill | Description cues following the CSM introduction |
| --- | --- |
| A | asks about account health, churn risk, risk signals, portfolio prioritization or a book of business review, or says things like "should I be worried about this account", "my customer went quiet", "NPS dropped", "usage declined", "portfolio review", "book of business" or "which accounts are at risk" |
| O | mentions a new customer, onboarding, success plan, first 90 days, kickoff call, sales handoff, implementation plan, time to value or activation milestones, or says things like "customer just signed", "stalled onboarding", "customer not logging in", "sales promised something we don't have", "how to onboard this account" or "implementation notes to status update" |
| Q | mentions QBR, quarterly business review, EBR, executive business review, business review prep, QBR deck or value recap, or says things like "what should I present to the customer", "preparing for our quarterly review", "need a QBR brief", "post-QBR recap email", "QBR for an at-risk account" or "first QBR after onboarding" |
| R | mentions renewal, renewal risk, renewal strategy, churn threat or save strategy, or says things like "customer threatening to churn", "champion left and renewal is coming", "competitor evaluation", "they want to downgrade", "budget cut affecting renewal", "contract renewal in X months", "renewal forecast", "how to save this account", "RFP for replacement" or "vendor review" |
| U | asks about upsell, cross-sell, expansion opportunities or net revenue retention, or says things like "customer hitting limits", "new department interested", "how to pitch expansion", "when to upsell", "NRR improvement", "usage growing fast", "they asked about advanced features" or "expansion business case" |

Six local pairs deserve a routing test. These are predictions from the wording. No live misroute was observed or measured.

| Pair | Conflicting request | Why it could route incorrectly | Suggested decision |
| --- | --- | --- | --- |
| A and R | Which accounts might churn before renewal? | A:8 and 51 cover churn risk. R:47 to 48 claims churn and forecasts. | Use A for portfolio triage and R for a dated save or forecast. |
| A and O | A new customer stopped logging in. | A:53 describes declining usage. O:51 covers inactivity. The age rule is buried at A:43 and O:40. | Prefer O for initial activation before day 90. |
| O and Q | Prepare our first 90 day review. | O:48 claims the first 90 days. Q:50 claims the first review. O:40 gives age absolute priority. | Choose Q for a meeting brief and O for an activation plan. |
| A and Q | Review the health of an account at risk for a QBR. | A:48 to 51 covers reviews and risk. Q:46 to 48 includes broad review wording. | Use Q when the deliverable is a review brief. Score within Q if possible. |
| Q and R | Prepare a vendor review before renewal. | Q:46 includes review meeting. R:51 includes vendor review. | Separate customer value recaps from procurement decisions. |
| R and U | Can we expand at renewal to prevent churn? | R:40 forbids the pitch. U:26 allows a save exception but U:66,122 forbids the business case. | Set one rule for rescue upgrades before allowing a pitch. |

The remaining pairs A with U, O with R, O with U and Q with U have distinct primary outputs. For example, growth inside a QBR is a section of the brief.

`README.md:7` says `helix-gtm-suite` bundles the same skills. If both sets load together, these five local skills may compete with their suite counterparts. Those five possible pairs are conditional on both availability and shared routing. No second repository was opened. The following pairs use the local names as provisional suite labels. `Q/SKILL.md:126` names a proposal pattern without specifying another repository or its triggers.

| Local skill | Potential suite equivalent | Shared intent from README.md:13 to 17 |
| --- | --- | --- |
| `account-health-check` | `helix-gtm-suite` counterpart of `account-health-check` | Churn and portfolio review |
| `onboarding-plan` | `helix-gtm-suite` counterpart of `onboarding-plan` | Kickoff and activation |
| `qbr-prep` | `helix-gtm-suite` counterpart of `qbr-prep` | Quarterly and executive reviews |
| `renewal-save-plan` | `helix-gtm-suite` counterpart of `renewal-save-plan` | Renewal rescue |
| `upsell-and-expansion` | `helix-gtm-suite` counterpart of `upsell-and-expansion` | Upsell timing |

## 4. Scripts and tests

Zero executable tests and zero runnable scripts exist at the base. There is no package runner or example script input. No test changed the checkout. Git history confirms the removal of all five copies of `scripts/claim_ledger.py` in `4ead2112e7ef4418a40f8aa9cab3108198114706` on 2026-10-18.

| Check | Status | Evidence and scope |
| --- | --- | --- |
| Script inventory | Fail | `README.md:43` promises one ledger per skill. Zero of five are present. No historical code was run. |
| Structure and name checks | Pass | Both JSON files parsed, all five folders resolved, all YAML headers parsed and all 22 inline reference paths resolved. |
| Static trigger checks | Pass | All five phrase blocks found. Ten pair comparisons completed. See section 3 for semantic risks. |
| Marketplace update | Blocked | `CLAUDE.md:63` requires the Claude plugin command and marketplace access. The CLI lookup returned 1. |
| Local plugin install | Blocked | `CLAUDE.md:64` and `README.md:24 to 25` need the Claude runtime and a configured marketplace. No installation was attempted. |
| Live trigger for `account-health-check` | Blocked | `CLAUDE.md:65` needs Claude. `README.md:34` provides a prompt only. |
| Live trigger for `onboarding-plan` | Blocked | `CLAUDE.md:65` needs Claude. `README.md:35` provides a prompt only. |
| Live trigger for `qbr-prep` | Blocked | `CLAUDE.md:65` needs Claude. `README.md:36` provides a prompt only. |
| Live trigger for `renewal-save-plan` | Blocked | `CLAUDE.md:65` needs Claude. `README.md:37` provides a prompt only. |
| Live trigger for `upsell-and-expansion` | Blocked | `CLAUDE.md:65` needs Claude. No U example is included in the README. |
| Scenario evidence | Unavailable | `CLAUDE.md:44,48 to 51` lists scenarios and pending gates without runnable fixtures, assertions or transcripts. No commands exist for these gates. |

The three validation items amount to seven blocked checks when each skill gets its own trigger test. The four sample prompts are included in those five checks. No live test passed or failed. No key was requested.

## 5. Links and referenced files

| Reference | Result | Evidence |
| --- | --- | --- |
| Relative Markdown link | 1 of 1 resolves | `README.md:51` points to the root `LICENSE`. The plugin also has a matching license. |
| Inline paths in skill files | 17 of 17 resolve | A:19,65,68. O:19,66. Q:18,64. R:19,61,78. U:18,56. Each path is relative to the containing skill. |
| Glossary paths | 5 of 5 resolve | Line 19 of each `references/cs-metrics-glossary.md` points to the adjacent health model. The 22 paths together cover 19 distinct files. |
| Bare file mention | 1 of 1 resolves by context | `R/SKILL.md:129` shortens the playbook path already supplied at lines 61 and 78. There is no sibling file at the short path. |
| Related skills | 20 of 20 resolve | A:167, O:159, Q:170, R:176 and U:138 each name the other four skills. All six inline redirects in A and U also resolve. |
| Architecture and plugin source | Pass | `CLAUDE.md:16 to 29,35 to 37` maps to both manifests, all five folders and 15 copies of the three common files. `marketplace.json:11` resolves from the root. |
| Ledger files | 5 missing | `README.md:43` describes a script per skill. See section 4. |
| Additional reference | 1 count mismatch | `CLAUDE.md:29,45` overstates the count for A. No broken literal link. |
| Proposal pattern | 1 unresolved dependency | `Q/SKILL.md:126` invokes `sales-proposal-builder` without a local definition, path or instructions for when it is absent. |

### External URLs

Ten distinct URLs appear 11 times. These are literal strings from the base. No URL was opened for link checking.

| URL | Location |
| --- | --- |
| `https://github.com/shashwatgtm` | `marketplace.json:5` |
| `https://gtmhelix.com` | `README.md:3` |
| `https://github.com/shashwatgtm/helix-gtm-suite` | `README.md:7` |
| `https://tools.gtmhelix.com/plugins/b2b-customer-success/` | `README.md:9`, `plugin.json:10` |
| `https://kissflow.com/platform/` | `README.md:32` |
| `https://gtmhelix.com/about/` | `plugin.json:8` |
| `https://github.com/shashwatgtm/b2b-customer-success` | `plugin.json:11` |
| `https://github.com/shashwatgtm/b2b-customer-success#readme` | `plugin.json:13` |
| `https://github.com/shashwatgtm/b2b-customer-success/issues` | `plugin.json:14` |
| `https://tools.gtmhelix.com/privacy/` | `plugin.json:15` |

## 6. Owner text rules

There are 158 em dash occurrences on 143 lines across 25 files. Counts include headings, visible instructions, templates and repeated reference copies. A multiplier gives the number on a single line. All other listed lines contain one.

| File | Hits | Line numbers |
| --- | --- | --- |
| `CLAUDE.md` | 4 | 1, 33, 55, 56 |
| `A/SKILL.md` | 18 | 15, 17, 60, 65, 94, 107, 110, 111, 112, 113, 114, 115, 125, 129, 130, 153 × 2, 166 |
| `A/references/cs-metrics-glossary.md` | 2 | 43, 53 |
| `A/references/health-scoring-model.md` | 4 | 1, 19, 79, 80 |
| `A/references/input-rules.md` | 2 | 6, 22 |
| `O/SKILL.md` | 28 | 15, 17, 27, 41, 58, 66, 75, 79, 95 × 3, 103 × 2, 107 × 2, 111 × 2, 115 × 2, 121, 126, 132 × 2, 135 × 2, 138, 145, 158 |
| `O/references/cs-metrics-glossary.md` | 2 | 43, 53 |
| `O/references/health-scoring-model.md` | 4 | 1, 19, 79, 80 |
| `O/references/input-rules.md` | 2 | 6, 22 |
| `O/references/onboarding-plan-template.md` | 2 | 1, 87 |
| `Q/SKILL.md` | 22 | 14, 16, 26, 55, 65, 66, 67, 68, 69, 70, 71, 74, 81, 113, 122 × 2, 126 × 2, 130, 141 × 2, 169 |
| `Q/references/cs-metrics-glossary.md` | 2 | 43, 53 |
| `Q/references/health-scoring-model.md` | 4 | 1, 19, 79, 80 |
| `Q/references/input-rules.md` | 2 | 6, 22 |
| `Q/references/qbr-structure.md` | 5 | 1, 23, 24, 31, 89 |
| `R/SKILL.md` | 16 | 15, 17, 27, 97, 110, 112, 115 × 2, 120, 129, 135, 154, 156, 161 × 2, 175 |
| `R/references/cs-metrics-glossary.md` | 2 | 43, 53 |
| `R/references/health-scoring-model.md` | 4 | 1, 19, 79, 80 |
| `R/references/input-rules.md` | 2 | 6, 22 |
| `R/references/renewal-playbook.md` | 6 | 1, 16, 22, 80, 89, 120 |
| `U/SKILL.md` | 13 | 14, 16, 40, 41, 42, 76, 83, 104 × 2, 123, 124, 132, 137 |
| `U/references/cs-metrics-glossary.md` | 2 | 43, 53 |
| `U/references/expansion-signals.md` | 4 | 1, 53, 54, 121 |
| `U/references/health-scoring-model.md` | 4 | 1, 19, 79, 80 |
| `U/references/input-rules.md` | 2 | 6, 22 |

| Other rule | Hits | Evidence |
| --- | --- | --- |
| En dash | 0 | All tracked files. |
| Spaced hyphen as punctuation | 0 | 22 literal matches were checked below. |
| Exclamation mark | 0 | All tracked files. |
| Prohibited Product Hunt comparison | 0 | No Product Hunt reference or prohibited comparison found. |
| Identified client or prospect name | 0 confirmed | `README.md:30,32,34 to 37` names a public example provider and explicitly distinguishes it from the unnamed account. The provider is flagged for owner review because the disclaimer does not address prospect status. No private identity is reproduced. |

All 20 spaced subtraction signs occur twice on line 7 and twice on line 9 of each glossary in A, O, Q, R and U. The other two matches are indented list markers in `A/SKILL.md:122` and `R/SKILL.md:120`. The latter line also contains a punctuation hit counted above. Markdown delimiters and ordinary compound words were excluded.

## 7. Claims and figures

Each row groups closely related statements by source location. A bare skill letter points to its `SKILL.md`. All glossaries, all input rules and all health models mean the same numbered lines in each of the five copies. O template, Q structure, R playbook and U signals refer to the one additional reference in each named folder. Line numbers refer to the base.

### Evidence review

These 28 groups need a source, qualification or owner verification. A nearby author credit or general link alone does not validate performance, a benchmark or a business relationship. The product quotation in `README.md:32` has a direct URL and is excluded. No external source was fetched.

| ID | Location | Claim to check |
| --- | --- | --- |
| 1 | All glossaries:7 | NRR target of at least 100%. Clarify whether this is a floor or an industry target. |
| 2 | All glossaries:9 | GRR targets of at least 90% for enterprise and 80% for SMB. |
| 3 | All glossaries:13 | Annual B2B SaaS logo churn target below 5%. |
| 4 | All glossaries:21 | B2B SaaS NPS benchmark of 30 to 50. Also verify the scale from negative 100 to positive 100 and promoter and detractor cutoffs of 9 to 10 and 0 to 6. |
| 5 | All glossaries:23 | Typical CSAT scales of 1 to 5 or 1 to 10. |
| 6 | All glossaries:25,33,35,39,41 | Lower effort, faster value and activation predict retention. Falling attendance and longer replies signal risk. Verify each association. |
| 7 | All glossaries:47 | Renewal targets of at least 90% of logos and 95% of ARR. |
| 8 | All glossaries:49 | Industry save rate of 25% to 40%. |
| 9 | All glossaries:51 | Typical onboarding duration of 90 days. |
| 10 | All glossaries:57 | Accounts per CSM of 10 to 30 for enterprise, 30 to 80 for mid market and 80 to 200 or more for SMB. |
| 11 | All glossaries:61 | Portfolio alert above 15% of ARR at risk. |
| 12 | A:33 | An individual CSM manages 20 to 80 accounts. |
| 13 | O:27,41,42 | The first 90 days determine retention, onboarding churn is most preventable, handoff gaps rank first and early value outweighs rollout. |
| 14 | O:75 | Turning implementation notes into a professional update takes 30 seconds. |
| 15 | Q:41 and Q structure:89 | Preparation takes under 30 minutes. Identify this as a target unless measured. |
| 16 | R:27 | Every renewal loss is attributed to starting too late. No evidence supports a universal cause. |
| 17 | R:58,155,158,168 | Claims about how renewals start, downgrades, hesitation and which objections discounts address need qualification. |
| 18 | U:40 to 42,124 and U signals:5 | Usage signals rank first, while a higher tier feature request is also called strongest. Missing a budget cycle costs 12 months. |
| 19 | U:76,125 and U signals:40 | Extrapolated seat pricing almost never matches actual pricing and renewal bundles may improve terms. |
| 20 | U signals:75,121,124,127,130 | Comparable customer savings, projected overages, achieved ROI and budget timing require account evidence before use. The placeholders supply none. |
| 21 | README.md:3,5,55 and CLAUDE.md:71 | Verify author role, consulting affiliation and ownership of the method against an approved bio. A homepage alone does not establish each assertion. |
| 22 | marketplace.json:4 to 7,12 and plugin.json:5 to 8 | Verify the owner, author and method attribution. The two author URLs identify profiles but give no specific evidence for the method. |
| 23 | A:11 to 12,162,166. O:11 to 12,154,158. Q:11,165,169. R:11 to 12,171,175. U:10 to 11,133,137 | Five descriptions, output policies and attribution sections repeat the creator, firm and method claims. |
| 24 | README.md:7,9 | Confirm compatibility with both Claude products, parity with the other suite and real example outputs. Adjacent destinations were recorded but their contents were not checked. |
| 25 | README.md:30,32 | The public example provider is described as having no customer, partner or endorsement relationship. The adjacent product page sources the product quote only. |
| 26 | README.md:39,43 and CLAUDE.md:55 to 58 | Claims of missing data safeguards, local execution, one ledger per skill, no transmission, session only processing and provider terms need evidence. The ledger count conflicts with the tree. |
| 27 | CLAUDE.md:35,44 to 47 | Verify approval on 4 Oct 2026, 10 or more scenarios per requirement, 50 or more across five modes, three common and five special references, two levels, eight sections, five completed skills and resolution of issues 1 to 3. The tree supports only four special files. |
| 28 | README.md:51 and both LICENSE files:3 | Check the 2026 rights notice and ownership. The license text is present. No separate ownership record is supplied. |

### Internal figures and examples

These 20 additional groups distinguish design choices, templates and declared examples from measured results. Some instructions point to a local rubric. The rubric documents the rule but provides no empirical basis for the numbers. Section numbers, list numbering, identifiers, version strings and empty variables are not statistics.

| ID | Location | Figures and assumptions |
| --- | --- | --- |
| 1 | README.md:5,13 to 17 and CLAUDE.md:5 to 11,65 | Five skills, six health signals, four onboarding phases over 90 days, seven QBR sections and a 180 day renewal cadence. Compare the SMB exception below. |
| 2 | CLAUDE.md:34,38,40,48 to 51 | Two question cap, eight gates, five audit layers, 10 to 15 scenarios and the 5Q × 3P protocol. These are requirements. G5 through G8 show pending. |
| 3 | README.md:32,34 to 37 | Synthetic examples only. Usage down 30% over two months, NPS 6, renewal in five months, ARR 80k, 200 seats, 90 day plan, two escalations and 120 days to renewal. |
| 4 | CLAUDE.md:56 and all glossaries:15 | Illustrations of $95K ARR with 200 employees and a comparison of $500K with $5K. |
| 5 | All input rules:3 to 6,34,40 to 44 | One input, 4 to 8 selected slides, two questions and 50 to 60 slide decks. Batch sizes are 5 to 15 for health, 1 for QBR, 1 to 5 for renewal, 3 to 8 for expansion and 1 to 3 for onboarding. |
| 6 | A:19, O:19, Q:18, R:19, U:18 and all input rules:47 to 49 | Two question limit. Four or more signals yield a full assessment, two or three a partial one and zero or one no score. Compare all health models:104 to 106. |
| 7 | A:6 to 7,27,65 to 77,107 to 115 and all glossaries:19 | Six signals total 100. The glossary links to the model, which gives internal rules without validation data. |
| 8 | All health models:3 to 15,21 to 29,35 to 43 | Adoption, engagement and value each carry 20%. Each uses 17 to 20, 13 to 16, 9 to 12, 5 to 8 and 0 to 4 points. Adoption breaks at 80%, 60%, 40% and 20%. Check 30 day adoption, 24 and 48 hour responses, one week and 30 days of silence. |
| 9 | All health models:33,47 to 59,61 to 69 | Subtract 4 after a champion leaves within 90 days. Sentiment and commercial health each carry 15%. Bands are 13 to 15, 10 to 12, 7 to 9, 4 to 6 and 0 to 3. Response bands are 9 to 10, 7 to 8, 5 to 6, 3 to 4 and 0 to 2. Check the 90 day escalation window and score 6 after 8 versus after 5. |
| 10 | All health models:73 to 81,91 to 94 | Expansion weighs 10% with 9 to 10, 7 to 8, 5 to 6, 3 to 4 and 0 to 2 points. Total bands of 80 to 100, 60 to 79, 40 to 59 and 0 to 39 drive monthly, fortnightly, weekly or immediate action. |
| 11 | A:42 to 43,142,147,150,160 to 161 | Three years of history versus three weeks of silence, 90 day redirect, top two or three accounts, two weeks versus two months, two corroborating signals for Critical and score 55 with three versus six signals. |
| 12 | A:86 to 89 and R:89 to 92 | $250K or more, $100K to $250K, $50K to $100K and below $50K control same day and 48 hour escalation. The adjacent ranges share endpoints. |
| 13 | A:95 to 102, O:80 to 87, Q:82 to 89, R:98 to 105 and U:84 to 91 | Five summary lines, up to five words for risk and a single top action. A:153 and R:161 ask for one alternative, verification within 48 hours and no 100% certainty. |
| 14 | O:4 to 8,33,40,43,48,61 to 72,102 to 116,144 to 145,152 and O template:3 to 5,23,41,58,120 to 123 | First week checklist. Four phases cover days 1 to 14, 15 to 30, 31 to 60 and 61 to 90. Escalate at day 20 or after three weeks. Foundation is mandatory even for returning accounts. |
| 15 | O template:11,18,36,71 to 73,92,103,106 | Three to five outcomes by day 90, day 5 kickoff and day 20 login checks, health below 60 or no value or expansion at day 90, five missing answers and maximum five criteria. The example cuts 10 hours to 3 by day 45. |
| 16 | O:61 to 63 and O template:134 to 150 | Enterprise starts at 200 employees and $100K ARR with four phases, weekly then biweekly meetings and sponsor review at day 60. Mid market spans 50 to 200 and $20K to $100K with four phases. SMB below 50 and $20K gets two phases over 60 days, day 30 review and three bullets. |
| 17 | Q:6,26,32,39,50,58 to 71,77,94,98 to 126,138,144,156,162 and Q structure:3 to 45,56 to 75,82,85 | Seven sections with one slide each versus 1, 2, 1 to 2, 1, 1, 1, 1 slides and 1, 2 to 3, 1 to 2, 1, 1 to 2, 1, 1 to 2 paragraphs. Health out of 100. Risk section 5 precedes value for risk cases. Replace section 6. Executive focus on 1, 2, 5, 7. Meetings of 20 or 45 minutes versus 20 to 30 or 30 to 45. First review at day 90 versus 90 days after onboarding. Recap within 24 hours with one or two sentences per highlight or risk. |
| 18 | R:7,27,42,69 to 79,112,123 to 125,133,154 and R playbook:3 to 35,82,94 | 180, 120, 90, 60 and 30 day checkpoints, daily action if unsigned within 30 days, replacement contact within two weeks, relationship within 30 days, four week save outline and 90 day value plan. |
| 19 | R:61 to 66,110,166 and R playbook:48 to 69 | Ten factors, utilization at 70% or higher versus below 50%, score bands 80 to 100, 60 to 79, 40 to 59, 20 to 39 and 0 to 19. No calculation or calibration supports a probability percentage. |
| 20 | U:6,26,56 to 63,74,96,109 to 114,130 and U signals:3 to 5,13,15,23,25,35,37,43,51 to 55,63 to 83 | Health below 60 stops expansion. Four categories yield zero through four signals. Two allow a recommendation and three or four a five part case. Check usage above 70% and at 90%, two weeks after change, Q1 budget timing and four to six weeks of lead time. |

## 8. Manifest and version

| Check | Result | Evidence |
| --- | --- | --- |
| JSON and identity | Pass | Both parse. The plugin name, display name and description agree at `marketplace.json:10 to 13` and `plugin.json:2 to 5`. |
| Versions | One declared | `plugin.json:4` is `1.2.6`. Neither the marketplace nor its plugin entry declares a version. No conflicting value exists. Two independent versions cannot be compared. |
| Skill membership | 5 of 5 discovered | Neither manifest enumerates skills. `CLAUDE.md:37` specifies automatic discovery. The five folders match `README.md:13 to 17` and `CLAUDE.md:7 to 11` exactly. A literal manifest list comparison is unavailable. |
| Required directory fields | 1 missing | `CLAUDE.md:35` lists `termsOfServiceUrl`. `plugin.json:13 to 16` goes from documentation and support to privacy and keywords without it. This is a repository requirement. |
| Marketplace fields | Pass | All four fields specified by `CLAUDE.md:36` are present in the entry on lines 10 to 13. |

## 9. Decision and proposed fixes

| Decision | Reason |
| --- | --- |
| Resolve findings before relying on the published instructions | The ledger inventory is wrong, the renewal percentage cannot be reproduced and live routing remains unverified. |
| Report only | The base tree was clean after checks. No other file needed restoration. No proposed change was applied. |

1. Correct `README.md:43` and `CLAUDE.md:29,45,57` so file counts and privacy promises reflect the shipped contents and the host boundary.
2. Specify the calculation or use qualitative bands in `R/SKILL.md:110` and `R/references/renewal-playbook.md:48 to 69`. Define missing signal normalization and a zero floor in each `health-scoring-model.md:33,104 to 106` so a sparse account cannot receive a misleading score.
3. Add the approved terms location to `plugin.json` or reconcile `CLAUDE.md:35` with the actual directory contract. Keep one authoritative version.
4. Add exclusions to all five descriptions. Reconcile `R/SKILL.md:40` with `U/SKILL.md:26,66,122` and test the six ambiguous prompts in section 3.
5. Align `O/SKILL.md:63,69,152` with `onboarding-plan-template.md:147`. The two phase SMB plan omits the mandatory Foundation phase. Resolve the overlapping segment boundaries.
6. Align `Q/SKILL.md:61,126,156` with `qbr-structure.md:13,20,72`. Agree on first review timing and slide counts, and explain the proposal pattern locally.
7. Source or qualify the section 7 benchmarks and time promises. Review the public example for prospect status and revise the lines in section 6 under the owner rules.
8. Supply fixtures for `CLAUDE.md:44,48 to 50,63 to 65`, including an expansion prompt missing from `README.md:34 to 37`. Verify install and all five routes in Claude.

## Command record

Commands ran from the checkout except the initial workspace lookup. The table records shell exits through the audit cutoff. Exit 1 for Claude means no CLI was found. Exit 1 for the Git setting means no value was configured. No tag operation was performed.

| Order | Shell command | Exit |
| --- | --- | --- |
| 1 | `ls -d .git b2b-customer-success` | 0 |
| 2 | `git remote get-url origin` | 0 |
| 3 | `git status --short --branch` | 0 |
| 4 | `git rev-parse HEAD` | 0 |
| 5 | `git ls-remote --symref origin HEAD refs/heads/codex/release-check-b2b-customer-success-20261224` | 0 |
| 6 | `git switch -c codex/release-check-b2b-customer-success-20261224 4bdee978a777dba320dd0af9d9f643b92ebabdde` | 0 |
| 7 | `git ls-files` | 0 |
| 8 | `python3 -c 'import json,pathlib; print(json.dumps({str(p):p.read_text() for p in pathlib.Path(".").rglob("*") if ".git" not in p.parts and p.is_file()},ensure_ascii=False))'` | 0 |
| 9 | `command -v claude` | 1 |
| 10 | `git log --format='DATE %cs' --name-only HEAD` | 0 |
| 11 | `git rev-parse --is-shallow-repository` | 0 |
| 12 | `git ls-files --stage` | 0 |
| 13 | `git log -1 --format='%H %cs' --name-status -- '*/scripts/claim_ledger.py'` | 0 |
| 14 | `python3 -c 'import yaml,pathlib; print([(p.parent.name,len(y["name"]),len(y["description"]),len(y["description"].strip()),y["name"]==p.parent.name) for p in sorted(pathlib.Path("plugins").rglob("SKILL.md")) for y in [yaml.safe_load(p.read_text().split("---")[1])]])'` | 0 |
| 15 | `git status --short --untracked-files=all` | 0 |
| 16 | `git log -1 --format='%H %cs'` | 0 |
| 17 | `git diff --exit-code HEAD --` | 0 |
| 18 | `git ls-tree -r --name-only HEAD` | 0 |
| 19 | `git branch --show-current` | 0 |
| 20 | `git config --get push.followTags` | 1 |
| 21 | `python3 -c 'from pathlib import Path; import json; m=json.loads(Path(".claude-plugin/marketplace.json").read_text())["plugins"][0]; p=Path(m["source"]); j=json.loads((p/".claude-plugin/plugin.json").read_text()); assert all(m[k]==j[k] for k in ("name","displayName","description")); print(j["version"],sorted(x.name for x in (p/"skills").iterdir() if (x/"SKILL.md").is_file()))'` | 0 |
| 22 | `python3 -c 'from pathlib import Path; import re; paths=list(Path("plugins").rglob("*.md")); refs=[p.parent/r for p in paths for r in re.findall(r"\x60([\w/-]+\.md)\x60",p.read_text())]; print(len(refs),len(set(refs))); assert all(p.is_file() for p in refs) and Path("LICENSE").is_file()'` | 0 |
| 23 | `python3 -c 'from pathlib import Path; import itertools,re; sets=[set(re.findall(chr(34)+"(.+?)"+chr(34),p.read_text().split("## Trigger Phrases")[1].split("## Workflow Steps")[0].lower())) for p in sorted(Path("plugins").rglob("SKILL.md"))]; print([len(s) for s in sets], [sorted(a.intersection(b)) for a,b in itertools.combinations(sets,2)])'` | 0 |
| 24 | `python3 -c 'from pathlib import Path; import re; s="\n".join(p.read_text() for p in Path(".").rglob("*") if ".git" not in p.parts and p.is_file()); print(len(s.split()),[s.count(chr(c)) for c in (8212,8211,33)],s.count(" "+chr(45)+" "),len(re.findall(r"https?://",s)))'` | 0 |
| 25 | `cat RELEASE-CHECK-20261224.md` | 0 |
| 26 | `git status --short --untracked-files=all` | 0 |
| 27 | `python3 -c 'from pathlib import Path; s=Path("RELEASE-CHECK-20261224.md").read_text(); assert all(chr(i) not in s for i in (8211,8212,33)) and " "+chr(45)+" " not in s; print(len(s.splitlines()))'` | 0 |

GitHub repository metadata and the main commit were read through the connector. The required memory lookup was read only. These calls, in memory scans of the exported files, manual review and the report editor have no shell exit code. The delivery receipt accompanies this report in the reply because the commit, push and remote verification occur after the file is finalized.

### Delivery commands

The numbers below identify the commands in the separate exit receipt.

| ID | Command |
| --- | --- |
| D1 | `git add -- RELEASE-CHECK-20261224.md` |
| D2 | `git diff --cached --check` |
| D3 | `git diff --cached --name-status` |
| D4 | `git commit --only -m 'Document customer success release checks [skip netlify] [skip ci]' -- RELEASE-CHECK-20261224.md` |
| D5 | `git diff --name-status 4bdee978a777dba320dd0af9d9f643b92ebabdde HEAD` |
| D6 | `git status --short --branch` |
| D7 | `git push --no-follow-tags origin HEAD:refs/heads/codex/release-check-b2b-customer-success-20261224` |
| D8 | `git rev-parse HEAD` |
| D9 | `git ls-remote origin refs/heads/codex/release-check-b2b-customer-success-20261224 refs/heads/main` |
