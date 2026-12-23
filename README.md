<!-- mcp-name: io.github.tanbopiao/iee-engine -->
# IEE 引擎 · 本体-架构-算子补全 · iee-engine

> 铭文：名定体生，体定用成

## English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
**iee-engine** is a lightweight MCP (Model Context Protocol) server that turns a named concept into a complete implementation scaffold in three traceable stages:

1. **derive** — name + semantics → logical ontology (elements, relations, constraints)
2. **blueprint** — ontology → layered architecture (registry / operators / verification)
3. **emit** — architecture → operator skeleton (function stubs, dispatch table, test stubs)

Every stage keeps provenance, so the whole chain from naming to code is auditable. Pure Python standard library, zero dependencies, single stdio transport.

### Install

```bash
pip install iee-engine
```

### Run as MCP server (stdio)

```bash
iee-engine-mcp
```

Or in an MCP client config:

```json
{
  "mcpServers": {
    "iee-engine": {
      "command": "iee-engine-mcp",
      "args": []
    }
  }
}
```

### Use as a library

```python
from iee_engine.core import derive, blueprint, emit

ontology = derive(name="ledger", semantics="append-only entries", elements=["register", "resolve"], constraints=["entries are immutable"])
arch = blueprint(ontology)
skeleton = emit(arch)
```

### Tools

| Tool | Input | Output |
| --- | --- | --- |
| `derive` | `name`, `semantics`, `elements[]`, `constraints[]` | logical ontology |
| `blueprint` | `ontology` | layered architecture |
| `emit` | `architecture` | operator skeleton with dispatch keys |

## 逻辑本体

命名与语义入引擎，三段映射：命名→逻辑本体（要素/关系/约束）→架构（分层）→算子骨架；段段留痕可溯。

## 架构

```
补全引擎（三段映射）
  ├─ derive：命名+语义 → 逻辑本体
  ├─ blueprint：本体 → 架构分层
  └─ emit：架构 → 算子骨架（含注册表与测试桩）
```

## 算子注册

- `derive`
- `blueprint`
- `emit`

## 道统谱系

iee-engine 是道统工具族的一员，同族还有宗源根（谱系总册）、宗源编年史（时序记事册）、天罡壶（淬炼熔炉）、地格（空间格网）、关台（查验放行）、欧米伽决策（终局裁断）。命名取自华夏道统语义，详见各仓。

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（32 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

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

**What is iee-engine?**
IEE 引擎 · 本体-架构-算子补全 · iee-engine (iee-engine) — 1. derive — name + semantics → logical ontology (elements, relations, constraints) 2. blueprint — ontology → layered arc. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
pip install iee-engine
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
