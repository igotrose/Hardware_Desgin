# ESP32-C6-DevKit-Lipo Rev.B · 练习入口

用 KiCad 10 打开同目录的 [工程文件](ESP32-C6-DevKit-Lipo_Rev_B.kicad_pro)。工程包含原理图、当前练习 PCB、项目库和 3D 模型。PCB 已有板框和 76 个封装，可结合 [学习手册.pdf](学习手册.pdf) 第 5–8 页和附录 A1–A6 继续调整摆位，再进入布线章节。

需要从头绘制板框和导入封装时，另解压[空板练习包](../ESP32-C6-Layout-Practice.zip)，从它附带的手册第 2 页开始。

## 来源与改动

原板由 OLIMEX LTD. 设计，Rev.B 标注日期为 2025-10-17。2026-12-01 制作双层、1.6 mm 的空板练习副本，保留原理图和项目布线规则。当前 PCB 由该副本继续完成板框和初步摆位。硬件源文件按 CERN-OHL-S-2.0 提供，上游文档许可为 CC BY-SA 4.0。原作者声明及许可全文位于本目录。[原板固定版本](https://github.com/OLIMEX/ESP32-C6-DevKit-Lipo/tree/fcfea9716f07feffa607fbd40318f0c0e12c4031)

工程内附按需裁剪的厂商符号、封装和模型，库表及模型使用工程相对路径。在本练习库中，BAT1 的两个通孔坐标与 UEXT1 的十个正面焊膏开口按原板内嵌封装修订。BAT1 取用 DW02S 配套模型，U1 的模型文件名含 ESP32-C3，核对天线和结构时请使用 ESP32-C6-MINI-1 的规格图。厂商库许可见 `OLIMEX-library/LICENSE`。[厂商库固定版本](https://github.com/OLIMEX/KiCAD/tree/1cc7f5763b512e7db429c178da666bc409bb873f)
