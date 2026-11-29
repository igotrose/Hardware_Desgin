# 公用 KiCad 库

| 类型 | 目录或文件 |
| --- | --- |
| 符号 | [`symbols/HardwareDesign_Shared.kicad_sym`](symbols/HardwareDesign_Shared.kicad_sym) |
| 封装 | [`footprints/HardwareDesign_Shared.pretty/`](footprints/HardwareDesign_Shared.pretty/) |
| 3D 模型 | [`3dmodels/HardwareDesign_Shared.3dshapes/`](3dmodels/HardwareDesign_Shared.3dshapes/) |

首批公用器件沿用星豚 ROCK 4D 扩展板的库定义，包括 10 kΩ 电阻 `0603WAF1002T5E`、100 nF 电容 `C0603X104K050T` 以及各自的 0603 封装和 STEP 模型。原始库定义和来源位于 [扩展板工程](../XingTun_ROCK4D/hardware/expansion/)。

工程位于 `<项目>/hardware/<板卡>/` 时，在项目级 `sym-lib-table` 和 `fp-lib-table` 中使用库名 `HardwareDesign_Shared`，URI 分别为 `${KIPRJMOD}/../../../libraries/symbols/HardwareDesign_Shared.kicad_sym` 和 `${KIPRJMOD}/../../../libraries/footprints/HardwareDesign_Shared.pretty`。共享封装的 STEP 引用按同一板卡目录深度解析。

收录公用元件时保留来源和型号，核对符号引脚、封装焊盘、阻焊、钢网及 3D 安装方向。已经用于原理图或 PCB 的板级库可继续使用原有标识，以便按板卡分别审核库更新。
