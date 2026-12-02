# EEZ BB3 可编程电源精度与过流保护验收系统

面向 DCP405 通道验收，结合 SCPI 响应、万用表参考读数和过流动作记录，分别判断电压精度与保护动作。报告保留两路误差和失败阶段，供测试人员按通道复测。

## 验算电压误差与过流保护动作

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/bench-psu-acceptance
python bb3_acceptance.py demo.json
python -B -m unittest discover -s . -v
```

合成样例以 4.999 V 为参考，设定 5.000 V、读回 4.998 V，两项误差均为 1 mV。正常样例跳闸后关闭输出、恢复后开启，误开样例被检出。

## 实现与文档

- [查看核心源码 · bb3_acceptance.py](project-extensions/bench-psu-acceptance/bb3_acceptance.py)
- [主控板设计](mcu) · [电源输出模块](dcp405) · [背板设计](bp3c) · [装配与测试资料](docs)
- [接口、输入格式与示例](project-extensions/bench-psu-acceptance/IMPLEMENTATION.md)

## 开源组件与许可

EEZ BB3 提供模块化电源硬件设计。 [EEZ BB3 固定版本](https://github.com/eez-open/modular-psu/tree/c3d30a6210cdd23bfa65dfc6d33a673687253be2) · [构建文档](README.upstream.md) · [许可说明](LICENSE.TXT)
