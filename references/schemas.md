# Schemas

Use these schemas when creating raw data, candidate profiles, and final reports.

## Raw Role Fields

Save one row per collected role:

- `role_id`
- `role_title`
- `source_url`
- `source_site`
- `city`
- `department`
- `role_type`
- `job_description`
- `requirements`
- `matched_keywords`
- `inferred_ai_category`
- `inferred_function`
- `seniority_or_target`
- `collected_at`
- `status_note`
- `duplicate_group`
- `notes`

If the list page lacks requirements and detail pages are not opened, set `requirements` to a clear limitation note rather than leaving it ambiguous.

## Candidate Profile

Create this only when the user provides a resume/profile or explicitly requests personalization.

Default behavior: use the profile in memory for matching. Do not save `candidate_profile_YYYY-MM-DD.json` unless the user explicitly asks to save the structured profile.

```json
{
  "education": [],
  "work_experience": [],
  "projects": [],
  "domain_expertise": [],
  "technical_skills": [],
  "product_and_ops_skills": [],
  "compliance_and_risk_skills": [],
  "languages_and_markets": [],
  "career_interests": [],
  "evidence_gaps": [],
  "positioning_summary": "",
  "role_matching_lenses": []
}
```

Do not include phone numbers, email addresses, IDs, precise addresses, or other direct contact details in the final report unless the user explicitly asks.

If saving a profile with consent, include a `source_note` field explaining whether it came from resume text, a resume file, or a user-authored structured profile.

Use `templates/candidate_profile_template.json` when the user prefers to fill a structured profile directly.

## Report Structure

Use this order:

1. 检索说明
2. 总体观察
3. AI 实习岗位分类总览
4. 各分类详细分析
5. 技能栈地图
6. 候选人画像与投递建议
7. 岗位分类与技能栈矩阵
8. 代表性岗位样本
9. 后续行动计划
10. 附录说明

The report body must not list every role. Full role lists belong only in raw CSV/JSON.

## Required Tables

`AI 实习岗位分类总览` table columns:

- `一级分类`
- `二级分类`
- `典型业务线`
- `典型岗位标题关键词`
- `核心工作内容`
- `技能栈`
- `技术门槛`
- `候选人适配判断`

`岗位分类与技能栈矩阵` table columns:

- `岗位分类`
- `业务理解`
- `数据分析`
- `AI 产品理解`
- `技术要求`
- `运营能力`
- `合规/治理意识`
- `候选人适配度`

`代表性岗位样本` fields:

- `岗位标题`
- `所属分类`
- `业务线`
- `为什么具有代表性`
- `链接`
