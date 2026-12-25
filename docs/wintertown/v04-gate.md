# v0.4.0 隔离验收

起点 309dfe2。交付独立增量锁、双端构建入口、来源和去留表、冷启动证据、可复跑图鉴及 JSON / Markdown。仅限本机开发，不分发 JAR。

- 运行 `py -3 -B tools/test_pack.py -v`、`py -3 -B tools/pack.py check` 和 v0.4 校验，均应退出 0。继承 56 客户端、53 服务端，新增文件逐个核对大小与 SHA-512，各端多余、缺失、错版均须为零。
- 新目录 Java 17 运行 Forge 47.4.32，加装 Create 6.0.8、匠魂及附加项，绑定回环地址。检查缺依赖、Mixin、配方和节气错误，等待 Done，输入 stop，保存完成且退出 0。独立记录客户端、渲染和玩法缺测。
- 图鉴每条 ID 必须有注册证据，标明来源、分类、语言键，统计缺译。脚本退出 0 且 JSON、Markdown 条数一致。
- 机器证据根为 `%USERPROFILE%\WinterTownLab\v04-gate`，raw 存元数据，jars 存本地校验副本，日志及清单留在实验目录。回退只需停用新目录，严禁旧版回读新世界。

## 2026-12-25 实测结论

专用服新档冷启动与保存通过。设计 G-01 仍未全绿，不能据此发布或升级旧档。基线继续使用 0.2 和 0.3 的锁、受管配置及任务书，新增 [36 个文件](../../v04/versions.lock.json)，合计 95 个独立 JAR。客户端 92，服务端 88。Simply Tooltips 仅客户端，Simply Swords 的 mods.toml 将此依赖限定在 CLIENT。计数不含嵌套库。

| 范围 | 取舍和依据 |
|---|---|
| 冒险与货币 | 深暗之园沿用 0.8.14，新增暮色森林本体 4.3.2508。唯一货币 Numismatics 1.1.0，保留 Trading Floor。无殖民地及四个专属库，无第二货币、悬赏、额外冒险和非官方终章。 |
| 家具与农夫 | Supplementaries、Night Lights、Macaw’s Furniture、Cluttered。Brewin’ And Chewin’、Ocean’s、My Nether’s。Cultural Delights 0.16.7 在 s1 有四个空白原版汤类配方和五张引用未知物品的战利品表，s2 剔除。Vinery、Bakery 及其节气适配属于原案高风险组合，未引入。 |
| Create | 另有 Slice & Dice、Connected、Copycats+、Interiors、Central Kitchen、Deco、Diesel Generators、Enchantment Industry。最后一项及硬前置 Dragons Plus 是上游 beta，均声明 Create [6.0.8,6.1.0)，作为隔离验证项保留，未验机器运转。未选重复供电、强加载和旧 0.5 分支。 |
| 锻造与建造 | 匠魂 3.11.2.166 正式版搭 Mantle 1.11.128。Tinkers’ Things 1.3.4 要求匠魂 ≥3.12.1，改 1.3.2（≥3.10.0）及 Json Things 0.9.9。另含 Tinkers’ Delight、Construction Wand 和 Building Gadgets 2，二选一的 Effortless Building 只作备选核验。 |
| 饰品与武器 | Relics、Reliquified Artifacts、Majrusz’s Accessories、Simply Swords 及必需库。无 Better Combat、额外槽位扩容和战斗重写。 |

### 数据包和证据

- [独立数据包](../../v04/wintertown_create)按匠魂铁锭熔炼的温度、时间与产量，将一个 Create 粉碎铁矿石熔为 90 mB 熔铁。黄铜已有原生合金与浇铸资源。未引入 TCIntegrations。s2 自动发现并启用了该包，原料已注册，日志未见该配方跳过或解析失败。未在熔炉中实际投料。
- s1 的 6 条错误配方在 s2 用 pack.mcmeta 精确过滤。Building Gadgets 2 的 Patchouli 手册、Tinkers’ Delight 的两条失效食材/修复配方和 My Nether’s 的两条缺可选模组配方及一条旧发酵格式配方不可用，恶魂酸面团保留普通合成。覆盖 Relics 槽位列表，去掉不存在的 talisman 与重复 feet。没有改第三方 JAR。单人新世界须手动启用客户端 datapacks 下的兼容包和仓库 wintertown 原包。
- 机器证据根下 raw 保存 Modrinth 项目与版本返回、CurseForge 文件页摘录 tf/bg/jt。网页列表直连 403 或某个 Modrinth slug 返回 404 不代表无 Forge 文件。最终 33 项 Modrinth 对照发布 SHA-512，3 项 CurseForge 按官方精确文件下载、检查 ZIP、读取 mods.toml 并本地计算 SHA-512。后者不声称有发布方 SHA-512。get.log、mr.log、more.log、dep.log、add.log、gen2.log 留存查询和补取过程。Tinkers’ Things 1.3.3 下载超时，未实装。evidence.json 记录三份未选但已取得的 JAR 哈希、异常与跳过的 ID。服务端 s2/sha512.json 与客户端 client/sha512.json 均由复制后逐文件重算复核。仅本机使用，不能随包重发。
- Windows 11，Oracle Java 17.0.10，16 GB 物理内存，0 位玩家，回环白名单新服。installer.log 记录官方安装器，get.log 中安装退出 0。s1、s2 各自有 process.json（真实命令、工作目录、输入与进程退出码）、console.log 和 logs/debug.log。s1 首轮 89 个 JAR，Done (215.885s)，退出 0，错误见 err1.log。s2 最终 88 个，Forge 47.4.32，Create 6.0.8，11:52:29 加载 7 章 62 任务并 Done (193.300s)，11:52:30 Stopping server，11:52:34 All dimensions are saved，退出 0。附加诊断命令 debug report 不被该版本接受，注册表使用关服后新档 level.dat。
- s2 无硬依赖缺失、致命 Mixin、配方解析或战利品表解析失败。仍有 40 条 serializer 返回 null 的跳过信息，含 Create 拓展可选配方。4 条 ERROR 分别是 Relics 的 ScreenMixin 引用客户端 Screen、Json Things 的 /things/.mcassetsroot 缺失、Majrusz 两次检查更新失败。另有 Lithium、Aquaculture、Better Combat、Amendments、InputConstants 等类探测告警。未见节气 0.15.6.2 阻断加载。停服后物理可用约 3.4 GiB、系统可提交余量约 6.8 GiB，低于重档 8 GiB，客户端只验新目录文件和配置。Embeddium、匠魂流体与工具渲染、Create 机器和 JEI、作物冬季行为、Boss 实战、多人和压力均未测。

### 本机复现

用三层锁指定的原文件准备本地缓存。以下命令在仓库根目录运行，变量指向独立绝对路径，构建及图鉴目标必须不存在。v04.py 不接受协议、不启动游戏。服务端在新目录安装官方 Forge 后由管理员确认 EULA，使用独立目录和端口，依次执行下列步骤。仅本轮实测目录使用 s2。

```powershell
py -3 -B tools/v04.py check
py -3 -B tools/v04.py client $cache --stage $client
py -3 -B tools/v04.py server $cache --stage $server
py -3 -B tools/v04.py server "$server/mods"
```

本机由实验目录 gate.py 调用以下 Java 命令，工作目录是 s2，标准输出与错误合流至 console.log，发现 Done 后输入 datapack list enabled、debug report、stop。复跑提取时需要 process.json 中的 exit 为 0 且 sent 数组含 stop。

```powershell
java -Xms512M -Xmx8G -XX:ActiveProcessorCount=4 "-Dforge.logging.markers=REGISTRIES,REGISTRYDUMP" "@libraries/net/minecraftforge/forge/1.20.1-47.4.32/win_args.txt" nogui
```

回到仓库，实验根变量为 $lab。实际输出目录为 catalog，重跑用空闲新路径。

```powershell
py -3 -B tools/extract_catalog.py "$lab/s2" "$lab/catalog"
py -3 -B tools/test_pack.py -v
py -3 -B tools/pack.py check
py -3 -B tools/test_v04.py -v
```

提取退出 0，见 catalog.log、catalog.exit 和 catalog/catalog.json、catalog/catalog.md。Forge 的物品、方块、实体类型注册表分别读得 10346、8250、495 个 ID，排除 minecraft 与 forge 后两份文件各 16709 行，按注册表与 ID 联合去重。13162 行命中静态简中键，3547 行未命中，包含内部对象和动态命名。Cluttered、Create Deco、Brewin’ And Chewin’ 三份 JAR 均未附 zh_cn.json。分类为资源正向引用和筛选结果，不证明实际掉落或最终槽位。

| 分类（可重叠） | 登记 | 命中简中 |
|---|---:|---:|
| 饰品标签 | 153 | 153 |
| Relics / RAR 遗物类名匹配 | 65 | 65 |
| 武器与多用途武器工具 | 294 | 282 |
| 匠魂工具装备 | 62 | 62 |
| 匠魂部件 | 27 | 27 |
| 首领 | 16 | 16 |

首领掉落表中 15 个武器候选，宝箱另标。原案未覆盖的星光 permafrost 按 JAR 的 bosses 表收录，未将暮色 plateau_boss 列为已完工首领。深暗之园 forgotten_guardian 的原键简中为“遗忆守卫”。tests.json 和 test0～6.log 对应旧版 19 项、旧包检查、v0.4 静态、双端实装、实验目录 validate.py 交叉校验、v0.4 新增 5 项，均退出 0。
