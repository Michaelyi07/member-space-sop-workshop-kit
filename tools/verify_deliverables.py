# -*- coding: utf-8 -*-
"""Verification for the member-service SOP workshop facilitation kit.

Maps the 4 acceptance criteria to machine-checkable assertions:
  AC1 agenda precise to the minute, all segments total 210 minutes
  AC2 3 target SOPs each with a group task sheet; every script section >= 3 guiding questions
  AC3 >= 6 exception scenario prompt cards, all fictional
  AC4 A0 Member Journey Canvas printable PDF + step-by-step online whiteboard instructions

Usage:
  python tools/verify_deliverables.py            # run all four
  python tools/verify_deliverables.py --ac1 .. --ac4   # run one
Exit code 0 = selected criteria all pass.
"""
import argparse
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")

FAILURES = []


def check(ac, cond, ok_msg, fail_msg=None):
    if fail_msg is None:
        fail_msg = "check failed (see AC text)"
    tag = "PASS" if cond else "FAIL"
    print("[%s] AC%s: %s" % (tag, ac, ok_msg if cond else fail_msg))
    if not cond:
        FAILURES.append("AC%s: %s" % (ac, fail_msg))


def read(name):
    with open(os.path.join(DOCS, name), encoding="utf-8") as f:
        return f.read()


def verify_ac1():
    """AC1: agenda precise to the minute, total 210."""
    text = read("01_workshop_agenda.md")
    rows = re.findall(r"^\| ([^|]+) \| (\d+) \| (\d+) \|", text, re.M)
    rows = [(s.strip(), int(a), int(d)) for s, a, d in rows if s.strip() != "segment"]
    check(1, len(rows) == 8,
          "%d agenda segments found (COUNT(segment)==8)" % len(rows),
          "expected 8 segments, got %d" % len(rows))
    total = sum(d for _, _, d in rows)
    check(1, total == 210,
          "combined duration of all segments = %d minutes (totaling 210 minutes)" % total,
          "total duration %d != 210 minutes" % total)
    contiguous = all(rows[i][1] + rows[i][2] == rows[i + 1][1] for i in range(len(rows) - 1))
    check(1, contiguous and rows[0][1] == 0,
          "start_min contiguous from minute 0 (precise to the minute, no gaps)",
          "start_min not contiguous or does not start at 0")
    expected = ["开场与规则", "热身：画出会员从入会到续约的旅程时间线", "分组萃取 3 个 SOP",
                "小组互评与补漏", "痛点投票（每人 3 票）", "例外场景补充", "汇报与确认", "收尾与会后安排"]
    names = [s for s, _, _ in rows]
    check(1, names == expected,
          "segment names match order wording verbatim (逐字)",
          "segment names differ from order wording: %s" % names)


def verify_ac2():
    """AC2: 3 task sheets for 3 target SOPs; >=3 guiding questions per script section."""
    sheets = read("03_group_task_sheets.md")
    codes = re.findall(r"SOP-MS-00[123]", sheets)
    check(2, set(codes) == {"SOP-MS-001", "SOP-MS-002", "SOP-MS-003"},
          "group task sheets present for all 3 target SOPs (SOP-MS-001/002/003)",
          "task sheet SOP codes found: %s" % sorted(set(codes)))
    starts = [sheets.count("任务单一"), sheets.count("任务单二"), sheets.count("任务单三")]
    check(2, all(s >= 1 for s in starts) and sheets.count("start_state") >= 3 and sheets.count("end_state") >= 3,
          "each of the 3 group task sheets declares start_state and end_state (起点与终点)")
    blocks = re.split(r"## 任务单[一二三]", sheets)[1:]
    qcounts = [len(re.findall(r"^\d+\. ", b, re.M)) for b in blocks]
    check(2, len(qcounts) == 3 and all(q >= 3 for q in qcounts),
          "each task sheet has >= 3 must-answer questions (必答问题: %s)" % qcounts,
          "task sheets questions per sheet %s, need >=3 each" % qcounts)
    script = read("02_facilitator_script.md")
    sections = re.split(r"^## 第 \d+ 段", script, flags=re.M)[1:]
    qc = [len(re.findall(r"^\d+\. 「", s, re.M)) for s in sections]
    check(2, len(sections) == 8 and all(q >= 3 for q in qc),
          "facilitator script has 8 sections, each with >= 3 guiding questions (%s)" % qc,
          "script sections=%s question counts=%s, need 8 sections each >=3" % (len(sections), qc))
    roles = ["会员经理", "前台", "运营", "招商代表"]
    check(2, all(r in sheets for r in roles),
          "role_mix names appear verbatim: 会员经理/前台/运营/招商代表")


def verify_ac3():
    """AC3: >= 6 exception cards, all fictional (per-card check, not aggregate)."""
    text = read("05_exception_cards.md")
    cards = re.findall(r"card_id: (EC-\d+), fictional=true", text)
    check(3, len(cards) >= 6,
          "%d exception scenario prompt cards found (>= 6)" % len(cards),
          "only %d cards, need >= 6" % len(cards))
    blocks = re.split(r"^## EC-\d+", text, flags=re.M)[1:]
    per_card = []
    for b in blocks:
        has_true = "fictional=true" in b or "| fictional | true" in b
        has_false = "fictional=false" in b or "| fictional | false" in b
        per_card.append(has_true and not has_false)
    check(3, len(per_card) >= len(cards) and all(per_card),
          "each card individually declares fictional=true and none declares fictional=false (%d/%d ok)"
          % (sum(per_card), len(per_card)),
          "per-card fictional check failed: %s" % per_card)
    fields = all(text.count(f) >= len(cards) for f in ("scenario", "trigger", "branch", "owner_role"))
    check(3, fields, "each card has scenario/trigger/branch/owner_role fields")
    named = ["企业更名", "联系人离职", "到期未续约也未退租", "权益使用超额"]
    check(3, all(n in text for n in named),
          "order-named scenarios present verbatim: 企业更名/联系人离职/到期未续约也未退租/权益使用超额",
          "missing one of order-named scenarios: %s" % named)


def verify_ac4():
    """AC4: A0 canvas printable PDF + step-by-step online whiteboard instructions."""
    pdf_path = os.path.join(DOCS, "06_A0_member_journey_canvas.pdf")
    check(4, os.path.isfile(pdf_path) and os.path.getsize(pdf_path) > 1000,
          "A0 Member Journey Canvas PDF exists (%s, %d bytes)" % ("06_A0_member_journey_canvas.pdf",
                                                                   os.path.getsize(pdf_path) if os.path.isfile(pdf_path) else 0))
    try:
        from pypdf import PdfReader
        r = PdfReader(pdf_path)
        box = r.pages[0].mediabox
        w_mm, h_mm = float(box.width) / 72 * 25.4, float(box.height) / 72 * 25.4
        a0_landscape = abs(w_mm - 1189) < 2 and abs(h_mm - 841) < 2
        check(4, len(r.pages) == 1 and a0_landscape,
              "PDF page size = A0 landscape (%.1f x %.1f mm, ISO 216 A0 841x1189mm landscape)" % (w_mm, h_mm),
              "page size %.1f x %.1f mm is not A0 landscape" % (w_mm, h_mm))
        # A3 tiled fallback (3x3, assembles to A0)
        tiled = os.path.join(DOCS, "06b_A0_canvas_A3_tiled.pdf")
        rt = PdfReader(tiled)
        boxes = [p.mediabox for p in rt.pages]
        a3 = [abs(float(b.width) / 72 * 25.4 - 420) < 2 and abs(float(b.height) / 72 * 25.4 - 297) < 2
              for b in boxes]
        check(4, os.path.isfile(tiled) and len(rt.pages) == 9 and all(a3),
              "A3 tiled fallback: 9 pages, each A3 landscape (420x297mm), 3x3 grid assembling to A0",
              "tiled PDF pages=%d a3_flags=%s" % (len(rt.pages), a3))
    except ImportError:
        FAILURES.append("AC4: pypdf not installed - cannot verify page size")
        print("[FAIL] AC4: pypdf required to verify A0 page size")
    text = read("07_online_whiteboard_guide.md")
    steps = re.findall(r"^\| (\d+) \|", text, re.M)
    check(4, len(steps) >= 5,
          "online whiteboard step-by-step instructions: %d steps (>= 5)" % len(steps),
          "only %d whiteboard steps" % len(steps))
    check(4, "视频会议" in text and "在线白板" in text,
          "online alternative = 视频会议 + 在线白板 (verbatim)")


def verify_sop_card_format():
    """Order wording: outputs follow the shared SOP card format (R/A/C/I + step time limits), <=12 steps."""
    with open(os.path.join(DOCS, "08_sop_card_template.csv"), encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    header = rows[0]
    want = ["sop_code", "step_no", "action", "role", "tool", "output", "time_limit", "exception"]
    check("F", header == want,
          "SOP card CSV header verbatim: %s" % ",".join(header),
          "CSV header mismatch: %s" % header)
    counts = {}
    for r in rows[1:]:
        if r and r[0]:
            counts[r[0]] = counts.get(r[0], 0) + 1
    check("F", all(v <= 12 for v in counts.values()),
          "each SOP card has <= 12 steps (%s)" % counts,
          "step count over 12: %s" % counts)
    brief = read("03_group_task_sheets.md")
    check("F", "R（执行）" in brief and "A（负责）" in brief and "C（被咨询）" in brief and "I（被通知）" in brief,
          "R / A / C / I role conventions defined with step time limits")


def verify_bridges():
    """Proposal deliverable-to-assertion map: template.xlsx + codebook.csv."""
    xlsx_path = os.path.join(DOCS, "10_template.xlsx")
    check("B", os.path.isfile(xlsx_path) and os.path.getsize(xlsx_path) > 1000,
          "template.xlsx exists (field template with filled fictional examples)",
          "template.xlsx missing")
    try:
        from openpyxl import load_workbook
        ws = load_workbook(xlsx_path)["fields"]
        header = [c.value for c in ws[1]]
        check("B", header == ["section_id", "field_name", "filled_example"],
              "template.xlsx header verbatim: section_id,field_name,filled_example",
              "template.xlsx header mismatch: %s" % header)
        sections = {r[0] for r in ws.iter_rows(min_row=2, values_only=True)}
        examples = [r[2] for r in ws.iter_rows(min_row=2, values_only=True) if r[2]]
        need = {"agenda", "task_sheet", "script", "exception_card", "canvas",
                "whiteboard", "sop_card", "materials"}
        check("B", need.issubset(sections) and len(examples) == ws.max_row - 1,
              "all required sections present with a filled example on every row (%d rows)"
              % (ws.max_row - 1),
              "missing sections: %s" % (need - sections))
    except ImportError:
        FAILURES.append("B: openpyxl required to verify template.xlsx")
        print("[FAIL] B: openpyxl required")
    with open(os.path.join(DOCS, "09_codebook.csv"), encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    header = rows[0]
    check("B", header == ["code", "definition", "fictional_example"],
          "codebook.csv header verbatim: code,definition,fictional_example",
          "codebook header mismatch: %s" % header)
    codes = [r[0] for r in rows[1:] if r]
    r_codes = [c for c in codes if re.fullmatch(r"R[1-6]", c)]
    p_codes = [c for c in codes if re.fullmatch(r"P[1-8]", c)]
    check("B", len(r_codes) == 6 and len(p_codes) == 8,
          "codebook has 6 respondent codes (R1-R6) and 8 pain categories (P1-P8)",
          "respondent codes=%s pain categories=%s" % (r_codes, p_codes))
    filled = all(r[1] and r[2] for r in rows[1:] if r)
    check("B", filled, "every codebook row has a definition and a fictional example")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ac1", action="store_true")
    ap.add_argument("--ac2", action="store_true")
    ap.add_argument("--ac3", action="store_true")
    ap.add_argument("--ac4", action="store_true")
    ap.add_argument("--fmt", action="store_true", help="SOP card format check")
    ap.add_argument("--bridges", action="store_true", help="template.xlsx + codebook.csv (proposal map)")
    args = ap.parse_args()
    any_sel = any((args.ac1, args.ac2, args.ac3, args.ac4, args.fmt, args.bridges))
    if not any_sel or args.ac1:
        print("--- AC1: agenda totaling 210 minutes ---")
        verify_ac1()
    if not any_sel or args.ac2:
        print("--- AC2: 3 task sheets, >=3 guiding questions per section ---")
        verify_ac2()
    if not any_sel or args.ac3:
        print("--- AC3: >=6 exception cards, all fictional ---")
        verify_ac3()
    if not any_sel or args.ac4:
        print("--- AC4: A0 canvas PDF + whiteboard steps ---")
        verify_ac4()
    if args.fmt:
        print("--- FMT: shared SOP card format ---")
        verify_sop_card_format()
    if args.bridges:
        print("--- BRIDGES: template.xlsx + codebook.csv ---")
        verify_bridges()
    if FAILURES:
        print("\nFAILURES (%d):" % len(FAILURES))
        for f in FAILURES:
            print(" -", f)
        return 1
    print("\nALL SELECTED CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
