# 星豚 ROCK 4D 拓展供电（KiCad）

独立 KiCad 迁移仓库，主分支 `main`。

## 当前状态

**当前仅建立项目骨架，尚未迁移电路或布线，不可用于生产。**

- 扩展板入口：`hardware/expansion/expansion.kicad_pro`
- 供电管理板入口：`hardware/power/power.kicad_pro`
- 工程模板使用 KiCad 8 文件格式，建议使用 KiCad 8 或更新版本打开。
- 本机未发现 KiCad CLI，因此尚未通过 KiCad 实际打开及 ERC/DRC 验证。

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
