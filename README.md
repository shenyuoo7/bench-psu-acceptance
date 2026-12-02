# EEZ BB3 可编程电源精度与过流保护验收系统

面向 DCP405 通道验收，结合 SCPI 响应、万用表参考读数和过流动作记录，分别判断电压精度与保护动作。报告保留两路误差和失败阶段，供测试人员按通道复测。

## 系统源码

系统采用 [modular-psu](https://github.com/eez-open/modular-psu/tree/c3d30a6210cdd23bfa65dfc6d33a673687253be2) 的源码快照，点击下列目录或文件即可查看实现。

- [主控板设计](mcu)
- [电源输出模块](dcp405)
- [背板设计](bp3c)
- [装配与测试资料](docs)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `bb3_acceptance.py`](project-extensions/bench-psu-acceptance/bb3_acceptance.py)**

[扩展说明、输入样例及运行步骤](project-extensions/bench-psu-acceptance/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/bench-psu-acceptance`。

