# Taxonomy Guidance

Use collected role text to infer categories. Do not force a category when sample evidence is weak; mark it as sample-limited or cross-functional.

## Core Categories

### AI 原生产品类

Signals: AI product, Agent, workflow, bot, platform, assistant, RAG, knowledge QA, model capability productization.

Typical work: product definition, requirement decomposition, model capability evaluation, metrics, PRD/prototype, cross-functional execution.

### AI 产品运营类

Signals: product operations, user operations, expert operations, growth, community, creator ecosystem, template/plugin/bot ecosystem.

Typical work: user/expert supply, feedback loops, operational strategy, SOPs, project delivery, quality/cost control.

### AI 商业化与 ToB 类

Signals: commercialization, FDE, solution, customer success, sales support, channel, industry operation, enterprise workflow.

Typical work: customer research, AI demo/workflow building, scenario solution, ROI narrative, sales/partner enablement.

### AI 数据与策略类

Signals: data product, model evaluation, benchmark, annotation, quality, data strategy, data production, model effect analysis.

Typical work: training/evaluation data design, quality standards, evaluation framework, data pipeline, model improvement feedback.

### AI 内容生态类

Signals: AIGC, image/video generation, editing, templates, creator supply, content quality, multimodal content.

Typical work: content supply strategy, creator incentives, generated content evaluation, template/material ecosystem.

### AI 安全、治理与合规类

Signals: content safety, platform governance, privacy, risk control, compliance, trust and safety, GRC, model output risk.

Typical work: rule design, risk review, incident analysis, governance strategy, safety operations, compliance process.

### AI 技术研发类

Signals: algorithm, backend, frontend, model training/inference, infrastructure, multimodal, NLP/CV, recommendation/search, AI chip.

Typical work: model capability, engineering platform, infrastructure, algorithm optimization, system reliability.

### AI 研究与行业分析类

Signals: strategy, industry research, competitor analysis, policy, regulation, trend research.

Typical work: industry tracking, competitive intelligence, strategic memo, policy/regulation analysis.

## Classification Rules

- Prefer role title and function over broad department names.
- Treat business-line names as context, not category proof.
- For R&D roles, classify as technical unless the title/function clearly indicates governance, data strategy, product, or operations.
- For duplicated roles across cities, keep each raw row but assign the same `duplicate_group` when title, department, and function are substantially the same.
- Mark categories with very few examples as `样本较少`.
