# 0.4 任务书插画验证记录

基线 `309dfe23ab9b81f7fc78f85d34206c55a22ef2d3`。验证范围为文件、版本代码、独立合成图。未启动 Minecraft，未读取现有章节做布局验收。原图及挂接清单见 [README](README.md)。

## 版本依据

按 [alpha 锁表](../../../alpha/versions.lock.json) 取得 [FTB Quests 2001.4.18](https://www.curseforge.com/minecraft/mc-mods/ftb-quests-forge/files/7608804) 和 [FTB Library 2001.2.9](https://www.curseforge.com/minecraft/mc-mods/ftb-library-forge/files/6164053)。文件分别为 1,251,902 和 791,841 字节。`Get-FileHash -Algorithm SHA512` 比对两份完整散列与锁表相同。Minecraft 1.20.1 资源格式与[已有资源包](../../../client/resourcepacks/WinterTown-ZH/pack.mcmeta)一致。未分发 JAR、反编译文件或模组图像。

本地复查可用 JDK 17 的 `javap -classpath <jar> -c -p <完整类名>`，查看方法引用用 `-v -p`。下表前四项类名以 `dev.ftb.mods.ftbquests.` 开头，末项以 `dev.ftb.mods.ftblibrary.` 开头。

| 检查点 | 方法和可复查位置 |
|---|---|
| 反序列化 | `quest.Chapter.readData` 字节码偏移 139–186 读取 images 并调用 [ChapterImage.readData](https://github.com/FTBTeam/FTB-Quests/blob/v2001.4.18/common/src/main/java/dev/ftb/mods/ftbquests/quest/ChapterImage.java#L133-L156)。编辑器范围见同类源码第 194–203 行。 |
| 坐标与透明度 | `client.gui.quests.QuestScreen.getQuestButtonSize/getQuestButtonSpacing`、`QuestPanel.alignWidgets` 偏移 137–287、`ChapterImageButton.getPosition/draw`。常规绘制以 withAlpha 着色，缺省中心旋转。 |
| 图层 | `client.gui.quests.QuestPanel.addWidgets` 偏移 11–103 按 ChapterImage.getOrder 排图片再加任务与链接。普通依赖线见 drawOffsetBackground，偏移 371–408 以 selectedChapter 查询颜色，453–470 有调低透明度的分支。 |
| 定向配色 | `quest.QuestObjectBase.readData` 读取 tags，`quest.theme.ThemeLoader` 逐份解析 ftbquests:ftb_quests_theme.txt，# 前缀构造 TagSelector，由 hasTag 判断。默认值来自 JAR 内 assets/ftbquests/ftb_quests_theme.txt。 |
| 纹理与绘制顺序 | `icon.Icon` 对 .png 创建 ImageIcon，`ui.Panel.draw` 偏移 109 调用 drawOffsetBackground，112–153 遍历可见控件。 |

## 文件与预览检查

在仓库根运行 `py -3 docs/wintertown/quest-art/verify.py`，Python 3.14、Pillow 12.3.0、NumPy 2.5.1，退出码 **0**。检查 13 个索引和各自的资源路径、许可清单条目、主题标签、元数据、尺寸比例、四边透明、内部半透明与不透明像素、预览及对比度。背景按 512×288 像素网格绘制，最近邻放大两倍，约 45%–54.5% 蓝灰暗化，中心降低不透明度，四边连续羽化。全部为 1024×576 RGBA，单图小于 500,000 字节。模拟预览为同尺寸 RGB，系统微软雅黑粗体仅用于预览栅格字形。

- 预览将模拟线先绘到 #1A2431 底色，再施加 PNG 透明度 × 125/255，最后加示意节点与字。没有使用游戏截屏。两种线色用同一线路蒙版分别测试，避免只挑有利区段。文字和勾按纯色 #FFFFFF、#92FFA8 对全画面最亮的合成背景保守估计。以 sRGB 转线性后的相对亮度计算 (亮 + 0.05)/(暗 + 0.05)。不计字体抗锯齿边缘、选中降亮或连线纹理调制。
- 数字为各图最小对比度，目标 4.5∶1。完成线 #95F7BC，未完成线 #E8CCB2。末列为不加标签时默认 #B4CCA3A3 的压力对照，按 ARGB 合成，**未达标**。即使去掉背景图，这个模拟底色上的默认未完成线也只有约 4.19∶1。因此规范包含标签和主题文件。测试图配色不能代替游戏内实测。

| 章 | 原图字节 | 白字 | 绿勾 | 完成线 | 未完成线 | 默认未完成线对照 |
|---|---:|---:|---:|---:|---:|---:|
| G00 | 52640 | 8.28 | 6.74 | 7.77 | 6.72 | 3.18 |
| B00 | 52735 | 8.19 | 6.66 | 7.78 | 6.72 | 3.20 |
| A01 | 56526 | 8.28 | 6.74 | 7.73 | 6.68 | 3.20 |
| A02 | 57488 | 8.41 | 6.84 | 7.73 | 6.68 | 3.20 |
| A03 | 48679 | 8.28 | 6.74 | 7.77 | 6.72 | 3.20 |
| A04 | 46021 | 8.41 | 6.84 | 7.77 | 6.72 | 3.19 |
| L01 | 58106 | 8.28 | 6.74 | 7.74 | 6.72 | 3.18 |
| L02 | 56568 | 8.41 | 6.84 | 7.78 | 6.74 | 3.20 |
| L03 | 52977 | 8.28 | 6.74 | 7.77 | 6.72 | 3.20 |
| L04 | 53818 | 8.41 | 6.84 | 7.77 | 6.72 | 3.19 |
| L05 | 51016 | 8.41 | 6.84 | 7.77 | 6.72 | 3.20 |
| C01 | 56583 | 8.28 | 6.74 | 7.68 | 6.67 | 3.17 |
| C02 | 55750 | 8.41 | 6.84 | 7.78 | 6.72 | 3.19 |

## 目检与待验

逐一查看 13 张[合成预览](README.md#接入步骤)的缩略拼图，另以原尺寸复看 B00、L05、C01。B00 王冠已向右移，标题和分叉清晰。L05 长标题未截字，C01 三排七列节点未相碰。示意图无文字压边、突兀矩形边界或肉眼可见的非等比拉伸。生成阶段另测文字与节点包围框均在画布内且互不重叠。B00 模拟四列与暮色三路汇合，双收集页模拟密集网格，其余模拟分支路线。图示线条只测视觉，不表示任务存在依赖或进度已完成。

**待集成与实机验证**。启用资源包并合并对应章节后，按 G-08 在 1080p GUI 2/3 和 1440p 复查 G00、B00、A01、C01，并切换其余章。核对纹理加载、主题标签与其他包覆盖、真实底色与明暗场景、线条弱化及悬停状态、中文字体、滚动边界、缩放、点击拖动和打开时帧率。用实际节点与链接范围调整宽高。模拟结果不覆盖这些项目。
