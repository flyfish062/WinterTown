# FTB 分章导航

供组包者评审，基于 Forge 1.20.1 的 FTB Quests `v2001.4.18`。玩家用语见 [G00 首页](README.md)，共享与发放规则见 [版本与判定](FTB.md)。首轮只做入口、短提示和可选勾选。全书不设领奖、强制检测或章节解锁条件。

## 三组怎么排

- **首页**放在最上方，只含 G00 一章。章内有首次打开、可跳过教学、九张卡的索引、回镇和迟到提示。玩家每次都能从左侧章节列表手动回到 G00。
- **冒险**按 A01 至 A05 排文稿顺序。已开放章各放一个独立首站，第一屏写目的地、折返点和回程。待开放项在 G00 显示状态和备选，A05 只保留来源参考。
- **生活**按 L01 至 L04 排，每章首屏给一件镇内可做的小事。L01 优先做成首夜往返，其他章可先给短提示。玩家随时可从左侧选另一章。

`ChapterGroup` 持有一组章节，普通玩家列表还会过滤不可见或缺可见子项的章节。让 G00 和已开放章节各有可见入口，发布前用普通玩家身份检查。未开放条目用 G00 文字卡兜底，即便左侧分组暂未出现，玩家仍知道可以去哪。[ChapterGroup.java](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/ChapterGroup.java#L139-L184)

**G00 卡片怎么接。** 有可见首站时，从 G00 放 `QuestLink` 引用章里的原任务，章内可同样引用 G00 的回镇说明。链接继承原任务的可见性，目标缺失时链接也不可见。链接按钮沿用原任务，右键查看调用 `viewQuest(quest)`。左键打开链接时，详情显示原任务，选中的是链接所在章。玩家要浏览整章就点左侧对应章名。待开放卡直接说明当前状态和替代去处，无需创建占位任务。A01-01 等是文稿编号，制作时再配实体 ID。[QuestLink.java](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/QuestLink.java#L46-L68) · [QuestLinkButton.java](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/client/gui/quests/QuestLinkButton.java#L10-L26) · [QuestButton.java 第 216 行](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/client/gui/quests/QuestButton.java#L216) · [QuestScreen.java 打开逻辑](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/client/gui/quests/QuestScreen.java#L686-L706)

**自选记录。** 入口可设一个主动勾选，表示「这条提示我看过」，不作后续前置。同队共享该勾选。想把当前提示放到游戏界面上，可在任务详情点置顶。服务端按发起玩家切换其任务置顶，记在队伍数据内的个人记录中。任何队员的提交如果完成了整项任务，完成路径会移除该队已存的这项任务置顶，并通知在线成员。路线始终可从书里重读，地图上的镇口标记另留一份。[CheckmarkTask.java](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/task/CheckmarkTask.java#L22-L35) · [TogglePinnedMessage.java](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/net/TogglePinnedMessage.java#L35-L42) · [TeamData.java 个人置顶](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/TeamData.java#L822-L848) · [TeamData.java 完成后清理](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/TeamData.java#L702-L727)

## 九个入口怎么用

| 入口 | 建议首站 | 打开能看到什么 | 可选记录 | 怎么回家 |
|---|---|---|---|---|
| A01 永恒星光 | 开放后去已核验的传送门遗迹外侧 | 当前待开放。先认遗迹、守门人线索和折返点，石板留给后续 | 开放后可勾选已读，另记遗迹位置 | 初探从主世界沿来路回镇。当前选 L01 |
| A02 天境：重置 | 先到已确认的主世界天境门 | 部分现有线索。只有本体时显示「普通天境」，提示萤石和水，重置内容待开放 | 可勾选已读，另记两侧门。已加载数据包时也可按 L 看入境进度 | 两侧门及回路均核验后才进门，从原门回主世界再走回镇。否则留镇 |
| A03 Animyth: Souls of Myth | 开放后先找安全处读 Codex 开篇 | 当前待开放。给第一条地牢线索和今晚的折返点 | 开放后可勾选已读，记想去的第一站 | 第一趟可留镇读书。尚未开放时选 L01 |
| A04 暮色森林：终焉 | 开放后先认主世界入口和返程门 | 当前待开放。先读本体进度的首关提示。只启用本体时只给已验的本体路线 | 开放后可勾选已读，另记两侧门 | 探路即折返，从已核验的门回主世界。当前留镇 |
| A05 Shattered Realms (RPG) 原包参考 | 评审看原包说明。玩家从 G00 另选一章 | 仅参考原包的远征与回家交接，不建可玩的首站 | 无 | 回 G00 选 L01 等可走路线 |
| L01 农田与餐桌 | 镇边可使用的田或自家工作台 | 看一件今晚能做的事，公共田或厨房未建时仍可种植或备粮 | 可勾选已读，或留一句田在哪儿 | 到预留返程时间，沿来路回镇口 |
| L02 工业与运输 | 已确认的水车或镇边路段 | 看水车带动什么。没有设施时可认路或整理材料 | 可勾选已读，或记一个路标 | 顺原路步行回镇口 |
| L03 建筑与公共空间 | 镇口或已获准使用的公用仓库 | 看公共空间范围和现有留言。暂无工程就认落脚点 | 可勾选已读，或留一句已确认的施工点 | 沿镇内路标回镇口，材料按约定存放 |
| L04 生活魔法与出行 | 镇口地图点，有条件再看已启用的石碑 | 看步行回路与石碑适用条件，缺站点时仍能步行 | 可勾选已读，另存镇口标记 | 从已确认的站点或来路返回，跨维度先找原门 |

## 从卡片走到回镇

**A01-01 · 第一次认遗迹。** 当前 G00 只写「待开放」，玩家看完直接选 L01。开放验收后，G00 的 A01 链接打开「认传送门遗迹」原任务详情，玩家读到遗迹外侧就可折返，以及需要预留返程时间。要继续阅读冒险章，就从左侧点 A01。出门前记镇口维度与地图点，愿意的话置顶首站提示，勾选可留到回镇再做。到遗迹外看一眼守门人线索，若找不到遗迹或已经到折返时间，就沿来路回镇。回到镇口仍可从 G00 换章。第一趟无需进门或开战。

**L01-01 · 镇边找一块田。** G00 的 L01 链接打开「镇边找一块田」原任务详情，同一提示也能在左侧「生活 → L01」找到。玩家只有一小会儿，就记好镇口，走到可使用的田边种点作物。没有公共田便用自己的工作台备粮。回镇后可勾选已读，也可留一句田的位置给晚到的同伴，然后下线或另选一章。

**同队置顶丢了怎么找。** 乙置顶 L01-01 后，同队甲提交勾选，整项完成时乙的置顶可被清掉。乙打开任务书，从「首页 → G00 → L01」重开原任务，或从「生活 → L01」直接找回同一条。即使勾选已亮，乙仍可从镇口按自己的计划出发和折返。待测时分别让乙在线和离线，核对置顶显示及重连后能否从两处重读。
