# -*- coding: utf-8 -*-
"""Generate the A0 (landscape) Member Journey Blank Canvas PDFs.

Outputs (docs/):
  06_A0_member_journey_canvas.pdf      single A0 landscape page (1189x841mm)
  06b_A0_canvas_A3_tiled.pdf           the same canvas tiled onto 9 A3 landscape
                                       pages (3 rows x 3 cols, R1C1..R3C3), each
                                       420x297mm with trim margins and a row/col
                                       label; assembles back to the full A0.

Content: blank canvas with 3 lanes (入会阶段/使用阶段/续约阶段), per-node field
prompts (stage|actor|touchpoint|timebox), legend matching the materials list
color semantics, group header and fictional-data footer.

Run:  python tools/build_canvas_pdf.py
"""
import os
import sys

from reportlab.lib.units import mm as MM
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_A0 = os.path.join(ROOT, "docs", "06_A0_member_journey_canvas.pdf")
OUT_A3 = os.path.join(ROOT, "docs", "06b_A0_canvas_A3_tiled.pdf")

A0_W, A0_H = 1189 * MM, 841 * MM          # A0 landscape (ISO 216)
A3_W, A3_H = 420 * MM, 297 * MM           # A3 landscape
COLS = ROWS = 3
TILE_W = A0_W / COLS                      # 396.33mm
TILE_H = A0_H / ROWS                      # 280.33mm

pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))

LANES = [
    ("入会阶段（开通与入驻引导）", "对应 SOP-MS-001：从签约付费到员工实际使用场地与权益"),
    ("使用阶段（日常需求受理与回访）", "对应 SOP-MS-002：从需求提出到答复与回访闭环"),
    ("续约阶段（到期续约跟进）", "对应 SOP-MS-003：从到期前跟进窗口到续约或退场"),
]

NODE_COLS = 6  # blank node slots per lane


def draw_all(c):
    draw_header(c)
    draw_legend(c)
    draw_lanes(c)


def draw_header(c):
    c.setFont("STSong-Light", 42)
    c.drawString(30 * MM, A0_H - 35 * MM, "会员旅程空白画布（A0 可打印）")
    c.setFont("STSong-Light", 16)
    c.drawString(
        30 * MM, A0_H - 44 * MM,
        "第一场 SOP 萃取工作坊（主题：会员服务）· 热身段用：画出会员从入会到续约的旅程时间线",
    )
    # group box (top right)
    c.setFont("STSong-Light", 18)
    c.rect(A0_W - 120 * MM, A0_H - 52 * MM, 90 * MM, 22 * MM)
    c.drawString(A0_W - 116 * MM, A0_H - 46 * MM, "组号：______  记录人：______")
    c.setFont("STSong-Light", 14)
    c.drawString(
        30 * MM, A0_H - 54 * MM,
        "填写约定：每个节点一张黄色便利贴，写【stage 阶段｜actor 岗位｜touchpoint 触点｜timebox 时限】四项。",
    )


def draw_legend(c):
    x, y = 30 * MM, A0_H - 64 * MM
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
    top = A0_H - 80 * MM
    bottom = 40 * MM
    lane_h = (top - bottom) / 3.0
    for i, (title, sub) in enumerate(LANES):
        y1 = top - i * lane_h
        y0 = y1 - lane_h
        # lane background + border
        c.setStrokeColorRGB(0.2, 0.2, 0.2)
        c.setLineWidth(2)
        c.rect(20 * MM, y0, A0_W - 40 * MM, lane_h, fill=0, stroke=1)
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
        slot_w = (A0_W - 20 * MM - slot_x0 - 8 * MM) / NODE_COLS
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
        "打印说明：优先 A0（841×1189mm）横向整幅打印；无 A0 打印条件时打印 06b_A0_canvas_A3_tiled.pdf，"
        "按 3×3 网格（3 行×3 列，每张 A3 横向）拼接后复原整幅 A0，对位关系见各分块页角的 R行C列 编号。",
    )
    c.drawString(
        30 * MM, 10 * MM,
        "本画布为工作坊空白模板；所有场景与示例均为虚构，不含任何真实个人信息或企业信息，交付物中不出现客户名称。",
    )


def build_a0():
    c = canvas.Canvas(OUT_A0, pagesize=(A0_W, A0_H))
    c.setTitle("Member Journey Blank Canvas A0")
    draw_all(c)
    draw_footer(c)
    c.showPage()
    c.save()
    print("written:", OUT_A0)


def build_a3_tiled():
    """Tile the same canvas onto 9 A3 landscape pages (3x3), each with a
    row/col label and alignment crosses; content outside the page is clipped
    by the PDF mediabox, so each page shows exactly its tile."""
    c = canvas.Canvas(OUT_A3, pagesize=(A3_W, A3_H))
    c.setTitle("Member Journey Blank Canvas A0 - A3 tiled (3x3)")
    margin_x = (A3_W - TILE_W) / 2.0   # ~11.8mm side margins
    margin_y = (A3_H - TILE_H) / 2.0   # ~8.3mm top/bottom margins
    for r in range(ROWS):              # r=0 is the top row
        for col in range(COLS):
            # offset so that tile (r, col) of the A0 canvas lands inside this page
            dx = -(col * TILE_W) + margin_x
            dy = -((ROWS - 1 - r) * TILE_H) + margin_y
            c.saveState()
            c.translate(dx, dy)
            draw_all(c)
            c.restoreState()
            # trim box + alignment crosses (page space)
            c.setStrokeColorRGB(0.6, 0.6, 0.6)
            c.setLineWidth(0.6)
            c.rect(margin_x, margin_y, TILE_W, TILE_H, fill=0, stroke=1)
            for cx, cy in (
                (margin_x, margin_y),
                (margin_x + TILE_W, margin_y),
                (margin_x, margin_y + TILE_H),
                (margin_x + TILE_W, margin_y + TILE_H),
            ):
                c.line(cx - 4 * MM, cy, cx + 4 * MM, cy)
                c.line(cx, cy - 4 * MM, cx, cy + 4 * MM)
            c.setFont("STSong-Light", 11)
            c.setFillColorRGB(0.3, 0.3, 0.3)
            label = "块 R%dC%d / 共 9 块（3 行×3 列拼回整幅 A0）" % (r + 1, col + 1)
            c.drawString(margin_x, 5 * MM, label)
            c.drawRightString(margin_x + TILE_W, A3_H - 6 * MM,
                              "会员旅程空白画布 · A3 分块打印版")
            c.showPage()
    c.save()
    print("written:", OUT_A3)


def main():
    os.makedirs(os.path.dirname(OUT_A0), exist_ok=True)
    build_a0()
    build_a3_tiled()
    return 0


if __name__ == "__main__":
    sys.exit(main())
