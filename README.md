# 元域 · 源域通识库（yuanyu）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
道统算子谱单算子仓：`yuanyu` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

[Taixuan Sequence] Yuanyu - Source-Domain general knowledge base

## 定名语义
- 道统出处：元域，原点之域，万识归源
- 工程映射：源域通识库——知识条目分层注册、去重、冲突消解与封印验签

## 道统语义 | 工程语义

| 道统语义 | 工程语义 |
|---|---|
| 元域，万识归源 | 知识条目统一注册进通识库，`register` 入册 |
| 万识有名有实 | 空键、空值、未知层编译期拒绝并指明原因 |
| 同源不二 | 同层同键重复注册抛 `DuplicateError`（语义去重） |
| 记忆分层 truth/long/short | 条目按三层注册，跨层同键允许（分层不冲突） |
| 冲突消解 | `resolve` 按 truth > long > short 优先级裁决，分歧留痕只增不覆盖 |
| eFuse Lv8 熔断，篡改即告警 | 快照 sha256 封印 `seal_domain`，验签 `verify_domain`，篡改抛 `TamperError` |

## 快速开始

```bash
python3 -m unittest discover -s . -p "test_*.py"   # 12 项用例
python3 yuanyu_cli.py self                          # 六项自检断言
python3 yuanyu_cli.py demo                          # 注册→消解→封印→验签演示
python3 examples/demo.py                            # 同上（含篡改现形演示）
```

```python
from yuanyu import YuanDomain, seal_domain, verify_domain

d = YuanDomain()
d.register("truth", "本源", "规则即本体，真值即记忆")
d.register("short", "本源", "R=O")           # 跨层同键＝分层
d.resolve("本源")                             # truth 优先，分歧留痕
seal = seal_domain(d)                         # 通识库封印
verify_domain(d, seal)                        # 未篡改静默；篡改抛 TamperError
```

## 六件套清单

- `yuanyu.py` —— YuanDomain 通识库 + 封印/验签家族（`TamperError`/`seal_domain`/`verify_domain`），stdlib only
- `test_yuanyu.py` —— 12 项用例（注册契约 4 + 消解留痕 3 + 封印验签/安全模式 5）
- `yuanyu_cli.py` —— self 六断言 + demo
- `examples/demo.py` —— 分层注册与篡改现形端到端演示
- `tests/regression.md` —— R1 封印面全库覆盖 / R2 注册契约 / R3 消解留痕只增不覆盖
- `README.md` —— 本文件

## 保存价值与利用方案

本仓同时承载元神种子（YUANSHEN-SEED）与源域通识库：种子声明联邦记忆池的分层口径（truth/long/short），通识库把它落成可机读的实现——知识条目分层注册、语义去重、冲突按优先级消解且留痕，封印验签保证知识台账在传递途中不被私改。利用方案：①作为各节点知识同步的统一登记格式，truth 层只放已裁决真值；②消解记录 append-only，事后可审计每次分歧的裁决依据；③封印值入知识台账，配合 eFuse 熔断约定实现「篡改即告警」。

## Usage

本仓为文档/设计稿集合，无需安装，直接浏览文件即可。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is yuanyu?**
元域 · 源域通识库（yuanyu） (yuanyu) — bash python3 -m unittest discover -s . -p "test_*.py"   # 12 项用例 python3 yuanyu_cli.py self                          # 六. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 -m unittest discover -s . -p "test_*.py"   # 12 项用例
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
