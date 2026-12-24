# 冬日小镇 · 五线冒险指南

**第一次只推荐 [A01 永恒星光](A01.md)。** 先在独立测试世界试到星光傀儡。第一晚找门，第二晚让后来者试着独立挑战守门人，再一起关掉供能方块。最值得验证的是两个人能否各自领奖、下一队能否在原地再战。它有[个人结算逻辑][echest]和[重生计时][espawn]，只添一个冒险维度。若没选用这个模组，直接看所在世界有的章节。

## G00 任务书首页 · 冒险分栏草案

五章并列，编号只供文稿索引，和 SNBT 实体 ID 无关。每章前半给玩家，末尾有组包核验附表。带出处的是公开文档或源码中的机制，路线顺序、回镇建议和「拟填提示」是本稿安排。「待核」表示不能据此承诺。G00 首页负责选路，本册给出各章走法。未启用的候选最多保留简介，不显示可接取的目标，也不让玩家去找不存在的入口。A02 只有天境本体时走普通天境，A05 只供策划参考。下列提示尚未写入 FTB Quests。

| 独立章节 | 今晚先做什么 | 回镇后为什么还想去 |
|---|---|---|
| [A01 永恒星光](A01.md) | 先找菱形残门，跟守门人谈谈。 | 炼好傀儡钢，换巨剑进花园。 |
| [A02 天境：重置](A02.md) | 带镐上岛，先认清青铜房的规则。 | 试好空中冲刺，再夜探浮城。仅本体另有走法。 |
| [A03 Animyth: Souls of Myth](A03.md) | 翻开 Codex，保住第一袋灵魂。 | 换武器试另一个元素，看看书里还会多出什么。 |
| [A04 暮色森林：终焉](A04.md) | 画好地图，去庭院练盾。 | 每晚探一条岔路，把城堡笔记带回来一起读。 |
| [A05 Shattered Realms (RPG)](A05.md) | 原包从选职业起步。 | 每幕回祭坛查看下一站。只供参考，不在小镇发任务。 |

迷路时先看本章最近一个小标题，核对自己的进度、物品和现场。失败就带备用装备回上个标点。迟到者可以共用路标，亲战资格要另查。公共地点被清空时，先标明现状，别拆门、清场或重置地图。留在镇里做饭、造房、开工都不需要冒险首通。共用索引保留 L01 农田与餐桌、L02 工业与运输、L03 建筑与公共空间、L04 生活魔法与出行。

## 给组包者 · 哪些已经在仓库里

按 Java 17、MC 1.20.1、Forge 47.4.32 和 3～5 人错峰评审。以下是两个提交的记录，未据此推断任何人的安装状态。

| 快照 | 版本锁与进度 | 客户端包边界 |
|---|---|---|
| [主线 b7c9a36][mainlock] · 0.1.0 | 38 项，客户端 32、服务端 31。[11 个进度][mainadv]含天境，未纳入深暗之园。 | [打包逻辑][mainbuild]生成客户端索引，覆盖文件限小镇语言包。根目录首版快照不随分支自动更新。 |
| [试玩 60d88b1][lock] · 0.2.0-dev | 55 项，客户端 52、服务端 49。[17 个进度][adv]中，14 个看背包，2 个看入界，1 个起始节点。[带回扼塞锭](https://github.com/zws520q/WinterTown/blob/60d88b1f003dda9ed1ae3a857d089481087d835e/server/WinterTest/datapacks/wintertown/data/wintertown/advancements/undergarden_relic.json)看背包，不证明本人探过异界。 | [打包逻辑][build]另带六份共享配置，含天境和 Lootr。未见通用任务目录收录。 |

两版都没有锁入 FTB Quests。测试世界数据包不随这些客户端覆盖文件自动进新单人档。[云上的初遇][sky]看进入维度，不能当作地牢通关。两版都按 Modrinth 项目和文件 ID 校验下载地址、大小、SHA-1 与 SHA-512。仅有 CurseForge 文件页或百科记录时，先核同版来源、运行端、依赖与授权，不能直接塞进锁表或转存文件。任务框架及其前置、服务端任务分发和客户端中文显示另验。

## 维度只留两到三个

按[设计约定](../../../DESIGN.md)控制规模。这里保守地把独立战场维度也计入，普通地牢不另算。各行都是独立备选，换位只在新测试方案中讨论。

| 单独评估 | 按 0.2 的天境和深暗之园两席起算 |
|---|---|
| A01 | 两席保留，加星光共三席。从主线起算则共两席。 |
| A02 | 只用本体不增。完整重置加[烈阳战场][solar]与[苍月镜海][lunar]，须让出深暗之园位置。 |
| A03 | [两个新维度][animv]需要让出一席，保留天境时先作参考。 |
| A04 | 仅暮色本体可占第三席。连同终焉的[「入口」][tfemap]要让出一席。 |
| A05 | 零新增，仅借鉴回访写法。 |

## 每章都要过的错峰测试

以下均待实测。先在独立新档和旧档副本比较，遇到异常由维护者恢复同一批世界、玩家数据和配置备份。永久主世界不刷新。

1. **先后进场**　甲单人先走，乙隔晚加入，丙只在家生产。记下谁看到提示、谁能开战、谁的家园或时钟受影响。再组队和退队各看一次，任务共享不能替代亲战证据。
2. **分别领奖**　比较有效命中、支援、旁观、掉线和死亡。分别记录个人进度、任务领奖、普通箱、专箱和地面掉落。甲乙各开同一个普通箱，再测重启复领。[Lootr 配置][lootr]不能保证首领私有结算。未证个人资格前，拟用提示页，不绑唯一奖励。
3. **回到原址**　全员离线后重进，查首领、机关和返程点。区分同室重战、另找新址和只能换档。若乙只能无限向外找新地牢，或丙被强制推进，暂不进长期档。
4. **人多时复验**　扩到五人，分头跑新区块，同时让镇里机器工作。记录客户端帧时、服务端 MSPT、内存、网络和存档增量，对照原基线，再决定是否保留。

本稿只做文档和静态核对。没有安装、启动、联机或修改包体。

[echest]: https://github.com/Estiiee/eternal-starlight/blob/7a51c9ad68471094b6a249046cf0d023e2b7006f/src/main/java/cn/leolezury/eternalstarlight/common/entity/living/boss/ESBoss.java#L332-L370
[espawn]: https://github.com/Estiiee/eternal-starlight/blob/7a51c9ad68471094b6a249046cf0d023e2b7006f/src/main/java/cn/leolezury/eternalstarlight/common/block/entity/spawner/BossSpawnerBlockEntity.java#L41-L104
[mainlock]: https://github.com/zws520q/WinterTown/blob/b7c9a36f5cc9ace6605e784a22decf09eeb4503c/versions.lock.json
[mainadv]: https://github.com/zws520q/WinterTown/tree/b7c9a36f5cc9ace6605e784a22decf09eeb4503c/server/WinterTest/datapacks/wintertown/data/wintertown/advancements
[mainbuild]: https://github.com/zws520q/WinterTown/blob/b7c9a36f5cc9ace6605e784a22decf09eeb4503c/tools/pack.py
[lock]: https://github.com/zws520q/WinterTown/blob/60d88b1f003dda9ed1ae3a857d089481087d835e/versions.lock.json
[adv]: https://github.com/zws520q/WinterTown/tree/60d88b1f003dda9ed1ae3a857d089481087d835e/server/WinterTest/datapacks/wintertown/data/wintertown/advancements
[build]: https://github.com/zws520q/WinterTown/blob/60d88b1f003dda9ed1ae3a857d089481087d835e/tools/pack.py
[sky]: https://github.com/zws520q/WinterTown/blob/60d88b1f003dda9ed1ae3a857d089481087d835e/server/WinterTest/datapacks/wintertown/data/wintertown/advancements/sky.json
[solar]: https://raw.githubusercontent.com/lingmu0/Aether-Reforged/e229534ac1bf65eb9cd3101a1ab0736b2d18723d/src/main/resources/data/aether_reforged/dimension/solar_sanctum.json
[lunar]: https://raw.githubusercontent.com/lingmu0/Aether-Reforged/e229534ac1bf65eb9cd3101a1ab0736b2d18723d/src/main/resources/data/aether_reforged/dimension/lunar_expanse.json
[animv]: https://www.curseforge.com/minecraft/mc-mods/animyth-souls-of-myth/files/10154460
[tfemap]: https://www.mcmod.cn/item/1057928.html
[lootr]: https://github.com/zws520q/WinterTown/blob/60d88b1f003dda9ed1ae3a857d089481087d835e/server/config/lootr-common.toml
