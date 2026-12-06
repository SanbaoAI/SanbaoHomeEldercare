# SanbaoHomeEldercare｜中国居家养老商业研究 Agent

把日本、韩国、香港和新加坡的居家照护经验，转化成中国某个城市的一项可收费服务。输入城市、目标家庭、已有渠道或商业构想，Agent 交付一份立项判断，回答**谁付钱、买什么、怎么交付、能否赚钱、如何验证**。适用于居家养老创业者、服务机构和投资团队。

## 它会交付什么

1. **海外机制的本地用法。** 比较日常照护、家庭照顾者支持、协调和支付。逐项说明哪些能用、需要怎么改，以及国内需要哪些证据。
2. **一项可报价的商业产品。** 给出目标人群、购买时机、签约人和付款方、服务范围、交付标准、人员、责任和获客入口。对照客户已经在用的办法。
3. **可行性与立项建议。** 计算获客、人工、出行、售后、现金及产能，给出验证报价、限额付费试点、继续扩大、调整或停止的判断。写清最强反证、验证成本和停止条件。

例子见[上海 30 天家庭照护代办](skills/sanbao-china-home-eldercare/references/shanghai-example.md)。案例给出真实制度出处、演示报价和基准工时，可用于检查 Agent 的交付尺度。服务范围聚焦老人长期居家生活。医疗相关内容用于核对转介和责任边界。

## 安装

从 [GitHub Releases](https://github.com/SanbaoAI/SanbaoHomeEldercare/releases) 下载。两个平台都用当前会话的模型与已启用工具。离线或缺少关键本地证据时，Agent 会提供有条件的判断，并标出待核实项。

| 平台 | 安装方式 |
| --- | --- |
| **豆包工作** | 使用技能的本地导入入口，选择 `sanbao-china-home-eldercare.zip`。选择该技能，发出下方示例任务。 |
| **WorkBuddy 桌面版** | 从专家·技能·连接器打开「技能」，选择「添加技能 → 上传技能」，上传同一个 `sanbao-china-home-eldercare.zip`。 |
| **WorkBuddy Code CLI** | 将 `SanbaoHomeEldercare-WorkBuddy.zip` 解压到目录，用 `codebuddy --plugin-dir /你的解压目录` 启动。调用 `/sanbao-home-eldercare:sanbao-china-home-eldercare` 或请 WorkBuddy 调用 `sanbao-china-home-eldercare` 子代理。也可使用本仓库源码目录作为插件目录。 |

[豆包 Skill 接入文档](https://open.doubao.com/document/doubao-developer-guide/skill-integration-guide) · [WorkBuddy 桌面上传技能](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy Code 插件文档](https://www.workbuddy.cn/docs/cli/plugins)

## 示例任务

> 我们打算在苏州做居家养老。团队能跟一个社区服务站合作，还没有订单。请比较日本、韩国、香港和新加坡有什么做法能用到苏州，选择一个家属愿意为之付款的服务，给定价、获客路径、每单成本和一个六周验证方案，最终给出立项判断。没有证据的数字标为假设。

## 从源码构建

使用 Python 3.11 或更新版本，在仓库根目录执行：

```sh
python3 -m unittest discover -s tests -v
python3 scripts/build_packages.py
```

生成两个 ZIP 及 SHA-256 校验清单，位于 `dist/`。WorkBuddy Code 的插件入口为 [.codebuddy-plugin/plugin.json](.codebuddy-plugin/plugin.json)。核心流程见 [SKILL.md](skills/sanbao-china-home-eldercare/SKILL.md)。

本项目源自 SanbaoFinancialServices，采用 Apache-2.0 许可。见 [NOTICE](NOTICE.md) 和 [LICENSE](LICENSE)。
