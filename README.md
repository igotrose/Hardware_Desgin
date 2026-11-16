# 星豚 ROCK 4D 拓展供电（KiCad）

独立 KiCad 迁移仓库，主分支 `main`。

## 当前状态

**已建立两板转换审核草稿；尚未完成核对，不可用于生产。**

- 扩展板迁移草稿入口：`hardware/expansion/migration_review/expansion-v3.kicad_pro`
- 供电板迁移草稿入口：`hardware/power/migration_review/power-v3.kicad_pro`
- `hardware/expansion/expansion.kicad_pro` 和 `hardware/power/power.kicad_pro` 是原有空模板，不包含迁移后的设计。
- 审核草稿已通过 KiCad 10 命令行读取；原理图、封装、PCB 和规则仍需复核。扩展板 84 个、供电板 12 个源 STEP 模型已接入并完成坐标比对。
- 已修复导入导致的批注和部分网络问题；最近记录的 DRC 为扩展板 699 项、供电板 50 项，扩展板另有 1 项未连接。ERC 和设计规则仍需审核。
- 两板当前源网表与草稿网表的已连接引脚分组已作比对，未发现拆网、合网或误接入；PCB、设计规则和器件选型仍需审核。供电板新增的 15 个候选封装须逐项核验尺寸、引脚、阻焊和钢网。

## 器件资料

器件资料见 [docs](docs/README.md)。不收录立创 EDA 工程、原生库或快照；原设计保留在独立的本地原工程目录。

## 迁移与验收

1. 从源工程逐板迁移符号、封装、引脚映射、网络、板框及布线。
2. 将自定义符号/封装库纳入仓库，库路径使用 `${KIPRJMOD}` 相对路径。
3. 核对两板接口、电源网络、层叠、安装孔及设计规则。
4. 分别执行 ERC/DRC，记录豁免原因，并逐项对照源设计。
5. 通过设计审查后再生成 BOM、贴片坐标和 Gerber；输出放入忽略的 `outputs/`。

## Git 工作流

修改前运行 `git status`；按电路功能拆分提交，提交前检查 `git diff`。
使用 `git switch -c design/<主题>` 建立设计分支。发布制造版本前创建明确版本标签。

## 后续上传 GitHub

先在 GitHub 建立空仓库，再在本目录执行（替换 OWNER）：

```powershell
git remote add origin https://github.com/OWNER/xingtun-rock4d-expansion-power.git
git push -u origin main
```

当前未配置远端、未上传。公开前核查源库授权、项目元数据及公开范围；许可证待项目所有者确定。

## 独立副本核对

从当前 Git 提交导出独立副本后，用 KiCad 10 重新检查：两板网表的网络引脚集合与工作目录一致，ERC 和 DRC 数量一致；扩展板 115 个、供电板 31 个 PCB 与封装库模型引用均指向副本内存在的文件。重新导出的无板体 STEP 装配分别包含 84 和 12 个模型；供电板缺少板框，导出时仍有板框警告。此检查验证提交内容可独立解析，不代表电路、布局或制造资料已验收。
