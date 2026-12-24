# 冬日小镇 · WinterTown

[![Pack checks](https://github.com/zws520q/WinterTown/actions/workflows/check.yml/badge.svg)](https://github.com/zws520q/WinterTown/actions/workflows/check.yml)

给 3～5 个朋友一起玩的 Minecraft Java 长期生存整合包。有人守着河畔工厂做面包，有人修铁路、装饰小镇，有人跨进天境找宝藏。日常建设不受战斗等级限制，进度任务可以自由选做。

**0.1.0 本机试验版**　Minecraft 1.20.1 · Forge 47.4.32 · Java 17 · PCL2。服务端已完成本机启动、空服暂停与备份恢复测试。当前没有可供大家直接加入的公网服。永久主世界会在地形和账号方案验证后另行建立。

## 第一次来

| 你想做什么 | 直接从这里开始 |
|---|---|
| 只想试玩 | 打开 [0.1.0 整合包](WinterTown-0.1.0.mrpack) 并下载原始文件，用 PCL2 导入全新隔离实例。安装需要联网。|
| 帮忙测试 | [领一项新手任务](https://github.com/zws520q/WinterTown/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)，按验收清单反馈即可。 |
| 改翻译、任务或玩法 | 看 [贡献指南](CONTRIBUTING.md)，在 [Issues](https://github.com/zws520q/WinterTown/issues) 留言认领，从 main 开分支，通过 PR 合入。 |
| 搭开发服或生成最新版 | [开发环境与联调](docs/SETUP.md) 包含安装、验证、备份和回退步骤。 |
| 遇到问题 | [提交反馈](https://github.com/zws520q/WinterTown/issues/new/choose)，带上版本和复现步骤，先给截图和日志脱敏。 |

## 现有玩法

| 路线 | 第一件事 | 合作目标 |
|---|---|---|
| 小镇食堂 | 用 JEI 查铁刀和厨锅的配方 | 给队友准备探险口粮 |
| 河畔工厂 | 按住 W 看机械动力演示，做出传动杆和水车 | 试着接入搅拌器，规划面包房与货运铁路 |
| 镇中心 | 做切石机，给仓库挂展示框 | 铺路、装修并划分仓储区 |
| 异界旅行 | 带上指南针并标记家园 | 探索遗迹，进入天境带回天根原木 |

本机开发服的 WinterTest 世界带有 11 个中文进度节点。单人新档需要[单独加入数据包](docs/SETUP.md)。当前锁定 38 个不同的外部模组，其中双端 25 个、客户端独有 7 个、服务端独有 6 个。仓库保留下载清单与自制资源，游戏库、模组 JAR、存档、账号和个人配置均留在各自电脑。

## 版本与计划

| 阶段 | 工作与验收 |
|---|---|
| [0.1 联调与新人上手](https://github.com/zws520q/WinterTown/milestone/1) | 验证 PCL2 进服、暂停唤醒、两人拾取和第一晚任务。 |
| [0.2 地形、生态与探险](https://github.com/zws520q/WinterTown/milestone/2) | 临时新档比较地形，评估轻四季和第二个冒险维度。 |
| 0.3～0.5 玩法扩展 | RPG 和生活职业、经济与居民、建筑交通与数字仓储。 |
| 0.6～0.8 联机与优化 | 分类共享、混合认证、启动更新、汉化与画质、多人性能及异地恢复。 |
| 1.0 长期开服 | 按 3～5 人晚高峰实测选国内节点，验证离线暂停、自动恢复、数据迁移和长期成本后再开永久档。 |

## 维护入口

- [32 项设计约定](DESIGN.md) · [模组与版本来源](MODS.md) · [机器可读版本锁](versions.lock.json)
- [本机实测](TESTS.md) · [变更记录](CHANGES.md) · [所有里程碑](https://github.com/zws520q/WinterTown/milestones)
- [中文资源](client/resourcepacks/WinterTown-ZH/) · [服务器进度数据包](server/WinterTest/datapacks/wintertown/) · [构建与检查脚本](tools/)

请在独立测试档开发。Git 不会备份建筑、背包与玩家数据。版本升级和世界刷新前先备份，再在副本上验证。
