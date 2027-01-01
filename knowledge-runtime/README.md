# 四步可执行内容知识

这里是面向创作应用的公开知识，不是原作品内容，也不需要在制作者电脑上同步。A 对应影视改编，B 对应资产和音色，C 对应分镜，D 对应视频执行稿。四个 Markdown 保存可编辑的本步基础做法；须保留 `## base` 和其他稳定方法编号。JSON 保存从已发布案例整理的适用条件、做法、验收和已发布的原创对照（有则保留），不包含参考书出处附录、退库旧卡、应用私有信息或制作项目数据。按制作问题判断适用条件，关键词只用来缩小查找范围。

[招式与场景特效](fantasy-moves-index.md)统一按本镜机制借用。具体画面、光影、冲击拍和余态在每条的「第四步写法」正文，不另开一份运行说明。

从同一 GitHub 提交读取 `knowledge-runtime/manifest.json` 及所需文件。V1 清单保留最后兼容批次；其 `shards` 字段可指向同提交的 `manifest-v2.json`（真实 UTF-8 字节数及 SHA-256）。支持 V2 的读取器再按清单取索引和所选正文分片，旧读取器继续读原始八载荷。两版本的四份基础 Markdown 和 principles.json 共用、字节须一致。清单中的 `sourceCommit` 指已审核的公开参考册版本，不是下载清单时选中的提交；清单、卡库与 Markdown 则必须从同一不可变下载提交读取。按 `files[文件名].bytes` 和 `sha256` 校验下载内容。新请求可取新提交，进行中的制作保留已选择的完整版本。续镜、返修和平台专项保留独立模式，不参与普通视频执行稿。

## 怎样从索引找到正文

同一份 V2 索引里，A 至 D 用 `title` 存标题，专项用 `name` 存名称。按条目的 `bodyFile` 打开对应分片，再用完整 `id` 取正文。普通条目也有以 `fx-` 开头的编号，按分片区分类别更可靠。

读普通条目时，先看 `when` 和 `boundary` 是否适合当前场面。`steps` 讲做法，`example` 保留具体示范，`counterexample` 提醒哪些写法会出错。示例和反例按需查阅，最后用 `acceptance` 检查本场结果。

## 招式与场景特效

[按类型浏览招式与场景特效](fantasy-moves-index.md)，[案例库](fantasy-moves.json)是可编辑原稿。环境异象、空镜、物件变化和科幻场效直接在同一库管理，不需要起招式名，也不受题材限制。每条除了名字，还写媒介、变化过程和可见结果；第四步先看已确认的当前镜头，就算小说换了招式名，只要三方面都对得上，也可以借相近的拍法。借写法不改作品内名称、不添能力或胜负。第三步已定镜位、时序、声音和结尾优先，视频提示词母提示保留输出格式。现场证据不足时使用通用写法，不猜原作设定。

编辑招式只更新 GitHub 知识内容，`fantasy-moves.json` 是完整可编辑原稿，不是 V2 网络载荷。现有稳定编号不改、新条目接着排；V2 的 F 分片按镜借用，V1 的 D.json 保留最后兼容版本。母提示 `video.md` 不含这些条目；生成的浏览索引不作为母提示，也不手改。编辑完整原稿后执行：

```sh
python3 scripts/fantasy_moves.py
python3 scripts/fantasy_moves.py --check
```

源文件允许超过 2 MiB，仍完整解析 UTF-8、验证所有编号、字段和线索，绝不截断。每个线上分片依读取者真实 2 MiB 字节预算，索引及四份基础文件总读取预算 8 MiB；V2 manifest 上限 128 KiB，V1 清单仍为 16 KiB。正文分片按需读取，不能把所有正文的总量当作一次网络读取预算。

## 独立特效设计：资料如何转为镜头条目

- [VFX Apprentice：效果的时机与间距](https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx)启发我们把起势、峰值和衰减分开。最强拍可以是突然停止或留出的空白，不要求加亮。
- [Riot 的视觉特效创作课](https://www.riotgames.com/en/artedu/visual-effects)强调效果要读得清、看得出属于哪个主体；我们用作校对轮廓、区域和视觉重心的方法，不沿用其游戏设定。
- [ActionVFX：烟雾合成与布光](https://www.actionvfx.com/blog/how-to-composite-atmospheric-smoke-fog)用来核对已有光源怎样照到雾、前后遮挡怎么成立；没有据此添加烟雾、灯具或损坏。
- [Runway 的视频提示词写作说明](https://help.runwayml.com/hc/en-us/articles/47313737321107-Text-to-Video-Prompting-Guide)用来区分镜头运动与主体、环境运动，再把同一时间段写清，不照搬品牌参数或示例台词。

据此写成原创条目，不移植课程原文。招式说动作如何改变局势；场景说空间让观众看见什么；纯特效说同一画面里的光、形、边界、节奏和余态如何被看懂。三者分开浏览，同镜确有两种证据时才合用；具体做法只在 [案例库](fantasy-moves-index.md)，母提示不收这些正文。

## 后续发布：按证据研究与维护，不设新增配额

每轮并行纠错与主动扩充，审核真正有价值的适用条件、做法、验收、反例与证据；两册 Markdown 和审核清单 `cards.json` 逐条对应（每条格式 `[route,id,title,适用场景]`）。各阶段不要求相等或固定条数；某类未形成合格条目留空，优质候选可跨批积累。没有真实变动不产生新版。目录写法：

```markdown
- **适用场景**：一个明确的制作问题 → [方法标题](#stable-method-id)
```

已发布条目保留稳定编号与历史版本。有证据的同一方法原位纠正，需另附 `--corrections` 审核 JSON（数组，每条 `id`、`beforeSha256`、`afterSha256`、`evidence`；散列以导出器 `correction_hash` 的紧凑、键排序 UTF-8 JSON 为准）。普通方法核对旧与新参考册条目，专项核对完整旧与新记录。禁止复用、重排或删除中间 FX 编号；待撤下的条目先保留编号和原因，待读端明确兼容后处理。来源正文与审核清单必须真实对应，未授权私有资料不可入库。

### 离线生成双读候选（不自动发布）

- 冻结 V1：`manifest.json` 的 `schemaVersion/batch/sourceCommit/files`、原八载荷和基础/原则文档不变，只增加单一 `shards: {"manifest-v2.json":{"bytes":...,"sha256":...}}`。V2 的索引、分片和清单放同目录；新版内容和 V1 旧快照可并存。
- 先在隔离候选中处理最新已审普通正文和专项源。首次 V2 迁移可以完全复用当前 V1 同批；以后用 `unpack` 从实际已发布双读版本完整重建原始本地目录，不从冻结 V1 重建最新内容。原始本地格式保留全量，允许超过旧单文件网络上限，禁止作为线上 V1 文件发布。
- 已审正文另行提交，记录其完整 commit。专项独立变化可沿用原正文 commit 但批次递增；普通改动必须从原正文提交派生。若共享基础 md 或 principles 不兼容停止发布，勿覆盖 V1。

```sh
# 后续更新：从上一次双读版本重建本地原始目录，路径不得为 knowledge-runtime
node scripts/pack-sharded-release.mjs unpack "$PUBLISHED_DUAL_DIR" "$RAW_DIR"
# 将本轮已审核的专项源复制到 RAW_DIR/fantasy-moves.json
python3 scripts/export-knowledge-runtime.py --release "$RAW_DIR" --local-source --batch "$BATCH" --source-commit "$REVIEWED_BOOKS_SHA" --cards "$REVIEWED_CARDS"
python3 scripts/export-knowledge-runtime.py --release "$RAW_DIR" --local-source --batch "$BATCH" --source-commit "$REVIEWED_BOOKS_SHA" --cards "$REVIEWED_CARDS" --apply
python3 scripts/export-knowledge-runtime.py --release "$RAW_DIR" --local-source --check
# 传入已与程序开发端核对的离线 pack-method-knowledge.mjs 路径；
# 首次迁移可用现有完整 V1 作为 RAW_DIR（只读），输出使用全新目录
node scripts/pack-sharded-release.mjs pack "$RAW_DIR" "$PUBLISHED_DUAL_DIR" "$NEW_CANDIDATE_DIR" "$APP_PACKER"
node scripts/pack-sharded-release.mjs verify "$NEW_CANDIDATE_DIR" "$RAW_DIR"
```

私有镜像使用公开实际正文提交（导出器 `--book-repo` 指向公开候选仓）。如需原位纠正，在导出预览和应用时同时提供经审查的 `--corrections` 文件。旧 V1 有指针后导出器只允许核查，不允许直接推进它。初始迁移前仍按 V1 现行严格网络限制核查。

发布前核对两仓真实HEAD，比较冻结V1字节、新旧固定提交、V2逐条正文、索引、指针/散列/容量以及当前实际新旧应用读取器，确认新端已能按指针读取。将已验证的清单与对应分片整体同步到两个候选仓的原目录。若专项有变化，同步该批完整的 `fantasy-moves.json`，在候选仓运行 `python3 scripts/fantasy_moves.py` 重建分类目录和正文页。运行 `python3 -B tests/test_fantasy_moves.py`，逐条核对编辑原稿、同批 V2 分片和浏览页。仅移除已过期的 V2 分片路径，不删除V1载荷/历史。私有先、公开后，原授权范围非强推发布；匿名按同一不可变公开提交读回。任何错误保留上一有效版本，历史回放用固定提交，不重写历史或自动降级。工具不访问网络、不操作应用、不提交、不发布；模拟读取证据不等于真实制作或成片验证。

## 查阅原创对照

按当前 V2 索引及正文分片的稳定编号定位；[A 改编](A.json)、[B 资产](B.json)、[C 分镜](C.json)、[D 视频](D.json) 为冻结的 V1 兼容快照。相关内容在[影视改编参考册](../references/screen-adaptation-reference.md)和[设计参考册](../references/design-reference-library.md)。`example` 和 `counterexample` 来自发布清单固定版本中的原创教学说明。没写例子的条目只保留原做法，不从影视原文、资料摘录或视频中填充。匹配的例子只借写法，不是当前作品的剧情。

原创对照补齐按上述审核修订流程，不改稳定编号；冻结V1文件不使用原地刷新命令。
