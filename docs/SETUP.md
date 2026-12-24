# 开发环境与联调

**适用范围**　这套流程在 Windows 上验证。所有命令都在仓库根目录的终端里运行。只玩单人模组可以直接下载根目录的 [0.1.0 整合包](../WinterTown-0.1.0.mrpack)，无须准备服务端。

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

当前基线应显示 32 个客户端模组、31 个服务端模组和 11 个进度节点。测试会在本机检查重复键、漏装依赖、越界路径、下载来源和进度环路。

## 2　客户端

1. 用 PCL2 的“安装整合包”选择刚生成的 `dist/WinterTown-0.1.0-dev.mrpack`。使用全新隔离版本，第一次安装需要联网。根目录的首版快照不会随着开发自动更新。
2. 如果启动器下载失败，运行 `py -3 tools/prepare.py client`。再用 PCL2 单独安装 1.20.1 和 Forge 47.4.32，把仓库 client 目录里的 mods、resourcepacks 复制到这个新实例的游戏目录。两种路径任选一种。
3. 16 GB 内存的电脑可以先给客户端 5 GB，关闭光影。进入设置选简体中文，在资源包里开启 WinterTown-ZH。修改翻译后重新构建并导入新实例，或只同步这个资源包到隔离实例。
4. 单人临时世界默认没有服务器进度。需要单独试任务时，关掉该世界，把 [wintertown](../server/WinterTest/datapacks/wintertown) 整个目录复制到该测试世界的 datapacks 下，然后重新进入。不要往长期档复制实验内容。

## 3　本机开发服

```powershell
py -3 tools/prepare.py server
.\server\Start-Local.cmd
```

安装工具按版本锁下载服务端文件，校验 SHA-512。首次还会校验并运行 [Forge 官方安装器](https://files.minecraftforge.net/net/minecraftforge/forge/index_1.20.1.html)，生成仅监听 127.0.0.1 的 server.properties。已有同名配置不会覆盖。首次安装可能较慢，遇到下载中断可以重新运行。

1. 全新克隆第一次启动会生成 `server/eula.txt` 并退出。请本人阅读 [Minecraft EULA](https://www.minecraft.net/zh-hans/eula)，同意后再将该文件中的 `eula=false` 改为 `eula=true`，重新运行启动文件。不同意就停止，不要提交该文件。
2. 等待 Done，控制台执行 `whitelist add 你的Java版游戏名`。目前用正版验证，新服初始白名单为空。混合认证还没开放。
3. 本机 PCL2 通过“多人游戏 → 直接连接”进入 `127.0.0.1:25585`。按 L 打开“冬日小镇”。服务器最多 5 人、视距 6、模拟距离 5、堆上限 2350 MiB，只用于功能测试。请勿将它直接用作公网服务器。
4. 离开后等 15 秒，控制台两次运行 `time query gametime`，确认时间暂停。重进确认机器运转、世界时间继续。用 `stop` 正常停服，看到保存完成后再换分支。
5. 测试同服多人需要另行安排封闭联机环境。回环地址不能发给其他电脑使用。人员邀请、GitHub 协作权限和游戏白名单分别管理。

## 4　故障与回退

| 现象 | 先检查什么 |
|---|---|
| Python 报缺少 tomllib | 核对版本达到 3.11。 |
| 找不到 Java 17 | 检查 JAVA_HOME 和 PATH，改动后从同一终端启动。 |
| 下载失败或哈希不符 | 检查网络及锁文件版本。把有问题的单个文件移出实例再试，不能跳过校验。 |
| 提示多余 JAR | 停服，把旧版本移动到实例外做备份。不要混用两套模组。 |
| 客户端或游戏数据有变化 | 切分支前停服。先保护个人设置、地图和存档，在另一份克隆复现。 |
| 启动器或服务端报错 | 在 Issue 写出版本、操作和脱敏日志片段，完整日志留在自己电脑。 |

**备份一次再做升级。** 停服后将整个世界目录、config、defaultconfigs、版本锁、提交号、白名单和服务端配置放在仓库外的私有位置。恢复时用同版本的独立实例验证，保留原始副本。Git 只保存代码、清单和自制资料，不保存游戏进度。
