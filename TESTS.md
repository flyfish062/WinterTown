# 0.1.0 · 本机联调记录

最新的 [0.3.0-alpha 本机联调记录](#alpha03) 在本文末尾。

2026-12-24 · Windows · Java 17.0.10 · Minecraft 1.20.1 · Forge 47.4.32。以下为本机日志摘录，均未接入真实玩家。

## 交付文件

- client 共 32 个外部 JAR，文件大小、SHA-512、ZIP 完整性以及平台标出的必需依赖均已检查。
- server 共 31 个外部 JAR，文件大小、SHA-512、ZIP 完整性以及平台标出的必需依赖均已检查。
- WinterTown-0.1.0.mrpack 的 SHA-256 为 `79d4d2f84aba7c539f34279ade61b0f778d3d9c5e84f7d55a9c4e6b06d259a9d`。
- WinterTest-backup.zip 的 SHA-256 为 `38903b06dd29b5c054f8804b5ac5cbe0ca697da11c5b3aa479975addd8c0d3bd`。

## 运行结果

使用交付目录的 Start-Local.cmd 启动，限制主机为 127.0.0.1，Java 堆上限 2350 MiB，视距 6，模拟距离 5。每轮在正常运行和进入暂停后各发一次服务器列表查询，均收到带 WinterTown 标识的响应。两轮进程均以退出码 0 结束。

恢复测试将备份内 82 个文件解压到另一目录，启动前逐字节比对，再配套相同的服务端模组与依赖运行。备份不含游戏本体、运行库、模组文件及本机协议确认。

### 新测试档

```text
[16:30:52] [Server thread/INFO] [minecraft/DedicatedServer]: Starting Minecraft server on 127.0.0.1:25585
[16:31:07] [Server thread/INFO] [minecraft/DedicatedServer]: Done (14.998s)! For help, type "help"
[16:31:07] [Server thread/WARN] [ModernFix/]: Dedicated server took 28.143 seconds to load
[16:31:08] [Server thread/INFO] [minecraft/MinecraftServer]: The time is 2
[16:31:08] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage: All dimensions are saved
[16:31:08] [Server thread/INFO] [minecraft/MinecraftServer]: Saved the game
[16:31:09] [Forge Version Check/WARN] [ne.mi.fm.VersionChecker/]: Failed to process update information
[16:31:18] [Forge Version Check/WARN] [ne.mi.fm.VersionChecker/]: Failed to process update information
[16:31:22] [Server thread/INFO] [minecraft/MinecraftServer]: Server empty for 15 seconds, pausing
[16:31:30] [Server thread/INFO] [minecraft/MinecraftServer]: The time is 299
[16:31:40] [Server thread/INFO] [minecraft/MinecraftServer]: The time is 299
[16:31:43] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage: All dimensions are saved
```

### 备份恢复

```text
[16:32:54] [Server thread/INFO] [minecraft/DedicatedServer]: Starting Minecraft server on 127.0.0.1:25585
[16:32:56] [Server thread/INFO] [minecraft/DedicatedServer]: Done (1.477s)! For help, type "help"
[16:32:56] [Server thread/WARN] [ModernFix/]: Dedicated server took 16.187 seconds to load
[16:32:57] [Server thread/INFO] [minecraft/MinecraftServer]: The time is 319
[16:32:57] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage: All dimensions are saved
[16:32:57] [Server thread/INFO] [minecraft/MinecraftServer]: Saved the game
[16:33:09] [Forge Version Check/WARN] [ne.mi.fm.VersionChecker/]: Failed to process update information
[16:33:11] [Server thread/INFO] [minecraft/MinecraftServer]: Server empty for 15 seconds, pausing
[16:33:19] [Server thread/INFO] [minecraft/MinecraftServer]: The time is 598
[16:33:25] [Forge Version Check/WARN] [ne.mi.fm.VersionChecker/]: Failed to process update information
[16:33:29] [Server thread/INFO] [minecraft/MinecraftServer]: The time is 598
[16:33:32] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage: All dimensions are saved
```

Forge 检查外部版本更新时出现超时或连接重置，未阻断启动。首次生成配置时有默认值修正提示。测试只证明空服模拟停止、服务器列表可查询、备份可读和关服保存。未测真人回服唤醒、物品与进度恢复、任务奖励逐项触发、PCL2 图形界面导入、客户端渲染、联机握手、多人开荒负载或国内线路。

## 2026-12-24 · 协作环境检查

- 从 GitHub 克隆空白开发环境，加入本轮安装脚本并运行。31 个服务器模组按锁文件从网络下载并通过校验。Forge 安装成功，安装步骤未创建或接受 EULA。首次启动按预期在 eula=false 退出，重复运行准备脚本通过。
- 在已同意协议的本机还原副本测试新版启动脚本。日志出现 127.0.0.1:25585、Done 与 All dimensions are saved，退出码为 0。没有开放公网端口。
- 用同一版本锁重新构建开发包。客户端索引内的 32 个文件条目与 0.1.0 快照相同，中文资源内容按统一换行比对相同。开发版号及打包元数据有区别。
- 五个回归测试覆盖重复模组、依赖缺失、路径和下载来源、JSON 重复键及进度循环。仓库内 22 个相对文档链接均能定位到受版本控制的文件或目录。
- 自动构建不运行 Minecraft，也不覆盖上述真人测试。后续实测请关联对应 [GitHub 任务](https://github.com/zws520q/WinterTown/issues)。

## 2026-12-24 · 0.2.0 地形、四季与综合冒险本机实测

环境：Windows 11（16 GB 内存，16 逻辑核心） · Java 17.0.10 · Python 3.14.3 · Minecraft 1.20.1 · Forge 47.4.32 · 服务端参数 `-Xms512M -Xmx2350M -XX:ActiveProcessorCount=4` · 视距 6 · 模拟距离 5 · 仅绑定回环地址，未接入真实玩家。

### 状态分级总览

| 项目 | 当前状态 |
|---|---|
| 17 个新增模组选型与依赖/冲突调研 | 已调研、已下载、已集成 |
| 55 个模组（52 客户端 / 49 服务端）版本锁与 SHA-512 校验 | 已通过静态检查与本机双端同步 |
| `dist/WinterTown-0.2.0-dev.mrpack` 构建（SHA-256: `FB4B1FA19154FD74A194B3AC5643F3559280660605F007F243104C64DE6CD450`） | 已通过静态检查与 ZIP 完整性校验 |
| 12 项自动化回归测试（版本锁、MODS.md 同步、配置不变量、轻四季规则、翻译、进度、文档链接、mrpack） | 已通过（12/12） |
| 同种子三组对比基准、0.2.0 终版冷启动、热重启、空服暂停冻结节气、0.1.0 备份副本回读 | 已通过服务端启动测试（退出码 0、0 报错、0 Mixin 冲突） |
| PCL2 图形界面导入、客户端渲染帧率、地图/生物群系中文界面排版 | 待真人验收 |
| 真人进服唤醒空服、双人 Lootr 拾取、农夫乐事作物实机应季生长体感、天境与深暗之园传送门往返与死亡重生 | 待真人验收 |
| 3～5 人分散跑图与晚高峰真实联机压测 | 待真人验收 |

### 1. 同种子主世界地形与性能对比（关联 Issue #6）

统一使用种子 `20261224`、中心 `(0, 0)`、Chunky 预生成半径 `256`（1,089 区块），在独立隔离目录执行：

| 方案 | 服务端模组数 | 启动耗时 | 主世界预生成耗时 | 主世界区块体积 | TPS (5s/10s/1m) | 10s MSPT (min/med/95%/max) | 堆内存占用 | 日志报错 |
|---|---|---|---|---|---|---|---|---|
| 基线 A（0.1.0 原版地形） | 32 | 27.18s | 8s (~115 cps) | 18.59 MB | 20.0 / 20.0 / 20.0 | 2.2 / 5.6 / 31.0 / 64.7 ms | 954.8 MB / 2.3 GB | 0 |
| 候选 B（Terralith 2.5.4 + 性能优化） | 36 | 35.30s | 13s (~75 cps) | 21.36 MB | 20.0 / 20.0 / 20.0 | 1.8 / 4.2 / 13.7 / 31.4 ms | 1.0 GB / 2.3 GB | 0 |
| 候选 C（完整 0.2.0：Terralith + Tectonic + 节气 + 深暗之园 + 遗迹 + 优化） | 49 | 41.61s | 16s (~65 cps) | 20.17 MB | 20.0 / 20.0 / 20.0 | 1.8 / 3.1 / 12.9 / 22.4 ms | 1.5 GB / 2.3 GB | 0 |

结论：采用 **Terralith 2.5.4 + Tectonic 3.0.17（配 Lithostitched 1.4.12）+ Noisium 2.3.0 + Radium 0.12.4 + Alternate Current 1.7.0**。调优 `tectonic.json`（`flat_terrain_skew = 0.22`、`vertical_scale = 1.1`、`max_y = 320`）后，同种子终版复测中在出生点 2 km 内同时可定位 `minecraft:plains`（774 格，Y=73）、`terralith:lavender_valley`（363 格）、`terralith:sakura_valley`（470 格）、`terralith:blooming_valley`（1286 格）与 `terralith:highlands`（1969 格），兼顾壮丽山河与城镇/铁路/机场建设用地。因为 Terralith/Tectonic 仅使用原版方块，不引入额外方块 ID 污染；但移除或切换地形模组会在新旧区块交界处产生地形断层，因此正式永久档应在实机选定种子后再开荒。

### 2. 0.2.0 终版冷启动、维度生成、轻四季暂停与重读验证（关联 Issue #7、#8）

使用最终全部 7 份受管配置（含 `config/lithium.properties`）及 0.2.0 `wintertown` 数据包（17 个进度节点 + 15 套节气轻四季增产文件），在独立新档 `TestV02` 执行冷启动与热重启验证，另在独立副本目录解压 `WinterTest-backup.zip` 验证 0.1.0 旧档回读：

- **冷启动（`TestV02`，种子 `20261224`）**：42.87s 完成就绪；加载 `5171 advancements`（含全部 17 个 `wintertown` 节点，0 解析错误）；`Reload crop data cost 12 ms in server side.`；Chunky 预生成主世界 1,089 区块（15s，20.21 MB）、深暗之园 `undergarden:undergarden` 441 区块（9s，9.60 MB）、天境 `aether:the_aether` 441 区块（2s，7.63 MB），总存档 38.34 MB。
- **结构定位与战利品兼容**：成功定位 `betterdungeons:skeleton_dungeon`（315 格）、`betterjungletemples:jungle_temple`（997 格）、`structory:ruin_grassy`（1707 格）、`betteroceanmonuments:ocean_monument`（2084 格）、`betterdeserttemples:desert_temple`（2202 格）、`undergarden:catacombs`（143 格）与 `aether:bronze_dungeon`（127 格）。Lootr 配置启用 `blast_resistant = true`，全程无未解析战利品表或容器异常。
- **热重启 + 零 Mixin 冲突 + 节气空服冻结（`config/lithium.properties` 生效后）**：

```text
boot_s=17.92 exit=0 pause_ok=True conflicts=0 errors=0
[17:35:57] [Server thread/INFO] [minecraft/MinecraftServer]: Spring Equinox
[17:35:57] [Server thread/INFO] [minecraft/MinecraftServer]: The time is 599
[17:36:12] [Server thread/INFO] [minecraft/MinecraftServer]: Server empty for 15 seconds, pausing
[17:36:14] [Server thread/INFO] [minecraft/MinecraftServer]: The time is 897
[17:36:14] [Server thread/INFO] [minecraft/MinecraftServer]: Spring Equinox
[17:36:22] [Server thread/INFO] [minecraft/MinecraftServer]: The time is 897
[17:36:22] [Server thread/INFO] [minecraft/MinecraftServer]: Spring Equinox
> TPS from last 5s, 10s, 1m, 5m, 15m: 20.0, 20.0, *20.0, *20.0, *20.0
> Memory usage: 530.9 MB / 2.3 GB (22%)
[17:36:26] [Server thread/INFO] [minecraft/MinecraftServer]: ThreadedAnvilChunkStorage: All dimensions are saved
```

- **0.1.0 备份副本回读**：在独立临时目录解压 `WinterTest-backup.zip` 并更新数据包后启动，19.38s 完成就绪，加载 5171 项进度，`gametime` 续接为 300，`All dimensions are saved`，退出码 0，0 报错。原仓库 `WinterTest` 目录与 `WinterTest-backup.zip` 未被改动。
- **尚未验证项**：PCL2 实机导入与客户端启动帧率/内存、中文字体排版截断核对、真人进服触发 17 项进度及应季农夫乐事作物生长速率目测、双人同开 Lootr 遗迹宝箱、深暗之园与天境实机传送门往返与死亡重生、多人并发压测。

<a id="alpha03"></a>

## 2026-12-25 · 0.3.0-alpha 本机联调

Windows 11，16 GB，Minecraft 1.20.1，Forge 47.4.32。以 `4fbd031` 为基线，任务书合入 `27947fe`，校验工具和回归测试至 `9220952`。使用独立的单人实例和仅监听回环地址的测试服。未加载玩家旧存档。

| 检查 | 结果与边界 |
|---|---|
| 基线 | 52 个客户端、49 个服务端文件逐个通过 SHA-512。12 项原测试通过，构建显示 18 个进度。Java 17 新档服务端 Done 356.438 秒，保存并退出 0。 |
| Alpha 文件 | 基线另加四个双端文件。56 个客户端、53 个服务端文件通过 SHA-512，两个新目录均已完成本机组装。18 项回归通过，原 mrpack 仍仅构建 0.2 基线。 |
| 专用服 | Java 17.0.10，最大堆 2600 MiB，4 个活动处理器，视距 6、模拟距离 5。新档 Done 139.241 秒。复测及修订后重启成功，最后一轮 Done 5.249 秒。上述 Done 只计游戏报告的就绪阶段。机器存在内存压力，各轮不可用作提速对比。 |
| 任务书 | 首轮加载总数正常，但回写只留下两个首页链接，还出现重复后缀。修正生活入口 ID 和文件名后，在干净配置目录重新启动，读取 3 组、7 章、27 项、0 奖励表，回写保留全部 6 条入口。 |
| 客户端 | PCL2 2.13.1.1 首次自动选择 Java 21.0.7。真实单人世界加载 WinterTown-ZH，见中文 A01 页面和任务提示，首轮客户端记录 81 个对象，退出时保存所有维度。已把该实例运行时范围改为 Java 17，尚未验证重启结果。 |
| 复审修订 | 对照实际 JAR，把 A01 未核验的合成途径改为守门人交易，去掉已摆放烤鸡和水车的持有要求。Sol 静态复审通过。修订后专用服重新加载、结构定位、回写、停服均成功。3 个修订文件已同步到客户端并对比一致，未在客户端复跑。 |
| 键位 | K 任务、L 进度。发现 B、U、I 重复，已在新实例分别将新建标记、标记列表、节气调试调整为 N、J、O。只核对了配置，尚未实按每一项。 |

修订后专用服日志摘录，种子 `20261224`，无玩家接入。

```text
Starting Minecraft server on 127.0.0.1:25673
Done (5.249s)!
Loaded 3 chapter groups, 7 chapters, 27 quests, 0 reward tables
The nearest #eternal_starlight:portal_ruins (eternal_starlight:portal_ruins_common) is at [32, ~, 0] (83 blocks away)
The nearest eternal_starlight:golem_forge is at [208, ~, 352] (340 blocks away)
The nearest eternal_starlight:cursed_garden is at [864, ~, 256] (878 blocks away)
The nearest aether:bronze_dungeon is at [-96, ~, 0] (127 blocks away)
ThreadedAnvilChunkStorage: All dimensions are saved
```

客户端发现 Xaero 在线版本信息过期、Steam 'n' Rails 披风请求失败、节气修改 Embeddium 渲染类的兼容警告。未阻止本次进世界。实际帧率、长时稳定性、首领战、交易与传送门往返仍需验证。

### 多人验收缺口

| 场景 | 状态 |
|---|---|
| 两个个人队伍独立触发，已摆好的烤鸡与水车供晚到者使用 | 待两人实测 |
| 同一 FTB 队伍共享完成、离线再加入、退队后进度 | 待两人实测 |
| 独立领取与重复领取 | 本版没有 FTB 奖励。原有进度经验、首领个人战利品和已领奖记录仍须分开测试 |
| Lootr 同箱独立拾取与重复打开 | 待两人实测 |
| 首领重生、守门人保留、天境永昼变化及迟到玩家独立挑战 | 待实战，已知共享世界状态写进提示 |
| 空服暂停与登录唤醒，3～5 人分维度跑图及工厂负载 | 待联机记录 MSPT、内存和存档增长 |
