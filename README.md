# EEZ BB3 电源的电压精度与过流动作验收

EEZ BB3 将 STM32F769 主控、BP3C 背板和 DCP405 直流输出模块组合成可编程电源。验收一条输出通道时，既要核对设定值和回读值的误差，也要看到过流保护触发后输出确实关闭。本项目读取已记录的 SCPI 响应和独立万用表读数，生成一份保留模块编号、通道和万用表校准记录编号的 JSON 报告，便于测试人员复测失败项。

## 通道 1 的三次观测

| 阶段 | 查询记录 | 判定 |
| --- | --- | --- |
| 正常输出 | `VOLT?` 为 5.000 V，`MEAS?` 为 4.998 V，万用表为 4.999 V | 两项分别对万用表取绝对误差，均为 0.001 V |
| 过流跳闸 | `CURR:PROT:TRIP?` 为 1，`OUTP?` 为 0 | 保护置位且输出关闭 |
| 恢复输出 | 上述两项依次为 0、1 | 保护清除且输出开启 |

三个阶段均检查 `INST:NSEL?` 是否仍指向记录中的通道。示例允许的最大绝对误差为 0.010 V，程序用十进制数比较，恰好等于限值也通过。若跳闸标志已经置位而输出仍开，报告把 `trip_output_enabled` 列入失败项。

## 在工作站重算报告

从仓库根目录运行，使用 Python 3.11 或更高版本和标准库。

```sh
cd project-extensions/bench-psu-acceptance
python -B bb3_acceptance.py demo.json
python -B -m unittest discover -s . -v
```

样例产生 `setpoint_error_v` 和 `readback_error_v` 各 0.001、`failures` 为空、`passed` 为 true。三项测试覆盖正常恢复、跳闸误开与容差边界。整组输入及容差均为合成数据，实物出厂验收还需仪器采集和负载测试记录。
