# FTB 版本证据与判定规则

## 最小首选

以 `b7c9a36` 为本分支评审基线，另看 `60d88b1` 的试玩差异。未来在隔离副本用 **FTB Quests 2001.4.18 + FTB Library 2001.2.9 + FTB Teams 2001.3.2**，复用两套基线都有的 **Architectury API 9.2.14 Forge**。第一轮只有 G00 首页、九张卡的索引状态、L01 镇边短线，以及验证通行后可用的普通天境提示。采用普通文本提示和可选勾选，默认留在自己的个人队伍里，同游无需组 FTB 队。不加额外内容模组或光影，不给任务奖励，不做首通门槛或连锁解锁。许可、分发或加载验收缺一项，就使用 [G00 文案](README.md)、原版进度和镇口公告。

## 依赖闭包与运行端

下表是对 Minecraft Java 1.20.1、Forge 47.4.32、Java 17 的静态选版。FTB 发布页的项目横幅可能显示 NeoForge，以具体文件的 Forge 标签和版本为准。专服和联机客户端都需要同一套；单人实例同时运行客户端与内置服务端，只放一份。版本区间通过是资料结论，实际进服与旧档回读仍待测。

| 精确选版 | 运行端与必需边 | 版本证据 |
|---|---|---|
| **FTB Quests 2001.4.18** | 双端。Architectury ≥ 9.0.8，Library ≥ 2001.2.1，Teams ≥ 2001.1.4。作者 Maven 构建依赖分别用 9.1.12、2001.2.9、2001.3.0，和运行下限分开看。 | [CurseForge 289412 / 7608804](https://www.curseforge.com/minecraft/mc-mods/ftb-quests-forge/files/7608804) · [同版 Forge 声明](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/forge/src/main/resources/META-INF/mods.toml) · [作者 POM](https://maven.ftb.dev/releases/dev/ftb/mods/ftb-quests-forge/2001.4.18/ftb-quests-forge-2001.4.18.pom) |
| **FTB Library 2001.2.9** | 双端。Forge ≥ 47.0.1、Architectury ≥ 9.0.8；装了 Quests 时，声明的可选回边要求 Quests ≥ 2001.4.8。 | [CurseForge 404465 / 6164053](https://www.curseforge.com/minecraft/mc-mods/ftb-library-forge/files/6164053) · [Forge 声明](https://github.com/FTBTeam/FTB-Library/blob/v2001.2.9/forge/src/main/resources/META-INF/mods.toml) · [属性展开值](https://github.com/FTBTeam/FTB-Library/blob/v2001.2.9/gradle.properties) |
| **FTB Teams 2001.3.2** | 双端。Forge ≥ 47.1.47、Architectury ≥ 9.1.12、Library ≥ 2001.2.0。选择有对应正式文件和源码标签的 3.2，组合仍需实测。 | [CurseForge 404468 / 7499810](https://www.curseforge.com/minecraft/mc-mods/ftb-teams-forge/files/7499810) · [Forge 声明](https://github.com/FTBTeam/FTB-Teams/blob/v2001.3.2/forge/src/main/resources/META-INF/mods.toml) · [属性展开值](https://github.com/FTBTeam/FTB-Teams/blob/v2001.3.2/gradle.properties) |
| **Architectury API 9.2.14+forge** | 双端；作者版本元数据的依赖列表为空。两套 WinterTown 锁表均为此版本。 | [Modrinth 项目 lhGA9TYQ / 版本 1MKTLiiG](https://modrinth.com/mod/architectury-api/version/1MKTLiiG) · [官方 API 元数据](https://api.modrinth.com/v2/version/1MKTLiiG) · [CurseForge 419699 / 5137938](https://www.curseforge.com/minecraft/mc-mods/architectury-api/files/5137938) · [主线锁](../../../versions.lock.json) |

**可选项。** 同版 Forge 声明把 Item Filters ≥ `2001.1.0-build.55` 标为可选，发布配置把 FTB XMod Compat 标为可选。阶段任务要有实际的阶段提供方；JEI/REI 配方跳转、权限与阶段对接按选用的适配器另查。FTB Filter System、FTB Chunks、KubeJS、Open Quests/API 及其展示适配也不属于上述必需闭包。首轮不用这些扩展任务或过滤器；别把第三方适配器的前置算进裸 Quests。[Forge 发布配置](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/forge/build.gradle) · [阶段任务及 XMod 钩子](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/task/StageTask.java) · [Library Forge 构建](https://github.com/FTBTeam/FTB-Library/blob/v2001.2.9/forge/build.gradle)

## 分发、汉化和内容来源

Architectury API 的版本页标注 LGPL-3.0-only，继续通过现有锁表引用作者文件。FTB 三件套按各自的发行许可处理。[Architectury 9.2.14](https://modrinth.com/mod/architectury-api/version/1MKTLiiG)

- **发行。** 三个 FTB 文件的项目许可为 ARR。FTB 明示可随 CurseForge 平台分发的整合包使用，其他渠道分发需明确授权。获准做发行时用 CurseForge 清单引用上述项目和文件 ID，自有配置按平台规则交付。Git、网盘、Modrinth `.mrpack` 和私服压缩包均不能当作转发 FTB 文件的许可；后续隔离验证可由各参与者从官方文件页取得。现有 `.mrpack` 构建只接受锁表中的 Modrinth CDN 路径，FTB 方案需要单独获准的发行方式。[FTB 许可](https://feed-the-beast.com/raw/docs/mod-license) · [CurseForge 导出规范](https://support.curseforge.com/support/solutions/articles/9000197908) · [主线打包校验](../../../tools/pack.py#L35-L57)
- **简中。** 同版自带 `zh_cn.json` 界面语言，键位名是「打开任务」，默认未绑定。WinterTown 自有任务文案首轮直接拟用简中字段，语言修补如有需要由自写资源包提供对应键，保留占位符并验界面。旧版还支持在文案中引用原版语言键，不套用新版分离式 `lang/*.snbt` 教程。第三方译稿、图标和原包章节需各自有复用授权，FTB 原文件与原包素材走原发布渠道。[同版中文界面](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/resources/assets/ftbquests/lang/zh_cn.json) · [同版按键注册](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/client/FTBQuestsClient.java) · [维护者说明旧版语言键](https://github.com/FTBTeam/FTB-Mods-Issues/issues/1597)
- **章节。** FTB 提供展示、存档、判定与同步，空内容就显示空书。九张卡是 WinterTown 拟写入口。现有模组内指南可提供下一步，例如 Animyth 的 Codex。Open Quests 社区包是独立的内容来源，有自己的格式和许可；Shattered Realms (RPG) 的任务随原包。首轮用自写入口短文。日后游戏端的任务定义由运行世界的一侧从 `config/ftbquests/quests` 加载，队伍进度在世界内保存，发布时仅交付批准的定义，供专服同步并供单人实例本地读取。[官方空书说明](https://docs.feed-the-beast.com/mod-docs/mods/suite/Quests/Player/Questbook/Opening/) · [加载与同步](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/ServerQuestFile.java) · [Open Quests 社区包 0.1.8](https://modrinth.com/mod/open-quests/version/GM3srjZo) · [内容许可](https://tangled.org/codexarchonic.nekoweb.org/OpenQuests/blob/main/LICENSE) · [Shattered Realms (RPG)](https://www.curseforge.com/minecraft/modpacks/shattered-realmsrpg)

## 2001.4.18 能判定什么

同版原生注册项为物品、Custom（外部提交进度用）、经验、维度、统计、击杀、位置、勾选、原版进度、观察、群系、结构、阶段和流体。按具体类型判定；没有单独的建成、贡献或参战身份验证。注册阶段任务也不表示已具备阶段来源。[任务注册表](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/task/TaskTypes.java)

| 证据 | 该版本可核实的行为 | 小镇首轮规则 |
|---|---|---|
| 勾选、物品、经验和统计 | 勾选由玩家主动提交。普通持有型物品可因背包改变完成，物品另有消耗、仅制作和 NBT 选项。统计和经验读取各自数值。[勾选](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/task/CheckmarkTask.java) · [物品](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/task/ItemTask.java) | 勾选只作阅读标记。赠物允许作补给，持有只代表物资在手。机器运作、聚餐、工程交付由参与者现场确认。 |
| 维度、位置、群系、结构、观察与进度 | 类型可记录特定条件出现。原版进度任务读取触发玩家的指定原版进度或 criterion，目标缺失就无法提交，然后完成写入 FTB 队伍数据。[原版进度任务](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/task/AdvancementTask.java#L109-L129) · [提交事件](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/FTBQuestsEventHandler.java) | 只将经过验证的触发当作提示。入境不代表安全回镇；普通天境可提示在 L 查 `wintertown:sky`。没有数据包时也应能完成通行。 |
| 击杀、首通与旁观 | 击杀由伤害来源关联的玩家触发并写入他的队伍数据，可证明符合该事件的击杀。队伍勾选不能推出每人实际参与、辅助计入或世界首领能否重打。[死亡事件](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/FTBQuestsEventHandler.java#L123-L143) · [击杀类型](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/task/KillTask.java) | 首通以经过验证的原模组个人记录为依据；没有可靠个人证据就人工确认并保留为提示，不发自动首通奖。旁观与辅助分开测试。 |

## 错峰、队伍与补领奖励

| 场景 | 2001.4.18 源码结论 | 小镇首轮规则 |
|---|---|---|
| 队内共享、队外独立 | 任务进度和完成度按 `TeamData` 存；个人队有自己的数据，普通队的成员同用队数据。一人触发，旁观或离线队友也可能在看到书时已完成。独立队伍仍共享现实场地与首领状态。[队伍数据](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/TeamData.java#L545-L597) · [登录同步](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/ServerQuestFile.java#L167-L196) | 自己逛或一起玩都可以。卡片和回镇指引始终可读。同队只适合共享引导里程碑。 |
| 个人奖、团队奖与补领 | 奖励有独立的团队开关。个人奖在队数据中按玩家 UUID 与奖励 ID 记，团队奖用队内公共键。一项已完成时，尚未领的成员可手动领取其可用的个人奖，包括后来重连的成员。同队未参加的人也可能可领。自动模式会检查在线成员及登录时的已完成项，团队奖可走发给提交者的路径。[领奖键](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/util/QuestKey.java) · [手动受理](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/net/ClaimRewardMessage.java#L40-L52) · [自动领取](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/TeamData.java#L599-L655) | 默认无奖励。日后若有补领，限已验收的一次性手动奖。个人发放和个人首通分别判定。回镇与下一章不依赖领取。 |
| 重复与冷却 | 同一领取键存在时拒绝再次发放。可重复任务在有成员领完该轮所需奖励时走进度重置，配置了冷却才阻止立刻再做。该版发布说明确认首位领取触发队伍冷却；一次领取并不保证替离线队友预留上一轮。[同版发布说明](https://www.curseforge.com/minecraft/mc-mods/ftb-quests-forge/files/7608804) · [领取与计时](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/TeamData.java#L246-L305) · [重复判定](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/Quest.java) | 禁用重复任务。首领重战取决于原模组的世界状态，不能靠 FTB 冷却或重置任务恢复。 |
| 建队、加入、离开 | 建队时拷贝创建者的个人队数据；加入已有队时合并个人进度和领奖记录。离开回原个人队数据，并尝试拷回按该个人队 ID 匹配的已领奖项；团队共同领奖键不在这条复制路径。普通离队恢复、换队、重入及未领项需要分别验收。[队伍切换事件](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/ServerQuestFile.java#L199-L243) · [合并实现](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/TeamData.java#L754-L782) | 不让玩家靠退队找回首通或补领奖励。首轮无切队收益；玩家可回 G00 重读。后续出现争议，先核对实际身份、队伍及领取记录，再处理个人资格。 |

新建书的奖励设置默认按个人、关闭自动领取。以后如加手动奖励，使用可见章节并明确配置。该版对「始终不可见」章节有覆盖规则，会把继承默认或手动关闭的奖励改成自动领取。[默认值](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/BaseQuestFile.java) · [隐藏章节奖励逻辑](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/reward/Reward.java#L204-L217)

## 与原有小镇进度衔接

| 基线 | 当前锁表与原版进度 | 打包边界 |
|---|---|---|
| **主线 `b7c9a36` · 0.1.0** | 38 个模组，客户端 32、服务端 31。已有天境本体，`wintertown` 有 11 个节点，其中 9 个背包、1 个入境、1 个起始。10 个有奖节点只奖经验。无 FTB 项。[主线说明](../../../README.md) · [进度目录](../../../server/WinterTest/datapacks/wintertown/data/wintertown/advancements) | 根目录 `.mrpack` 是首版快照。该版本构建按 client 列表引用模组文件，只额外内置 WinterTown-ZH 的 JSON 和描述；小镇数据包随源码。[构建源码](../../../tools/pack.py#L95-L113) |
| **0.2 试玩 `60d88b1` · 0.2.0-dev** | 55 个模组，客户端 52、服务端 49。无 FTB 项。17 个小镇节点，其中 14 个背包、2 个入境、1 个起始。16 个有奖节点只奖经验。新增深暗之园、指南针和节气等试玩线索，卡片按启用版本提示。[试玩锁表](https://github.com/zws520q/WinterTown/blob/60d88b1f003dda9ed1ae3a857d089481087d835e/versions.lock.json) · [试玩进度目录](https://github.com/zws520q/WinterTown/tree/60d88b1f003dda9ed1ae3a857d089481087d835e/server/WinterTest/datapacks/wintertown/data/wintertown/advancements) | 同为 Modrinth CDN 清单，客户端另外带白名单配置。数据包仍在测试世界源目录，未打进新建世界。[试玩构建源码](https://github.com/zws520q/WinterTown/blob/60d88b1f003dda9ed1ae3a857d089481087d835e/tools/pack.py#L214-L229) |

两套都通过 L 访问加载到该世界的进度，Better Advancements 负责客户端界面增强。继续沿用现有 ID 和经验发放。首轮 FTB 只告诉玩家去哪看，不迁移进度、不重发经验。将来若要引用某项原版进度，则先检查它在目标世界存在，再验证旧玩家已有记录能否点亮队伍提示。缺目标时只显示文字或退回 G00，不保留无法提交的必做任务。[进度安装与入口](../../../docs/SETUP.md)
