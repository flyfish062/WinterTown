# 一起开发冬日小镇

## 先选一件小事

在 [任务列表](https://github.com/zws520q/WinterTown/issues) 选一个没人认领的任务，在下面留言说明负责范围和预计改动的文件。维护者可以把你设为负责人。不写代码也能参与，按任务里的清单试玩、提交复现步骤或核对翻译即可。

| 想做的事 | 从这里开始 | 验收重点 |
|---|---|---|
| 试玩与联机 | [第一次进服](https://github.com/zws520q/WinterTown/issues/1)、[空服唤醒](https://github.com/zws520q/WinterTown/issues/4)、[两人探险](https://github.com/zws520q/WinterTown/issues/5) | 版本、步骤、实际结果、复现次数 |
| 补中文 | [简体中文资源](client/resourcepacks/WinterTown-ZH/assets) | 同一个词保持一致，保留 %s、%d 等占位符，检查界面截断 |
| 改任务 | [进度节点](server/WinterTest/datapacks/wintertown/data/wintertown/advancements) | 节点 ID 不随意改名，检查父节点、条件及重复领奖 |
| 配模组 | [模组清单](MODS.md)、[版本锁](versions.lock.json) | 在独立新档测试依赖、两端同步、移除风险 |
| 做维护 | [开发环境](docs/SETUP.md)、[测试记录](TESTS.md) | 新克隆、备份恢复、版本回退可复现 |

## 一件事一个分支

接受仓库邀请后，用自己的 GitHub 账号克隆一次。GitHub Desktop 可以执行同样的操作。提交时请先检查本机 Git 作者名和邮箱是否适合让协作者看见。

```powershell
git clone https://github.com/zws520q/WinterTown.git
```

在克隆目录打开终端。以下示例为第 2 号任务。

```powershell
git switch main
git pull --ff-only
git switch -c feat/2-map-zh
```

1. 先读 [设计约定](DESIGN.md)。每个 PR 只解决一个问题。改模组前先留言，避免两个人同时改版本锁。需要改同一份语言文件时约定好键名范围。
2. 每完成一个可检查的步骤，查看 `git status --short` 和 `git diff`，只暂存本次文件。提交头使用 `feat:`、`fix:`、`docs:` 或 `refactor:`，正文写清改动和原因。
3. 在根目录检查，再做需要的游戏实测。脚本只检查静态结构。最后在 [CHANGES.md](CHANGES.md) 末尾追加一条记录，单独提交。多人只在这个文件末尾冲突时，保留双方独立的记录。

```powershell
py -3 tools/test_pack.py
py -3 tools/pack.py build
git add -- client/resourcepacks/WinterTown-ZH/assets/xaeroworldmap/lang/zh_cn.json
git diff --cached --check
git commit -m "feat: 补充世界地图路径点汉化" -m "统一路径点术语，保留原格式参数。"
git add -- CHANGES.md
git commit -m "docs: CHANGES.md 记录地图汉化"
git push -u origin feat/2-map-zh
```

4. 在 GitHub 新建 Pull Request，目标选 `main`，写 `Closes #2` 并附证据。找一名队友复核，等 **Pack checks** 通过后再合并。这是团队约定，未启用强制分支保护。
5. 如果有冲突，先把当前修改提交到自己的分支，再用 `git fetch origin` 和 `git merge origin/main` 合入主线。解决冲突后重跑检查。不要向共享分支强制推送。

## 改动模组与打包

- 新增或升级前记录发布页、精确版本、Minecraft 与 Forge 兼容性、运行侧、前置依赖、许可和移除影响。优先从作者发布页核对，禁止上传第三方 JAR、启动器或游戏本体。
- 当前工具按 Modrinth 文件记录工作。复制相近条目的结构，核对 `project`、`versionID`、`path`、`fileSize`、`downloads` 及发布者给出的 SHA-1 和 SHA-512。将必需依赖的项目 ID 填入 `required`，内嵌依赖不要重复安装。同步修改 MODS.md。其他来源须先讨论分发和校验方法。
- `sides` 填实际安装端，`env` 在参加的一端设为 `required`，另一端设为 `unsupported`。端别变化必须在干净实例验证。要切换版本时，旧 JAR 先移到测试实例外，不要同时加载两版。
- 开发包产物放在 `dist/`，每人可独立生成。根目录的 `WinterTown-0.1.0.mrpack` 是保留的首版快照。汉化和任务按源文件合并，不手改 ZIP。客户端包只内置 WinterTown-ZH 的 JSON 与描述文件，服务端数据包另随源码交付。
- 合并前至少记录一次新档启动、一次旧档副本回读和一条受影响的玩法路径。没有条件验证的项目明确标成待测。变更涉及维度、账号或数据迁移时，先说明还原步骤和谁负责操作。

## 测试记录与隐私

提交记录写明提交号、系统、Java、内存、人数、操作步骤、预期、实际和未测项。只贴脱敏日志片段。不要提交存档、密钥、玩家标识、真实服地址、口令、授权令牌、启动器目录、EULA 确认或崩溃报告原件。发现误传时先联系仓库负责人，立即作废已暴露的凭据。

仓库供受邀成员协作。原模组、游戏与启动器的权利及分发条件各自独立。打算公开源码或整合包前，由维护者逐项确认授权。
