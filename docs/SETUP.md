# 开发环境与联调

**适用范围**　这套流程在 Windows 上验证。所有命令都在仓库根目录的终端里运行。只体验 0.1.0 首版快照可直接下载根目录的 [0.1.0 整合包](../WinterTown-0.1.0.mrpack)；体验最新 0.2.0 开发版请按下方命令构建 `dist/WinterTown-0.2.0-dev.mrpack`。

## 1　环境

- 开发者需要 Git 和 Python 3.11 以上。脚本只使用 Python 标准库。没有 `py` 命令时可使用相同版本的 `python`。
- 游戏需要 64 位 Java 17。装有多个版本时把当前终端的 JAVA_HOME 指向 JDK 17 的安装目录，否则使用 PATH 中的 Java。PCL2 游戏实例也选择 Java 17。
- 建议把仓库放在路径较短的新目录。不要在现有 .minecraft、正式服务器或网盘同步目录中克隆。开发服和正式服分开。

```powershell
git status --short
py -3 --version
java -version
py -3 tools/test_pack.py
py -3 tools/pack.py build
```

当前 0.2.0 基线应显示 `52 client, 49 server, 17 advancements`，并运行 12 项自动化回归测试（校验版本锁、MODS.md 同步、受管配置不变量、轻四季不平地停种规则、翻译完整性、进度图无环、相对文档链接和 mrpack 构建完整性）。

## 2　客户端

1. 用 PCL2 的“安装整合包”选择刚生成的 `dist/WinterTown-0.2.0-dev.mrpack`。使用全新隔离版本，第一次安装需要联网。该包已内置 `WinterTown-ZH`（630 条简中补充）和 6 份双端共享配置（Lootr 防爆、Waystones 适度传送成本、Aether 提示精简、Tectonic 平原倾向、节气轻四季配置与 Radium 兼容配置）。根目录的 0.1.0 快照不会随开发自动更新。
2. 如果启动器下载失败，运行 `py -3 tools/prepare.py client`。脚本会自动校验 52 个客户端模组并同步 6 份共享配置。再用 PCL2 单独安装 1.20.1 和 Forge 47.4.32，把仓库 `client` 目录里的 `mods`、`config`、`resourcepacks` 复制到新实例的游戏目录。两种路径任选一种。
3. 16 GB 内存、RTX 4060 级电脑建议分配 6 GB 内存（暂不加载光影，光影与画质预设将在 0.7 阶段统一调优）。进入设置选简体中文，在资源包里开启 `WinterTown-ZH`。修改翻译后重新构建并导入新实例，或只同步该资源包到隔离实例。
4. 单人临时世界或新建服务器测试档默认不包含 [wintertown](../server/WinterTest/datapacks/wintertown/) 数据包。该数据包同时提供 **17 个中文进度节点** 与 **节气轻四季增产覆盖规则（全年 1.0x 保底，应季 1.35x～1.50x）**。请在建档界面直接载入，或关闭世界后将该目录复制到测试世界的 `datapacks/` 下再重进。不要往长期档直接复制实验内容。

## 3　本机开发服

```powershell
py -3 tools/prepare.py server
.\server\Start-Local.cmd
```

安装工具按版本锁下载 49 个服务端模组并校验 SHA-512。首次还会校验并运行 [Forge 官方安装器](https://files.minecraftforge.net/net/minecraftforge/forge/index_1.20.1.html)，生成仅监听 `127.0.0.1` 的 `server.properties`。已有同名配置不会覆盖。

1. 全新克隆第一次启动会生成 `server/eula.txt` 并退出。请本人阅读 [Minecraft EULA](https://www.minecraft.net/zh-hans/eula)，同意后再将该文件中的 `eula=false` 改为 `eula=true`，重新运行启动文件。不同意就停止，不要提交该文件。
2. **新建 0.2.0 独立测试世界（推荐，不改动旧的 WinterTest 存档）**：如需体验完整 Terralith + Tectonic 新地形，请勿直接覆盖 `WinterTest`，可在 `server/server.properties` 中把 `level-name` 改为新名字（例如 `WinterTestV02`）并把 `server/WinterTest/datapacks/wintertown` 复制到 `server/WinterTestV02/datapacks/wintertown` 后再启动。
3. 等待 `Done`，控制台执行 `whitelist add 你的Java版游戏名`。目前用正版验证，新服初始白名单为空。混合认证将在 0.6 阶段实现。
4. 本机 PCL2 通过“多人游戏 → 直接连接”进入 `127.0.0.1:25585`。按 L 打开“冬日小镇”。开发服默认限制 5 人、视距 6、模拟距离 5、堆上限 2350 MiB，仅用于本机功能测试，请勿直接对外开放。
5. 离开后等 15 秒，控制台先后执行 `time query gametime` 和 `eclipticseasons solar getTerm`，等待 8～10 秒再次执行，确认世界时间与节气均保持冻结。重进确认机器运转与时间恢复。用 `stop` 正常停服，看到 `All dimensions are saved` 后再切换分支。
6. 如需为新测试档预生成区块以减少跑图卡顿，可在控制台使用 Chunky（例如 `chunky world minecraft:overworld`、`chunky radius 1000`、`chunky start`）。

## 4　故障与回退

| 现象 | 先检查什么 |
|---|---|
| Python 报缺少 tomllib | 核对 Python 版本达到 3.11。 |
| 找不到 Java 17 | 检查 JAVA_HOME 和 PATH，改动后从同一终端启动。 |
| 下载失败或哈希不符 | 检查网络及锁文件版本。把有问题的单个文件移出实例再试，不能跳过校验。 |
| 提示多余 JAR | 停服，把旧版本移动到实例外做备份。不要混用两套模组。 |
| 客户端或游戏数据有变化 | 切分支前停服。先保护个人设置、地图和存档，在另一份克隆复现。 |
| 升级 0.2.0 后旧区块边缘断层 | Terralith + Tectonic 改变了主世界噪声，旧 0.1.0 存档仅作回读兼容测试，新探索区块会出现地形接缝；正式永久档应在新地形确定后全新建档。 |
| 启动器或服务端报错 | 在 Issue 写出版本、操作和脱敏日志片段，完整日志留在自己电脑。 |

**备份一次再做升级，保留回退路径。** 停服后将整个世界目录、`config`、`versions.lock.json`、Git 提交号、白名单和 `server.properties` 备份到仓库外的私有目录。如需回退到 0.1.0，只需切回对应 Git 提交、清空测试实例中的 0.2.0 新增 JAR、运行 `py -3 tools/prepare.py server` 并恢复升级前的世界备份副本即可。Git 只保存代码、清单、受管配置和自制资料，不保存游戏进度。
