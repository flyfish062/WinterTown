# 冬日小镇 · 生活章节

> 今晚想做什么？种一畦菜、让水车转起来、给路口点盏灯，或记下一条回家的路。挑一件就能开工。明天回来，照自己的节奏接着做。

| 文稿编号 | 给玩家的入口 |
| --- | --- |
| G00 任务书首页 | 首页可直接打开任意生活章。也可关上书，从手边的材料做起。 |
| [L01 农田与餐桌](farming.md) | 先留种，再做一顿晚饭。碗放在桌边，晚到的人也有份。 |
| [L02 工业与运输](town.md#l02-工业与运输) | 用水车带动第一台机器，或先把材料送到需要它的地方。 |
| [L03 建筑与公共空间](town.md#l03-建筑与公共空间) | 从一段好走的路开始，让别人天黑也找得到门。 |
| [L04 生活魔法与出行](town.md#l04-生活魔法与出行) | 标个回家点，修好常用工具，把每天走的路走顺。 |

G00 和各章编号用于文稿。共用索引另含 A01 永恒星光、A02 天境：重置、A03 Animyth: Souls of Myth、A04 暮色森林：终焉、A05 Shattered Realms (RPG) 原包参考。生活章从各自入口独立展开，零首领、零跨章前置。任务书采用 FTB Quests 多线引导是本轮设计决定，应用内任务与实体 ID 待实现。三至五人错峰，Java 17、Minecraft 1.20.1、Forge 47.4.32，保持轻量，采用现有画面方案。

## 玩的是哪一版

| 口径 | 0.1 主线 `b7c9a36` | 0.2 试玩 `60d88b1` |
| --- | --- | --- |
| 锁表 | 38 项，客户端 32、服务端 31；已有农夫乐事、机械动力、铁路、抽屉、家具、饰品和传送碑。[主线模组表](../../../MODS.md) | 55 项，客户端 52、服务端 49；生活核心沿用，新增节气、地形、两种指南针等。[试玩锁表](https://github.com/zws520q/WinterTown/blob/60d88b1/versions.lock.json) |
| 季节 | 原版种植条件，使用农夫乐事作物；无节气日历。 | 节气 0.15.6.2。测试世界覆盖温带作物的季节参数，目标为全年可种、应季更快，保留光照、水分等生长条件。日历和雪景属于本列。[配置](https://github.com/zws520q/WinterTown/blob/60d88b1/server/config/eclipticseasons-common.toml) · [温和种植数据](https://github.com/zws520q/WinterTown/tree/60d88b1/server/WinterTest/datapacks/wintertown/data/eclipticseasons) |
| 配方与来源 | 两端锁农夫乐事 1.3.4。农夫乐事的锅、食材、盛宴沿用上游。JEI 在客户端查配方。 | 同一农夫乐事文件，仓库两个快照均无生活配方覆盖；JEI 改为双端条目。地形与结构组合会改变去哪找野生作物、村庄和现成石碑，遇到的地点以当前世界为准。[农夫乐事精确版](https://modrinth.com/mod/farmers-delight/version/SiIpcZzM) · [试玩模组表](https://github.com/zws520q/WinterTown/blob/60d88b1/MODS.md) |
| 现有引导 | 测试世界有 11 个原版进度节点。 | 测试世界有 17 个，新增日历、路标、探索等；14 个看背包、2 个看进入维度、1 个为起点。路标进度验证的是持有，通行要亲自试。[试玩进度](https://github.com/zws520q/WinterTown/tree/60d88b1/server/WinterTest/datapacks/wintertown/data/wintertown/advancements) |
| 交付来源 | 根目录的 mrpack 是 0.1.0 快照；开发客户端包从 Modrinth 锁表引用文件，加本地汉化资源。 | 试玩构建额外带白名单共享配置，包括节气配置。两版测试世界数据包均另随源码提供，自建单人档须核对数据包是否实际加载。[主线打包](../../../tools/pack.py) · [试玩打包](https://github.com/zws520q/WinterTown/blob/60d88b1/tools/pack.py) |

## 任务书与错峰约定

- 四章的短文案可以直接给玩家看。每章的确认提示均可跳过，完成生活目标靠世界中的结果。任务书确认用于自评，无消耗、无物品或经验奖励。现有原版进度与奖励沿用各自基线。
- 公共工程写在现场牌子上，注明地点、用途、开放取用范围和下一步。新玩家可以直接使用，提供材料的人只交自愿份额；烹饪、使用和旅行各由本人确认。公共节点可提供阅读提示；首轮生活章不给可借用物品、团队勾选或共享成果绑定个人奖励。如日后增加个人奖励，先在同队、退队重进及晚加入场景验证领取归属。[FTB 任务书与团队说明](https://github.com/FTBTeam/docs/blob/main/mod-docs/mods/suite/Quests/Player/Questbook/Navigating.md)
- [选型](addons.md)给出基线与试用门槛，[测试表](playtest.md)供下一轮验收。[#11 聚餐进度](https://github.com/zws520q/WinterTown/pull/11)是提案；本稿的分餐使用农夫乐事既有机制。
