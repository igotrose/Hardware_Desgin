# ESP32-C6 双层板 Layout 练习

主控平台为乐鑫 ESP32-C6，板卡为 Olimex 的 ESP32-C6-DevKit-Lipo Rev.B。ESP32-C6 于 2023 年 1 月上市，本次选用的 Rev.B 板图日期为 2025-10-17。板上使用 ESP32-C6-MINI-1-N4 模组，练习范围为模组载板。基板为 1.6 mm 双层板，板框中心线尺寸 25.40 × 44.45 mm。当前状态为学习参考，制造审核待完成。[乐鑫芯片上市公告](https://www.espressif.com/en/news/ESP32-C6_Available)

[打开中文 Layout 手册（18 页）](tutorial/ESP32-C6-Layout-Handbook.pdf) · [下载未布线练习包](tutorial/ESP32-C6-Layout-Practice.zip)

## 做第一遍练习

将新版 ZIP 解压到一个新文件夹，保留自己之前的练习。按下表选择起点，将该子目录里的 `ESP32-C6-DevKit-Lipo_Rev_B.kicad_pcb` 复制到**刚解压的根目录**，覆盖其中同名板文件，再打开根目录的 .kicad_pro。

| 练习目标 | 起点 | 从哪一页开始 |
| --- | --- | --- |
| 画板框 → 摆件 → 布线 | `full-layout-start/`，空板框，60 个器件在板外 | 第 2 页；画好框后在同一工程继续 |
| 专练摆件 | `placement-start/`，板框已画好，60 个器件在板外 | 第 4 页；先把 U1 摆到板边 |
| 专练板框 | `board-outline-start/`，器件在原位，Edge.Cuts 为空 | 第 2–3 页 |
| 专练布线 | 直接打开新解压的根工程，板框和摆件都在原位 | 第 8 页 |

摆件练习保留 USB-C 插座、排针、按键等 24 个封装的原始位置，用作机械参照。其余 60 个封装按功能组排在板外。建议先独立摆一版，再打开[已布线参考工程](upstream/ESP32-C6-DevKit-Lipo_Rev_B.kicad_pro)，对照模组天线方向、去耦回路、USB 串联电阻与地返回路径。[摆件起点验证](checks/placement-start.md) · [板框重建验证](checks/board-outline.md)

| 页码 | 练习内容 |
| --- | --- |
| 1–3 | 画板框并验证闭合与机械尺寸 |
| 4–7 | 摆模组与功能组、比较两种朝向、审查正反面及试走 |
| 8–10 | 第一条短线、3.3 V 电源与两组 USB-C |
| 11–13 | 控制与扩展、铺铜回流、DRC 验收 |
| 14–18 | 全板网络与引脚对照 |

## 原版与练习版

源工程、原理图、板图和上游随附的 3D 模型收在 upstream/。已放置符号与封装保存在 KiCad 文件中。原版的 4 个 LED 颜色 STEP 引用指向额外的 Olimex 模型库；U1 的 3D 文件名标为 C3，模组的尺寸和天线要求请对照 C6 模组数据手册。[上游来源与许可](upstream/Source.md) · [原理图 PDF](upstream/ESP32-C6-DevKit-Lipo_Rev_B.pdf) · [Rev.B BOM](upstream/ESP32-C6-DevKit-Lipo_Rev_B_BOM.csv) · [乐鑫模组数据手册](https://documentation.espressif.com/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)

根目录的布线副本保留原理图、板框、84 个封装及其原始摆位、GND 铜区边界和两处只禁止铺铜的规则区；已去除 965 段走线、120 个独立过孔、251 个自动泪滴和旧填充。天线区域靠模组伸出板边留出空间。KiCad 规则区、外壳净空与射频表现要分别核对。[乐鑫载板布局指南](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c6/pcb-layout-design.html)

## 检查基线

2026-12-01 使用 KiCad CLI 10.0.8 对独立副本执行 ERC、DRC 和原理图与 PCB 一致性检查。原版 ERC 有 0 个错误、258 个警告。DRC 有 2 个错误、256 个警告、0 项未连接；独立的一致性检查有 8 项差异。USB-JTAG1 的 A1 和 B12 热焊盘各只有 1 根辐条，工程规则要求至少 2 根。其余一致性差异涉及 C9 的装配状态和 7 个器件字段。待复核项保留在报告中。[原版 ERC](checks/upstream-erc.txt) · [原版 DRC 与一致性报告](checks/upstream-drc.txt)

练习包附项目级符号库和封装库，覆盖本板 24 种符号与 28 种封装，并包含 4 个原版外部 LED 模型。已验证练习板及随包封装引用的模型路径。补入的库为按标识匹配的厂商版本，使用 Apache-2.0。[Olimex 库固定版本](https://github.com/OLIMEX/KiCAD/tree/1cc7f5763b512e7db429c178da666bc409bb873f)

练习包解压后的初始状态有 202 个未连接项、8 项一致性差异。项目库生效后，练习版 ERC 为 0 错误、56 警告；DRC 为 0 错误、175 警告。比较起点时先保持未填铜，练习完成后重新填铜再检查。[练习版 ERC](checks/practice-erc.txt) · [练习版 DRC 与一致性报告](checks/practice-drc.txt)

## 使用许可

上游硬件与派生练习硬件使用 CERN-OHL-S-2.0，上游文档、新版教学手册采用 CC BY-SA 4.0。源工程固定于 Olimex 提交 `fcfea9716f07feffa607fbd40318f0c0e12c4031`。练习包内附改动说明与来源。[Olimex 原始版本](https://github.com/OLIMEX/ESP32-C6-DevKit-Lipo/tree/fcfea9716f07feffa607fbd40318f0c0e12c4031)
