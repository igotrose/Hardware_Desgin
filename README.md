# Hardware Design

硬件学习资料和设计项目统一收在本仓库。[硬件学习](learning/README.md)按主题整理通用笔记、参考资料和练习。与具体项目有关的资料放在对应项目目录。

每个硬件项目使用一个独立文件夹。项目内用 `hardware/<板卡>/` 存放 KiCad 工程和板级专用库，用 `docs/` 存放器件规格书及审核资料。需要单独维护设计基线和跨板接口的项目可使用 `hardware_library/`。公用 KiCad 库统一位于 [`libraries/`](libraries/README.md)。

| 项目 | 工程入口 |
| --- | --- |
| [星豚 ROCK 4D 拓展供电](XingTun_ROCK4D/README.md) | [扩展板](XingTun_ROCK4D/hardware/expansion/expansion-v3.kicad_pro) · [电源板](XingTun_ROCK4D/hardware/power/power-v3.kicad_pro) |

新建项目时，在根目录添加项目文件夹和项目 `README.md`，并把工程入口加到上表。板卡需要公用器件时，在项目级 KiCad 库表中使用 `${KIPRJMOD}` 相对路径注册。制造审核通过后，把 BOM、贴片坐标和 Gerber 输出到相应项目的 `outputs/`。
