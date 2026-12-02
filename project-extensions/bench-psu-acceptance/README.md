# EEZ BB3 可编程电源精度与过流保护验收系统

面向 DCP405 通道验收，结合 SCPI 响应、万用表参考读数和过流动作记录，分别判断电压精度与保护动作。报告保留两路误差和失败阶段，供测试人员按通道复测。

**[查看核心源码 · `bb3_acceptance.py`](bb3_acceptance.py)**

[test_portfolio.py](test_portfolio.py) · [demo.json](demo.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python bb3_acceptance.py demo.json
python -B -m unittest discover -s . -v
```

## 验证范围

合成样例以 4.999 V 为参考，设定 5.000 V、读回 4.998 V，两项误差均为 1 mV。正常样例跳闸后关闭输出、恢复后开启，误开样例被检出。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 modular-psu。[来源与对应版本](UPSTREAM.md)
