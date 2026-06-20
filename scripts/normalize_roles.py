#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Any


PUBLIC_FIELDS = [
    "role_id",
    "role_title",
    "source_url",
    "source_site",
    "city",
    "department",
    "role_type",
    "job_description",
    "requirements",
    "matched_keywords",
    "inferred_ai_category",
    "inferred_function",
    "seniority_or_target",
    "collected_at",
    "status_note",
    "duplicate_group",
    "notes",
]

AI_SIGNAL = re.compile(
    r"AI|人工智能|大模型|AIGC|生成式|LLM|RAG|Workflow|Bot|助手|智能体|Agent|多模态|机器学习|深度学习|算法|模型|推荐|搜索|豆包|Coze|Seed|火山引擎|剪映|CapCut|即梦|智能创作|智能客服|智能推荐|内容理解|广告算法|数据智能",
    re.I,
)

SENSITIVE_KEY = re.compile(r"phone|mobile|email|contact|wechat|weixin|address|id|身份证|电话|手机|邮箱|微信|地址|证件", re.I)
EMAIL_VALUE = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")
PHONE_VALUE = re.compile(r"(?<!\d)(?:\+?86[-\s]?)?1[3-9]\d{9}(?!\d)")

KEYWORDS = [
    "AI",
    "人工智能",
    "大模型",
    "AIGC",
    "生成式 AI",
    "LLM",
    "RAG",
    "Workflow",
    "Bot",
    "助手",
    "智能体",
    "Agent",
    "多模态",
    "机器学习",
    "深度学习",
    "算法",
    "模型",
    "推荐",
    "搜索",
    "豆包",
    "Coze",
    "Seed",
    "火山引擎",
    "剪映",
    "CapCut",
    "即梦",
    "智能创作",
    "智能客服",
    "智能推荐",
    "内容理解",
    "广告算法",
    "商业化",
    "云服务",
    "数据智能",
    "产品",
    "产品经理",
    "产品运营",
    "用户运营",
    "内容运营",
    "策略运营",
    "商业化运营",
    "增长",
    "数据产品",
    "数据分析",
    "平台治理",
    "内容安全",
    "风控",
    "合规",
    "解决方案",
    "客户成功",
    "行业研究",
]


def read_rows(path: Path) -> list[dict[str, Any]]:
    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in ("rows", "roles", "data"):
            if isinstance(data.get(key), list):
                return data[key]
    raise ValueError(f"Unsupported input shape: {path}")


def contains_any(text: str, patterns: list[str]) -> bool:
    return any(re.search(pattern, text, re.I) for pattern in patterns)


def infer_function(row: dict[str, Any]) -> str:
    primary = "\n".join(str(row.get(k, "")) for k in ("role_title", "department", "role_type"))
    function_patterns = [
        ("产品", [r"产品经理|产品|PM\b|Product"]),
        ("运营", [r"运营|Operations?"]),
        ("数据", [r"数据分析|数据产品|数据策略|模型评测|标注|质量|Data"]),
        ("治理", [r"合规|治理|内容安全|风控|隐私|Trust|Safety|GRC"]),
        ("商业化", [r"商业化|解决方案|客户成功|销售|FDE|ToB|SaaS|Solution|Sales"]),
        ("研究", [r"行业研究|战略|政策|趋势|竞品|Research|Strategy"]),
        ("设计", [r"设计|Design"]),
        ("研发", [r"算法|研发|工程|开发|后端|前端|客户端|测试|NLP|CV|机器学习|深度学习|Engineer"]),
    ]
    for fn, patterns in function_patterns:
        if contains_any(primary, patterns):
            return fn
    body = "\n".join(str(row.get(k, "")) for k in ("job_description", "requirements"))
    for fn, patterns in function_patterns[:-1]:
        if contains_any(body, patterns):
            return fn
    return str(row.get("inferred_function", "") or "")


def classify(row: dict[str, Any]) -> str:
    title_dept = "\n".join(str(row.get(k, "")) for k in ("role_title", "department", "inferred_function"))
    body = "\n".join(str(row.get(k, "")) for k in ("job_description", "requirements", "matched_keywords"))
    fn = row.get("inferred_function", "")
    if fn == "研发":
        if re.search(r"合规|治理|风控|隐私|审核|Trust|Safety|内容安全|GRC", title_dept):
            return "AI 安全、治理与合规类"
        if re.search(r"数据|评测|标注|质量|Benchmark|模型效果", title_dept):
            return "AI 数据与策略类"
        return "AI 技术研发类"
    if re.search(r"合规|治理|安全|风控|隐私|审核|Trust|Safety|风险|内容安全|GRC", title_dept):
        return "AI 安全、治理与合规类"
    if re.search(r"商业化|销售|客户|解决方案|交付|FDE|ToB|SaaS|渠道|行业|战略", title_dept) or fn in {"销售", "市场"}:
        return "AI 商业化与 ToB 类"
    if re.search(r"数据|评测|标注|质量|策略|Benchmark|指标|分析|模型效果|生产链路|数据飞轮", title_dept):
        return "AI 数据与策略类"
    if re.search(r"运营|增长|生态|社区|创作者|模板|插件|活动|用户", title_dept) or fn == "运营":
        return "AI 产品运营类"
    if re.search(r"内容|AIGC|创作|剪映|CapCut|即梦|视频|图像|多模态|素材|生成", title_dept):
        return "AI 内容生态类"
    if re.search(r"产品|Agent|智能体|Workflow|工作流|平台|豆包|Coze|Bot|助手|AI Native", title_dept) or fn in {"产品", "设计"}:
        return "AI 原生产品类"
    if re.search(r"研究|政策|趋势|竞品|产业", title_dept):
        return "AI 研究与行业分析类"
    if re.search(r"算法|研发|后端|前端|工程|架构|训练|推理|NLP|CV|机器学习|深度学习|芯片", title_dept + "\n" + body):
        return "AI 技术研发类"
    return "其他/交叉类"


def normalize_row(row: dict[str, Any]) -> dict[str, str]:
    normalized = {field: str(row.get(field, "") or "").strip() for field in PUBLIC_FIELDS}
    if not normalized["source_url"]:
        normalized["source_url"] = str(row.get("url", "") or row.get("href", "") or "").strip()
    if not normalized["role_title"]:
        normalized["role_title"] = str(row.get("title", "") or row.get("job_title", "") or "").strip()
    if not normalized["source_site"] and normalized["source_url"]:
        normalized["source_site"] = re.sub(r"^https?://", "", normalized["source_url"]).split("/")[0]
    if not normalized["inferred_function"]:
        normalized["inferred_function"] = infer_function(normalized)
    haystack = "\n".join([normalized["role_title"], normalized["department"], normalized["job_description"], normalized["requirements"]])
    matched = [kw for kw in KEYWORDS if kw.lower() in haystack.lower()]
    existing = [x.strip() for x in normalized["matched_keywords"].split(";") if x.strip()]
    normalized["matched_keywords"] = "; ".join(dict.fromkeys(existing + matched))
    if not normalized["inferred_ai_category"]:
        normalized["inferred_ai_category"] = classify(normalized)
    if not normalized["requirements"]:
        normalized["requirements"] = "未采集到职位要求；请在报告中标注数据限制。"
    if not normalized["status_note"]:
        normalized["status_note"] = "正常"
    return normalized


def duplicate_key(row: dict[str, str]) -> str:
    title = re.sub(r"（.*?）|\(.*?\)|【.*?】", "", row["role_title"]).strip()
    return "|".join([title, row["department"], row["inferred_function"]])


def merge_rows(raw_rows: list[dict[str, Any]], keep_non_ai: bool) -> list[dict[str, str]]:
    merged: dict[str, dict[str, str]] = {}
    for raw in raw_rows:
        row = normalize_row(raw)
        ai_text = "\n".join([row["role_title"], row["department"], row["job_description"], row["requirements"], row["matched_keywords"]])
        if not keep_non_ai and not AI_SIGNAL.search(ai_text):
            continue
        key = row["role_id"] or row["source_url"] or duplicate_key(row)
        if key not in merged:
            merged[key] = row
        else:
            existing = merged[key]
            keywords = [x.strip() for x in (existing["matched_keywords"] + "; " + row["matched_keywords"]).split(";") if x.strip()]
            existing["matched_keywords"] = "; ".join(dict.fromkeys(keywords))
            if len(row["job_description"]) > len(existing["job_description"]):
                existing["job_description"] = row["job_description"]
            if "未采集到" in existing["requirements"] and "未采集到" not in row["requirements"]:
                existing["requirements"] = row["requirements"]
            existing["notes"] = " | ".join(x for x in [existing["notes"], row["notes"]] if x)
    group_ids: dict[str, str] = {}
    rows = list(merged.values())
    for row in rows:
        dkey = duplicate_key(row)
        if dkey not in group_ids:
            group_ids[dkey] = f"D{len(group_ids) + 1:04d}"
        row["duplicate_group"] = group_ids[dkey]
    rows.sort(key=lambda r: (r["inferred_ai_category"], r["inferred_function"], r["role_title"], r["city"]))
    return rows


def markdown_table(rows: list[list[str]]) -> str:
    if not rows:
        return ""
    header = rows[0]
    return "\n".join(
        ["| " + " | ".join(header) + " |", "| " + " | ".join(["---"] * len(header)) + " |"]
        + ["| " + " | ".join(str(cell).replace("\n", " ") for cell in row) + " |" for row in rows[1:]]
    )


def load_candidate(path: Path | None) -> dict[str, Any] | None:
    if not path:
        return None
    return sanitize_candidate(json.loads(path.read_text(encoding="utf-8")))


def sanitize_candidate(value: Any) -> Any:
    if isinstance(value, dict):
        clean: dict[str, Any] = {}
        for key, item in value.items():
            if SENSITIVE_KEY.search(str(key)):
                continue
            clean[key] = sanitize_candidate(item)
        return clean
    if isinstance(value, list):
        return [sanitize_candidate(item) for item in value]
    if isinstance(value, str):
        value = EMAIL_VALUE.sub("[redacted-email]", value)
        value = PHONE_VALUE.sub("[redacted-phone]", value)
    return value


def candidate_section(candidate: dict[str, Any] | None) -> str:
    if not candidate:
        return "未提供候选人画像，本节仅给出通用建议。建议补充简历后，再输出最优先方向、可以尝试方向和暂不优先方向。"
    lenses = ", ".join(str(x) for x in candidate.get("role_matching_lenses", []) if x)
    summary = candidate.get("positioning_summary", "")
    gaps = "; ".join(str(x) for x in candidate.get("evidence_gaps", []) if x)
    return "\n".join(
        [
            f"候选人定位摘要：{summary or '未提供'}",
            f"匹配评估视角：{lenses or '未提供'}",
            f"证据缺口：{gaps or '未提供'}",
            "请基于上述画像，把岗位分类分为最优先、可以尝试、暂不优先，并逐项说明简历包装、面试问题和补强项目。",
        ]
    )


def write_outputs(rows: list[dict[str, str]], output_dir: Path, run_date: str, candidate: dict[str, Any] | None) -> dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / f"raw_bytedance_ai_intern_roles_{run_date}.csv"
    json_path = output_dir / f"raw_bytedance_ai_intern_roles_{run_date}.json"
    report_path = output_dir / f"字节跳动AI实习岗位分类图谱_{run_date}.md"
    summary_path = output_dir / f"taxonomy_summary_{run_date}.json"

    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=PUBLIC_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    json_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

    by_category = Counter(row["inferred_ai_category"] for row in rows)
    by_function = Counter(row["inferred_function"] or "未识别" for row in rows)
    representatives = []
    seen_categories: set[str] = set()
    for row in rows:
        category = row["inferred_ai_category"]
        if category in seen_categories:
            continue
        seen_categories.add(category)
        representatives.append([row["role_title"], category, row["department"], row["source_url"]])
    summary = {
        "row_count": len(rows),
        "duplicate_group_count": len({row["duplicate_group"] for row in rows}),
        "by_category": dict(by_category),
        "by_function": dict(by_function),
    }
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    report = f"""# 字节跳动 AI 实习岗位分类图谱

## 1. 检索说明

- 检索日期：{run_date}
- 原始岗位数量：{len(rows)}
- 去重后岗位组数量：{summary["duplicate_group_count"]}
- 数据限制：本报告由标准化脚本生成草稿；采集方法、关键词覆盖和详情页完整度需要在人工/agent复核后补充。

## 2. 总体观察

岗位分类分布：{dict(by_category)}

岗位函数分布：{dict(by_function)}

## 3. AI 实习岗位分类总览

请结合 `references/taxonomy.md` 将下列分布扩展为分类总览表。

## 4. 各分类详细分析

按定义、常见业务线、标题关键词、核心职责、技能要求、隐含能力、技术门槛、候选人匹配度和准备方式展开。

## 5. 技能栈地图

请按通用基础、AI 产品、AI 运营、AI 商业化、AI 治理与合规、技术加分项输出。

## 6. 候选人画像与投递建议

{candidate_section(candidate)}

## 7. 岗位分类与技能栈矩阵

请输出岗位分类和业务理解、数据分析、AI 产品理解、技术要求、运营能力、合规/治理意识、候选人适配度矩阵。

## 8. 代表性岗位样本

{markdown_table([["岗位标题", "所属分类", "业务线", "链接"]] + representatives)}

## 9. 后续行动计划

按 2 周、1 个月、3 个月列出学习、项目、简历、面试和复跑更新计划。

## 10. 附录说明

- `{csv_path.name}`
- `{json_path.name}`
- `{summary_path.name}`
"""
    report_path.write_text(report, encoding="utf-8")
    return {"csv": csv_path, "json": json_path, "report": report_path, "summary": summary_path}


def main() -> None:
    parser = argparse.ArgumentParser(description="Normalize AI internship role rows and generate taxonomy-ready outputs.")
    parser.add_argument("inputs", nargs="+", type=Path, help="Input CSV/JSON files containing raw role rows.")
    parser.add_argument("--output-dir", type=Path, default=Path("output"), help="Directory for normalized outputs.")
    parser.add_argument("--date", default=date.today().isoformat(), help="Date suffix for output filenames.")
    parser.add_argument("--candidate-profile", type=Path, help="Optional structured candidate profile JSON.")
    parser.add_argument("--save-candidate-profile", action="store_true", help="Copy a redacted candidate profile into output-dir. Use only with user consent.")
    parser.add_argument("--keep-non-ai", action="store_true", help="Keep rows without visible AI-family signals.")
    args = parser.parse_args()

    raw_rows: list[dict[str, Any]] = []
    for input_path in args.inputs:
        raw_rows.extend(read_rows(input_path))
    rows = merge_rows(raw_rows, keep_non_ai=args.keep_non_ai)
    candidate = load_candidate(args.candidate_profile)
    outputs = write_outputs(rows, args.output_dir, args.date, candidate)
    if args.candidate_profile and args.save_candidate_profile:
        target = args.output_dir / f"candidate_profile_{args.date}.json"
        target.write_text(json.dumps(candidate, ensure_ascii=False, indent=2), encoding="utf-8")
        outputs["candidate_profile"] = target
    print(json.dumps({key: str(value) for key, value in outputs.items()} | {"rows": str(len(rows))}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
