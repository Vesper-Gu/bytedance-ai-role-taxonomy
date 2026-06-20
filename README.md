# ByteDance AI Role Taxonomy

面向公开招聘信息的 AI 实习岗位分类图谱 Skill。它用于从官方招聘页面收集 AI 相关实习岗位，保留原始岗位数据，并生成适合放入 Obsidian 的岗位分类、能力要求、技能栈和投递策略分析。

这个 Skill 不是岗位清单生成器。完整岗位列表会保存为 CSV/JSON，最终报告只展示分类、趋势、代表性样本和行动建议。

## 适用场景

- 梳理字节跳动等公司 AI 实习岗位生态。
- 将 AI 岗位按产品、运营、商业化、数据策略、内容生态、治理合规、技术研发、行业研究等方向归类。
- 追踪不同时间点的岗位结构变化。
- 在用户提供简历或候选人画像后，分析岗位类别与个人背景的匹配度。
- 生成可复核的原始数据、检索日志和 Obsidian Markdown 报告。

## 核心原则

- 只使用官方公开招聘页面。
- 只通过正常网页 UI 搜索、筛选、翻页和查看详情。
- 不登录、不投递、不提交表单、不采集个人信息。
- 不绕过验证码、登录墙、频控、风控或访问限制。
- 遇到异常访问、验证码、频繁请求提示或官方页面不可用时立即停止，并记录原因。
- 不内置任何个人简历或作者背景；个性化匹配必须来自用户当次提供的简历或结构化候选人画像。

## 文件结构

```text
bytedance-ai-role-taxonomy/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── prompts/
│   ├── main_prompt.md
│   └── resume_profile_prompt.md
├── references/
│   ├── candidate-matching.md
│   ├── compliance.md
│   ├── schemas.md
│   ├── source-config.md
│   └── taxonomy.md
├── scripts/
│   └── normalize_roles.py
└── templates/
    ├── candidate_profile_template.json
    ├── obsidian_taxonomy_template.md
    └── retrieval_log_template.csv
```

## 使用方式

在支持 Skills 的环境中，可以这样请求：

```text
Use $bytedance-ai-role-taxonomy to collect public AI internship roles from ByteDance official recruiting pages and generate an Obsidian-ready taxonomy report.
```

如果需要个性化匹配，可以同时提供简历文本、简历文件或结构化候选人画像：

```text
Use $bytedance-ai-role-taxonomy. I will provide my resume; please parse it into a candidate profile first, then match role categories to my profile.
```

如果没有提供简历，Skill 会生成非个性化岗位图谱，并在候选人匹配部分明确标注“未提供候选人画像，本节仅给出通用建议。”

## 输出文件

默认输出到 `output/`：

- `raw_bytedance_ai_intern_roles_YYYY-MM-DD.csv`
- `raw_bytedance_ai_intern_roles_YYYY-MM-DD.json`
- `字节跳动AI实习岗位分类图谱_YYYY-MM-DD.md`
- 检索日志，记录来源、关键词、筛选项、页码、数量和异常情况
- 可选的 `candidate_profile_YYYY-MM-DD.json`，仅在用户明确要求保存结构化画像时生成

## 标准化脚本

`scripts/normalize_roles.py` 用于把已采集的岗位 CSV/JSON 标准化为统一字段，并生成报告草稿。

示例：

```bash
python3 scripts/normalize_roles.py raw_roles.json --output-dir output --date 2026-06-20
```

带候选人画像：

```bash
python3 scripts/normalize_roles.py raw_roles.json --candidate-profile candidate_profile.json --output-dir output --date 2026-06-20
```

只有在用户明确同意保存脱敏后的结构化画像时，才使用：

```bash
python3 scripts/normalize_roles.py raw_roles.json --candidate-profile candidate_profile.json --save-candidate-profile --output-dir output --date 2026-06-20
```

## 候选人画像

用户可以直接提供简历，也可以按 `templates/candidate_profile_template.json` 填写结构化画像。公共版本不包含任何默认候选人背景。

候选人画像用于评估：

- 领域匹配度
- 可迁移经验
- 技术准备度
- 产品/运营准备度
- 数据分析准备度
- 治理/合规意识
- 简历证据强度
- 面试风险

## 发布注意事项

发布公共版本时，只上传 `bytedance-ai-role-taxonomy/` 目录。不要把本地工作区里的旧 `output/`、`tmp_tools/`、个人简历、旧报告或临时文件一起发布。

如果目标平台严格要求 Skill 目录只包含执行所需文件，可以不打包本 README；`SKILL.md`、`references/`、`prompts/`、`templates/` 和 `scripts/` 才是执行所需内容。
