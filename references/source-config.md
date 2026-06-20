# Source And Keyword Config

Use this reference before collecting roles.

## Official Source Priority

Prefer official public recruiting pages:

1. `https://jobs.bytedance.com/campus`
2. `https://jobs.bytedance.com/campus/position`
3. `https://jobs.bytedance.com`
4. `https://joinbytedance.com/earlycareers`
5. `https://jobs.bytedance.com/en/students`

If official pages are unavailable or blocked, do not work around the block. Record the failure and produce a partial report if enough data exists.

## ByteDance Campus Filters

When the ByteDance campus page exposes these filters in the normal UI, cover internship-oriented projects:

- `ByteIntern`
- `日常实习`
- `前沿技术领域人才实习招聘`
- `Seed大模型人才实习招聘`

Use visible filter labels first. Query parameters may change and should be treated as implementation details verified against rendered page state.

## Keyword Groups

AI core:

- `AI`
- `人工智能`
- `大模型`
- `AIGC`
- `生成式 AI`
- `LLM`
- `RAG`
- `Workflow`
- `Bot`
- `助手`
- `智能体`
- `Agent`
- `多模态`
- `机器学习`
- `深度学习`
- `算法`
- `模型`
- `推荐`
- `搜索`

ByteDance AI businesses:

- `豆包`
- `Coze`
- `Seed`
- `火山引擎`
- `剪映`
- `CapCut`
- `即梦`
- `智能创作`
- `智能客服`
- `智能推荐`
- `内容理解`
- `广告算法`
- `商业化`
- `云服务`
- `数据智能`

Functions and non-R&D entry points:

- `产品`
- `产品经理`
- `产品运营`
- `用户运营`
- `内容运营`
- `策略运营`
- `商业化运营`
- `增长`
- `数据产品`
- `数据分析`
- `平台治理`
- `内容安全`
- `风控`
- `合规`
- `解决方案`
- `客户成功`
- `行业研究`

## Collection Strategy

- Start with broad AI keywords and internship filters.
- Add Chinese/business/function keywords to catch roles that do not use literal `AI` in the title.
- Deduplicate by official role URL or role ID.
- Keep separate raw rows for the same role opened in different cities, but use `duplicate_group` for substantially identical title/department/function roles.
- If a keyword returns too many results for a low-frequency pass, record the cap and limitation in the retrieval log.
- Verify that each retained row contains an AI-family signal in title, department, description, or requirements.

## Retrieval Log Fields

For every search page, record:

- `source_site`
- `search_keyword`
- `project_filter`
- `function_filter`
- `location_filter`
- `page`
- `result_count_reported`
- `result_count_rendered`
- `source_url`
- `collected_at`
- `status_note`

Use `templates/retrieval_log_template.csv` as the table header when creating a reusable log.
