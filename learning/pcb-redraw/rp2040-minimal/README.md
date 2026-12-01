# RP2040 双层板 Layout 学习手册

用 Raspberry Pi 的 RP2040 最小系统板练习摆件、走线、铺铜与 DRC。先通读一页，再在未布线副本上完成这一页的过关检查。

[打开学习手册（PDF，13 页）](tutorial/RP2040-KiCad-Handbook.pdf) · [下载配套 KiCad 10 未布线工程](tutorial/RP2040-Layout-Practice.zip)

| 页码 | 练习 |
| --- | --- |
| 1–3 | 按目录选择章节，打开副本，走通第一条短线，比较摆件朝向。 |
| 4–8 | 依次处理供电与去耦、晶振、QSPI、USB、GPIO 和底层地铜。 |
| 9–10 | 定位 DRC 问题、对照原版，并任选一个电路从 PCB 读回原理图。 |
| 11–13 | 按网络和引脚查电源、地、关键信号和扩展接口。 |

练习包保留封装、铜区边界和原理图。KiCad CLI 10.0.8 检查初始未布线板得到 150 项未连接、0 项原理图一致性差异。已布线原版和资料可从以下入口打开。

[已布线 KiCad 工程](upstream/RPI-RP2040-MINIMAL_R3-S1.kicad_pro) · [官方原理图 PDF](upstream/RPI-RP2040-MINIMAL_R3-S1.pdf) · [官方 BOM](upstream/RPI-RP2040-MINIMAL_R3-S1_BOM.xlsx)

## 来源与检查基线

- 作者为 Raspberry Pi Ltd，硬件发布包采用 [MIT 许可证](upstream/LICENSE.txt)。[官方原始 ZIP](https://datasheets.raspberrypi.com/rp2040/Minimal-KiCAD.zip) 的 SHA-256 为 `8fdae5c1d3d8e58f43a45cd604ce9836b1ad4649f11eca4a9bea97eec6c2093a`。
- 2026-12-01 使用 KiCad CLI 10.0.8 在独立解压副本读取原理图和 PCB。[ERC 报告](checks/erc.txt) 记录 2 项错误、114 项警告。错误分别为 U1 的两个 OUT 引脚相连，以及坐标 (107.95, 158.75) mm 处一段 0.635 mm 的悬空导线。保留原始设计与检查结果，两项均待复核。
- [含原理图一致性检查的 DRC 报告](checks/drc.txt) 记录 34 项封装库警告、0 项未连接、0 项原理图与 PCB 差异。报告末尾列有工程原本忽略的检查。此基线仅用于学习比对，制造审核待完成。
- 官方文件内嵌已放置的符号、封装和 PCB 引用的十种 STEP 模型。发布包未附作者的 RPI 数据库和独立封装库；现有器件可读、可编辑，从库重新放置或更新同款器件时，需要先把内嵌定义保存到自己的项目库。ERC 的 111 项库链接警告和 DRC 的 34 项警告与此外部库依赖有关。
