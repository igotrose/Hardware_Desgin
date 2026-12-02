# ESP32-C6 双层板 Layout 练习

[下载完整练习包（KiCad 工程和中文 PDF）](tutorial/ESP32-C6-Layout-Practice.zip)

将整个 ZIP 解压到一个新目录，打开唯一的 `ESP32-C6-DevKit-Lipo_Rev_B.kicad_pro`，照同目录《学习手册.pdf》第 2 页操作。在工程管理器中打开原理图和 PCB，按 F8 执行「从原理图更新 PCB」，把封装放到画布空处并保存。往后一直在这份板上练习。

板卡选用 Olimex ESP32-C6-DevKit-Lipo Rev.B（板图日期 2025-10-17）。U1 为乐鑫 ESP32-C6-MINI-1-N4 模组。载板是 1.6 mm 双层板，板框为 25.40 × 44.45 mm。当前状态为学习参考，制造审核待完成。

| 手册页码 | 在自己的工程上完成 |
| --- | --- |
| 2–4 | 从原理图导入 76 个封装，核对板层和规则，画出闭合板框 |
| 5–8 | 定位模组和机械接口，按电路分组摆件，比较电感朝向，检查正反面 |
| 9–12 | 从 U2 到 L1 走通第一条线，完成电源、USB、GPIO 与其余网络 |
| 13–16 | 建立地铜，检查回流、丝印、ERC、DRC 和一致性，预览 Gerber 与钻孔 |
| 17–23 | 查全板网络与端点，对照正反面实际走线和器件位号 |
| A1–A6 | 逐组了解器件怎么摆、为什么靠近相应焊盘，并查 76 个封装的坐标、面别和角度 |

## 器件摆位练习进度

当前留有一份[摆位练习 PCB](tutorial/placement/ESP32-C6-DevKit-Lipo_Rev_B.kicad_pcb)，包含板框和 76 个已导入的封装，布线待完成。若要接着练习，另解压一份练习包，把此 PCB 放到新解压目录并替换同名空板，再用其中的 `.kicad_pro` 打开工程。放在同目录的库和模型可继续使用。

## 维护与验证

`upstream/` 存放固定版本的原始 KiCad 工程、厂商原理图、BOM、丝印资料和三维模型。`checks/` 存放工程检查记录，包含空板验证与原版报告。练习包收录可独立使用的项目库和模型。[上游来源与许可](upstream/Source.md) · [练习起点验证](checks/schematic-to-pcb.md)

原始已布线板在 KiCad CLI 10.0.8 下有 0 项未连接、2 个 DRC 错误和 256 个警告。USB-JTAG1 的 A1、B12 热焊盘各只有一根辐条，规则要求至少两根。原理图一致性另有 8 项差异。练习板需按自己的结果逐项审核。[原版 ERC](checks/upstream-erc.txt) · [原版 DRC 与一致性](checks/upstream-drc.txt)

原板与派生练习硬件采用 CERN-OHL-S-2.0，手册采用 CC BY-SA 4.0。包内保留厂商库的来源和许可。[Olimex Rev.B 源码](https://github.com/OLIMEX/ESP32-C6-DevKit-Lipo/tree/fcfea9716f07feffa607fbd40318f0c0e12c4031) · [Olimex KiCad 元件库](https://github.com/OLIMEX/KiCAD/tree/1cc7f5763b512e7db429c178da666bc409bb873f)
