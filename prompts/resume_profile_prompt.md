# Resume To Candidate Profile Prompt

Convert the user's resume into a structured candidate profile for role-taxonomy matching.

Rules:

- Extract only information supported by the resume text.
- Do not infer sensitive traits or private attributes.
- Keep raw personal contact information out of the final report unless the user explicitly asks to preserve it.
- Separate evidence-backed strengths from gaps or assumptions.
- If the resume is missing target direction, ask the user for preferred functions, locations, and constraints before making strong recommendations.

Return this structure:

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

Use `role_matching_lenses` to express how the candidate should be evaluated against role categories, for example: AI product, AI operations, model evaluation, governance/compliance, content ecosystem, ToB solutions, industry research, or technical R&D.
