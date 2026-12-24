# 0.1.0 · 本机联调记录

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
