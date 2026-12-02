# 会员服务主题 SOP 萃取工作坊引导材料（订单 S1-INT-013 交付包）

完整引导材料包：3.5 小时（210 分钟）工作坊的议程、引导师话术与提问卡、3 份分组任务单、例外场景提示卡、A0 会员旅程空白画布 PDF、物料清单、线上备选方案、通用 SOP 卡片格式模板。参与岗位：会员经理、前台、运营、招商代表（6–10 人，分 3 组）。

## 文件清单（docs/）

| 文件 | 内容 | 对应验收标准 |
|---|---|---|
| 01_workshop_agenda.md | 议程总表（精确到分钟，8 段合计 210 分钟）+ 超时吸收规则 + 分组混编 | AC1 |
| 02_facilitator_script.md | 引导师逐段话术与提问卡（8 段，每段 ≥3 个引导问题，标注映射） | AC2 |
| 03_group_task_sheets.md | 3 份分组任务单（目标 SOP、起点与终点、必须回答的问题、岗位构成、时限） | AC2 |
| 04_materials_checklist.md | 物料清单（便利贴颜色、马克笔、计时器、点贴等）+ 颜色语义约定 | 【本单范围】材料项 |
| 05_exception_cards.md | 例外场景提示卡 8 张（含订单点名 4 场景），全部虚构（fictional=true）+ 空白新写卡模板 | AC3 |
| 06_A0_member_journey_canvas.pdf | A0 会员旅程空白画布（A0 横向 1189×841mm 可打印；含 A3 拼接说明） | AC4 |
| 07_online_whiteboard_guide.md | 线上备选方案：视频会议 + 在线白板的操作步骤（7 步逐步表） | AC4 |
| 08_sop_card_template.csv | 通用 SOP 卡片格式模板（8 列表头 + 虚构示例行，R/A/C/I + 步骤时限；每张卡 ≤12 步） | 【本单范围】产出格式项 |

## 验收标准逐条核验方法

| AC | 原文 | 核验方法 |
|---|---|---|
| 1 | The agenda is precise to the minute, with the combined duration of all segments totaling 210 minutes | `python tools/verify_deliverables.py --ac1`：解析议程表，断言 8 段、SUM(duration_min)==210、start_min 连续 |
| 2 | Each of the 3 target SOPs has a group task sheet, and each script section contains at least 3 guiding questions | `--ac2`：断言任务单==3（SOP-MS-001/002/003）且每份 ≥3 必答问题；话术 8 节每节 ≥3 问 |
| 3 | At least 6 exception scenario prompt cards, all featuring fictional scenarios | `--ac3`：断言例外卡 ≥6 且每张 fictional=true |
| 4 | Provide a printable PDF of the A0 Member Journey Canvas along with step-by-step instructions for the online whiteboard | `--ac4`：pypdf 读取 PDF 页面尺寸断言 == A0 landscape（1189×841mm）；断言白板步骤 ≥5 |

一键全跑：`python tools/verify_deliverables.py`（0 退出码 = 4 条全过）。

## 运行环境与版本（验证实测所用）

- OS: Windows（Git Bash 会话）；Python 3.13.14（实测 `python --version`，见 evidence/verification_log.txt）
- 生成 PDF：reportlab 5.1.0（`tools/build_canvas_pdf.py`，重生成命令 `python tools/build_canvas_pdf.py`）
- 读 PDF 验证：pypdf 7.2.0
- 验证脚本无第三方依赖时的降级：AC4 需要 pypdf；其余 AC 仅用 Python 标准库。

## 说明与边界

- `08_sop_card_template.csv` 中数据行为**虚构示例**（企业/岗位均为占位演示），供工作坊誊写定稿时对照格式；现场产出以工作坊萃取结果为准。
- 全部场景、企业名（A 企业…H 企业）与数字均为虚构；不含真实个人信息或企业信息；交付物中不出现客户名称。
- 依赖其他工单的接口：本单为纯文档材料包，无系统接口依赖，无需 stub。
