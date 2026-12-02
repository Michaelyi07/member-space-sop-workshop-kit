# -*- coding: utf-8 -*-
"""Generate the A0 (landscape) Member Journey Blank Canvas PDF for order #3062.

Page size: A0 landscape = 1189mm x 841mm (ISO 216 A0).
Content: blank canvas with 3 lanes (入会阶段/使用阶段/续约阶段), per-node field
prompts (stage|actor|touchpoint|timebox), legend matching the materials list
color semantics, group header and fictional-data footer.

Run:  python tools/build_canvas_pdf.py
Out:  docs/06_A0_member_journey_canvas.pdf
"""
import os
import sys

from reportlab.lib.pagesizes import mm
from reportlab.lib.units import mm as MM
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "06_A0_member_journey_canvas.pdf")

PAGE_W, PAGE_H = 1189 * MM, 841 * MM  # A0 landscape

pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))

LANES = [
    ("入会阶段（开通与入驻引导）", "对应 SOP-MS-001：从签约付费到员工实际使用场地与权益"),
    ("使用阶段（日常需求受理与回访）", "对应 SOP-MS-002：从需求提出到答复与回访闭环"),
    ("续约阶段（到期续约跟进）", "对应 SOP-MS-003：从到期前跟进窗口到续约或退场"),
]

NODE_COLS = 6  # blank node slots per lane


def draw_header(c):
    c.setFont("STSong-Light", 42)
    c.drawString(30 * MM, PAGE_H - 35 * MM, "会员旅程空白画布（A0 可打印）")
    c.setFont("STSong-Light", 16)
    c.drawString(
        30 * MM, PAGE_H - 44 * MM,
        "第一场 SOP 萃取工作坊（主题：会员服务）· 热身段用：画出会员从入会到续约的旅程时间线",
    )
    # group box (top right)
    c.setFont("STSong-Light", 18)
    c.rect(PAGE_W - 120 * MM, PAGE_H - 52 * MM, 90 * MM, 22 * MM)
    c.drawString(PAGE_W - 116 * MM, PAGE_H - 46 * MM, "组号：______  记录人：______")
    c.setFont("STSong-Light", 14)
    c.drawString(
        30 * MM, PAGE_H - 54 * MM,
        "填写约定：每个节点一张黄色便利贴，写【stage 阶段｜actor 岗位｜touchpoint 触点｜timebox 时限】四项。",
    )


def draw_legend(c):
    x, y = 30 * MM, PAGE_H - 64 * MM
    items = [
        ("黄色便利贴 = SOP 步骤/旅程节点", (1, 0.85, 0.1)),
        ("粉色便利贴 = 痛点", (1, 0.55, 0.6)),
        ("蓝色便利贴 = 例外分支", (0.25, 0.55, 1)),
        ("绿色便利贴 = 补充修正", (0.3, 0.8, 0.4)),
    ]
    c.setFont("STSong-Light", 14)
    for label, col in items:
        c.setFillColorRGB(*col)
        c.rect(x, y - 3 * MM, 10 * MM, 10 * MM, fill=1, stroke=1)
        c.setFillColorRGB(0, 0, 0)
        c.drawString(x + 13 * MM, y, label)
        x += 95 * MM


def draw_lanes(c):
    top = PAGE_H - 80 * MM
    bottom = 40 * MM
    lane_h = (top - bottom) / 3.0
    for i, (title, sub) in enumerate(LANES):
        y1 = top - i * lane_h
        y0 = y1 - lane_h
        # lane background + border
        c.setStrokeColorRGB(0.2, 0.2, 0.2)
        c.setLineWidth(2)
        c.rect(20 * MM, y0, PAGE_W - 40 * MM, lane_h, fill=0, stroke=1)
        # lane title block (left column)
        c.setFillColorRGB(0.93, 0.95, 1.0)
        c.rect(20 * MM, y0, 190 * MM, lane_h, fill=1, stroke=1)
        c.setFillColorRGB(0, 0, 0)
        c.setFont("STSong-Light", 24)
        c.drawString(28 * MM, y1 - 20 * MM, title)
        c.setFont("STSong-Light", 13)
        c.drawString(28 * MM, y1 - 30 * MM, sub)
        c.setFont("STSong-Light", 11)
        c.drawString(
            28 * MM, y1 - 42 * MM,
            "节点字段：stage｜actor｜touchpoint｜timebox",
        )
        c.drawString(28 * MM, y0 + 8 * MM, "本泳道步骤时限合计：______")
        # blank node slots
        slot_x0 = 215 * MM
        slot_w = (PAGE_W - 20 * MM - slot_x0 - 8 * MM) / NODE_COLS
        for k in range(NODE_COLS):
            x0 = slot_x0 + k * (slot_w + 2 * MM)
            c.setStrokeColorRGB(0.55, 0.55, 0.55)
            c.setLineWidth(1)
            c.setDash(4, 4)
            c.roundRect(x0, y0 + 12 * MM, slot_w, lane_h - 40 * MM, 6 * MM, fill=0, stroke=1)
            c.setDash()
            c.setFont("STSong-Light", 11)
            c.setFillColorRGB(0.4, 0.4, 0.4)
            c.drawString(x0 + 4 * MM, y0 + lane_h - 34 * MM, "节点 %d" % (k + 1))
            c.drawString(x0 + 4 * MM, y0 + lane_h - 46 * MM, "stage：")
            c.drawString(x0 + 4 * MM, y0 + lane_h - 58 * MM, "actor：")
            c.drawString(x0 + 4 * MM, y0 + lane_h - 70 * MM, "touchpoint：")
            c.drawString(x0 + 4 * MM, y0 + lane_h - 82 * MM, "timebox：")


def draw_footer(c):
    c.setFont("STSong-Light", 12)
    c.setFillColorRGB(0.35, 0.35, 0.35)
    c.drawString(
        30 * MM, 18 * MM,
        "打印说明：A0（841×1189mm）横向整幅打印；无 A0 打印条件时按 7×5 网格切分至 A3 拼接（拼接顺序标记见四角编号）。",
    )
    c.drawString(
        30 * MM, 10 * MM,
        "本画布为工作坊空白模板；所有场景与示例均为虚构，不含任何真实个人信息或企业信息，交付物中不出现客户名称。",
    )
    # corner tiling marks
    c.setFont("STSong-Light", 10)
    for label, (x, y) in {
        "①": (8 * MM, PAGE_H - 10 * MM),
        "②": (PAGE_W - 14 * MM, PAGE_H - 10 * MM),
        "③": (8 * MM, 12 * MM),
        "④": (PAGE_W - 14 * MM, 12 * MM),
    }.items():
        c.drawString(x, y, label)


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    c = canvas.Canvas(OUT, pagesize=(PAGE_W, PAGE_H))
    c.setTitle("Member Journey Blank Canvas A0")
    draw_header(c)
    draw_legend(c)
    draw_lanes(c)
    draw_footer(c)
    c.showPage()
    c.save()
    print("written:", OUT)


if __name__ == "__main__":
    sys.exit(main())
