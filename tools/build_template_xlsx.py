# -*- coding: utf-8 -*-
"""Generate docs/10_template.xlsx for the facilitation kit.

Single sheet "fields" with columns: section_id | field_name | filled_example.
Covers every section of the kit (agenda, task sheets, script, exception cards,
A0 canvas, whiteboard guide, SOP card, materials). All examples are fictional.
Run:  python tools/build_template_xlsx.py
"""
import os
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "10_template.xlsx")

ROWS = [
    # (section_id, field_name, filled_example)  -- all fictional
    ("agenda", "segment", "开场与规则（虚构示例段名）"),
    ("agenda", "start_min", "0"),
    ("agenda", "duration_min", "15"),
    ("agenda", "output", "工作坊规则、3 组分工与计时约定确认"),
    ("agenda", "owner", "引导师"),
    ("task_sheet", "sop_code", "SOP-MS-001"),
    ("task_sheet", "start_state", "企业已完成签约付费（虚构示例状态）"),
    ("task_sheet", "end_state", "企业员工实际开始使用场地与会员权益（虚构示例状态）"),
    ("task_sheet", "required_questions", "签约到账后，由谁在多长时间内发起开通流程？（岗位 + 时限）"),
    ("task_sheet", "role_mix", "会员经理 1–2 人 + 前台 1 人 + 运营 1 人（招商代表参与交接）"),
    ("task_sheet", "timebox_min", "45"),
    ("script", "section_id", "第 3 段｜分组萃取 3 个 SOP"),
    ("script", "script_text", "每组领一份分组任务单，45 分钟内完成目标 SOP 的步骤草稿。（话术示例）"),
    ("script", "questions", "这个 SOP 的起点状态和终点状态，和任务单写的一致吗？"),
    ("exception_card", "card_id", "EC-001"),
    ("exception_card", "scenario", "企业更名：虚构示例「A 企业」完成工商更名（场景示例）"),
    ("exception_card", "trigger", "会员经理在定期档案核对中发现营业执照与合同主体名称不一致"),
    ("exception_card", "branch", "①提交证明 → ②发起变更 → ③同步更新 → ④验收归档（分支示例）"),
    ("exception_card", "owner_role", "会员经理（A/R）；运营（R）；招商代表（C）"),
    ("exception_card", "fictional", "true"),
    ("canvas", "stage", "门禁权限开通（虚构示例阶段）"),
    ("canvas", "actor", "运营（虚构示例岗位）"),
    ("canvas", "touchpoint", "门禁后台与账号管理后台（虚构示例触点）"),
    ("canvas", "timebox", "1 个工作日（虚构示例时限）"),
    ("whiteboard", "step_no", "1"),
    ("whiteboard", "action", "create_board：创建白板并设置 3 组框架（示例动作）"),
    ("whiteboard", "tool", "在线白板（示例工具）"),
    ("whiteboard", "output", "白板链接已发至会议聊天区（示例产出）"),
    ("whiteboard", "fallback", "用文档表格代替白板，每组 1 页（示例兜底）"),
    ("sop_card", "sop_code", "SOP-MS-001"),
    ("sop_card", "step_no", "1"),
    ("sop_card", "action", "确认签约付费到账并核对合同主体（虚构示例步骤）"),
    ("sop_card", "role", "R:会员经理；A:会员经理（R/A/C/I 标注示例）"),
    ("sop_card", "tool", "合同台账（虚构示例工具）"),
    ("sop_card", "output", "开通发起单（虚构示例产出）"),
    ("sop_card", "time_limit", "1 个工作日（虚构示例时限）"),
    ("sop_card", "exception", "EC-001 企业更名走主体变更分支（示例引用）"),
    ("materials", "item", "点贴（圆点不干胶，红/蓝/绿各 30 枚）"),
    ("materials", "quantity", "90 枚（按 10 人 × 3 票配置，虚构示例数量）"),
    ("materials", "check_point", "按人发放，每人 3 枚（示例检查点）"),
    ("pain_vote", "pain_code", "P1（痛点类别编码，见 09_codebook.csv）"),
    ("pain_vote", "votes_per_person", "3（每人 3 票）"),
]

HEADER_FILL = PatternFill("solid", fgColor="DDE6F5")
HEADER_FONT = Font(bold=True)


def main():
    wb = Workbook()
    ws = wb.active
    ws.title = "fields"
    ws.append(["section_id", "field_name", "filled_example"])
    for cell in ws[1]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center")
    for row in ROWS:
        ws.append(list(row))
    widths = (16, 24, 78)
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[ws.cell(row=1, column=i).column_letter].width = w
    for row in ws.iter_rows(min_row=2):
        row[2].alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    wb.save(OUT)
    print("written:", OUT, "rows:", len(ROWS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
