# 硬件学习

通用硬件笔记、参考资料、实验和练习按主题放在 `learning/<主题>/`，例如 `learning/power-supplies/`。积累了多份资料的主题可用 `README.md` 记录学习目标、资料来源、实验条件和结论。

与现有板卡直接相关的设计资料和测试记录保存在对应项目目录。需要独立交付的设计在仓库根目录建立项目文件夹。可跨项目复用的 KiCad 符号、封装和 3D 模型放在 [公用 KiCad 库](../libraries/README.md)。

## PCB 临摹练习

当前主练板是 **Olimex ESP32-C6-DevKit-Lipo Rev.B**。从空白 Edge.Cuts 画板框，核对机械尺寸和接口位置，再把模组、电源、USB 串阻和其他板外器件分组摆回板内，比较焊盘朝向后开始布线。[学习手册（PDF）](pcb-redraw/esp32-c6-devkit-lipo/tutorial/ESP32-C6-Layout-Handbook.pdf) · [未布线练习包](pcb-redraw/esp32-c6-devkit-lipo/tutorial/ESP32-C6-Layout-Practice.zip) · [原版工程与检查报告](pcb-redraw/esp32-c6-devkit-lipo/README.md)
