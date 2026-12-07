# SanbaoHomeEldercare｜中国居家养老商业研究

给出一个城市、一类家庭和你能接触的渠道，SanbaoHomeEldercare 会调查当地的服务与付款方式，借鉴日本、韩国、香港和新加坡的做法，选出**一项可以报价的居家养老服务**，并给出**是否值得投入试点**的判断。适合养老服务团队、创业者和投资人评估日常照护、家庭照顾者支持和服务协调等业务。

## 有哪些 Agent 和 Skill

当前版本包含 **1 个原生 Agent、1 个可独立导入的 Skill**。它们共用同一套研究流程。

| 组件 | 做什么 | 在哪里用 |
| --- | --- | --- |
| **Agent · 中国居家养老商业研究** [`sanbao-china-home-eldercare`](agents/sanbao-china-home-eldercare.md) | 负责完整任务。界定要做的商业决定，调用 Skill 做尽调，比较方案并选出一个首选交易，交付带反证和条件的立项备忘录。已经在试点的项目，可以用真实订单和成本记录复盘。 | WorkBuddy Code 原生子代理 |
| **Skill · 中国居家养老商业可行性** [`sanbao-china-home-eldercare`](skills/sanbao-china-home-eldercare/SKILL.md) | 定义怎么查四地原始资料、怎么核对国内的付款与准入、怎么设计服务合同和测算每单账，以及证据不足时如何验证。可从头跑一遍，也可单独复核用户带来的一个方案。 | 豆包工作、WorkBuddy 桌面和 WorkBuddy Code |

## 会做哪些工作

| 工作 | 交付内容 |
| --- | --- |
| **拆解本地交易** | 在哪个生活场景下会买，老人、子女、机构谁使用、谁签约、谁付钱。核对当地公共服务、社区顾问、家政和既有照护机构等替代方案。 |
| **把海外做法放进中国情境** | 比较日本的照护计划与协调、韩国的居家服务分项、香港服务商的选择与切换、新加坡的家庭照顾者支持。逐项交代原地制度依赖、本地对应条件、能否采用和如何验证。见[海外机制与本地转译](skills/sanbao-china-home-eldercare/references/market-transfer.md)。 |
| **收敛成一项能卖的服务** | 比较家庭直付、机构采购和可核实的公共支付路径，选出一条优先验证的交易。给出服务期限、价格、获客入口、交付人员与替班、验收标准、退款责任及续购理由。 |
| **算清每一单和试点的账** | 测算实收、人员工时、出行、质检、售后、获客成本、现金占用与产能。对比基准和下行，找出哪项成本一旦升高就会吃掉首单贡献。见[商业可行性与决策](skills/sanbao-china-home-eldercare/references/commercial-feasibility.md)。 |
| **给出立项与复盘判断** | 建议验证报价、限额付费试点、继续扩大、调整或停止。附上最强反证、证据缺口、预算建议、负责人、回看时间和停止条件。真实付费、复购和履约记录决定下一阶段是否成立。 |

每轮最后交付**一份商业可行性备忘录**，标清已核实事实、推断和待验证假设。正式试点由项目负责人授权。在[上海案头案例](skills/sanbao-china-home-eldercare/references/shanghai-example.md)中，研究对象是成年子女是否愿意购买「30 天家庭照护代办」。按演示数字，基准首单有 ¥119 贡献，但单人产能仍不足以覆盖固定成本，因此当前结论是先验证报价。

## 安装与调用

发布包在 [GitHub Releases](https://github.com/SanbaoAI/SanbaoHomeEldercare/releases)。两端沿用平台当前的模型和工具。需要核查现行政策或价格时，使用平台可用的联网工具或你提供的资料。

| 平台 | 下载及调用方法 |
| --- | --- |
| **豆包工作** | 下载 `sanbao-china-home-eldercare.zip`，从技能的本地导入入口上传，选择该技能后发送任务。 |
| **WorkBuddy 桌面版** | 下载同一个 Skill ZIP，在「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」导入，在新任务中选择该技能。 |
| **WorkBuddy Code** | 下载并解压 `SanbaoHomeEldercare-WorkBuddy.zip`，用 `codebuddy --plugin-dir /你的解压目录` 启动。可以请 WorkBuddy 调用 `sanbao-china-home-eldercare` 子代理，或直接输入 `/sanbao-home-eldercare:sanbao-china-home-eldercare` 使用 Skill。 |

[豆包官方 Skill 接入](https://open.doubao.com/document/doubao-developer-guide/skill-integration-guide) · [WorkBuddy 桌面上传技能](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy Code 插件](https://www.workbuddy.cn/docs/cli/plugins)

## 可以直接问

> 我们在苏州能接触一个社区服务站，手上还没有订单。参考日本、韩国、香港和新加坡的具体做法，选一项家属可能愿意付费的居家服务。比较当地替代方案，给出定价、获客入口、每单成本和为期六周的验证计划。最后告诉我现在该验证报价、做付费试点，还是暂缓，以及什么证据会改变你的判断。

> 我们已做了 20 单上门照护协调。我会提供脱敏的报价、订单、工时和退款记录。请算首单贡献和到期续买，检查该继续、改服务规格还是停掉，并指出最影响结论的一项缺失数据。

## 从源码构建

使用 Python 3.11 或更新版本，在仓库根目录运行以下命令。

```sh
python3 -m unittest discover -s tests -v
python3 scripts/build_packages.py
```

两个 ZIP 和 SHA-256 校验清单生成在 `dist/`。WorkBuddy Code 的插件入口是 [.codebuddy-plugin/plugin.json](.codebuddy-plugin/plugin.json)。

本项目源自 SanbaoFinancialServices，采用 Apache-2.0 许可。见 [NOTICE](NOTICE.md) 和 [LICENSE](LICENSE)。
