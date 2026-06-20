---
name: bytedance-ai-role-taxonomy
description: Build reusable AI internship role taxonomy reports from public official recruiting pages, especially ByteDance campus recruiting. Use when the user asks to collect AI-related internship roles, classify role categories/business lines/skill stacks, preserve raw role data, or match role categories to a user-provided resume or candidate profile.
---

# ByteDance AI Role Taxonomy

Use this skill to produce a role-classification map from public official recruiting information. It is not a job-list generator: the raw role table is preserved separately, while the final report summarizes role categories, business lines, capability requirements, skill stacks, and application strategy.

## Workflow

1. Clarify personalization.
   - If the user wants candidate-fit analysis, ask for a resume, pasted resume text, or structured candidate profile.
   - If no resume/profile is provided, produce a non-personalized taxonomy report and label matching sections as generic.
2. Read `references/source-config.md`, then collect role data only from official public recruiting pages using normal UI search, filters, and rendered pagination.
3. Save raw role data before analysis.
4. Run or follow `scripts/normalize_roles.py` to normalize fields, classify roles, assign duplicate groups, and generate a report scaffold.
5. Classify role categories from collected role text; do not invent categories unsupported by the data.
6. If a resume/profile is available, read `prompts/resume_profile_prompt.md`, extract a structured candidate profile, and match roles only from that profile.
7. Write an Obsidian-ready report that summarizes categories, skills, representative samples, and action plans without listing every role.

## References

- Read `references/compliance.md` before any browser collection.
- Read `references/source-config.md` before selecting sources, keywords, filters, or pagination strategy.
- Read `references/schemas.md` before creating raw data, candidate profile JSON, or final report sections.
- Read `references/taxonomy.md` before assigning role categories.
- Read `references/candidate-matching.md` when the user provides a resume or wants personalized fit analysis.
- Read `prompts/main_prompt.md` if the user asks for a reusable prompt or wants to run the workflow manually.
- Read `prompts/resume_profile_prompt.md` before converting resume text into a candidate profile.
- Use `templates/retrieval_log_template.csv` for the required retrieval log.
- Use `templates/candidate_profile_template.json` when the user wants to provide a structured profile instead of a resume.

## Public-use contract

This skill must not contain a built-in candidate profile. Do not assume the user's background from examples, previous runs, or the skill author's profile. Do not persist a user's resume or personal data inside reusable skill examples.

## Rules

- Use only normal public recruiting pages, visible search/filter UI, and rendered pagination.
- Do not log in, apply, submit forms, scrape personal information, bypass access limits, reverse private APIs, use proxy pools, solve CAPTCHAs, or hide browser fingerprints.
- Stop immediately if CAPTCHA, rate-limit, abnormal-access, login-wall, or risk-control prompts appear.
- Save complete raw rows that are collected, including official URLs, matched keywords, role text, inferred category, and collection notes.
- The final report should not list every role. It should show taxonomy, representative samples, skill matrix, and application strategy.
- Mark sample limitations honestly, especially when detail pages are not opened for every row.

## Outputs

- `output/raw_bytedance_ai_intern_roles_YYYY-MM-DD.csv`
- `output/raw_bytedance_ai_intern_roles_YYYY-MM-DD.json`
- `output/字节跳动AI实习岗位分类图谱_YYYY-MM-DD.md`
- Retrieval log with source URLs, keywords, filters, and page counts.
- Optional `candidate_profile_YYYY-MM-DD.json` only when the user explicitly asks to save the structured profile.
