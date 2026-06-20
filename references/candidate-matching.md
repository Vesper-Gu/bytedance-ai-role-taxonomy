# Candidate Matching

Use this reference only when the user provides a resume/profile or asks for personalized matching.

## Resume Parsing

Extract only evidence supported by the resume. Separate:

- proven strengths;
- plausible but unsupported positioning;
- missing evidence;
- skill gaps.

Do not include raw personal contact details in the report.

Do not save the structured profile to disk unless the user explicitly asks for a saved profile artifact. If saving is requested, remove direct contact details by default.

## Matching Method

Score each role category qualitatively against:

- domain fit;
- transferable experience;
- technical readiness;
- product/operations readiness;
- data analysis readiness;
- governance/compliance awareness;
- evidence strength in resume;
- interview risk.

Use three buckets:

1. `最优先方向`: strong evidence and realistic skill gap.
2. `可以尝试方向`: partial evidence, needs portfolio or skill proof.
3. `暂不优先方向`: high mismatch, high technical barrier, or weak evidence.

## Required Output For Each Recommended Direction

For every direction, include:

- why it fits the candidate;
- how to position the resume;
- likely interview questions;
- missing skills or proof;
- one concrete project or portfolio artifact to build.

## No Resume Case

If no resume/profile is available, write:

`未提供候选人画像，本节仅给出通用建议。`

Then provide generic role-fit notes without claiming personalized suitability.

## Resume Evidence Standard

When making a match claim, cite the type of resume evidence supporting it:

- `direct evidence`: same function/domain/tool appears in resume;
- `transferable evidence`: adjacent skill or domain can plausibly transfer;
- `gap`: recommendation depends on missing proof, project work, or additional learning.

Avoid saying a role is a strong fit when the evidence is only interest without experience or project proof.
