# 四步可执行内容知识

这里是面向创作应用的公开知识，不是原作品内容，也不需要在制作者电脑上同步。A 对应影视改编，B 对应资产和音色，C 对应分镜，D 对应视频执行稿。四个 Markdown 保存可编辑的本步基础做法；须保留 `## base` 和其他稳定方法编号。JSON 保存从已发布案例整理的适用条件、做法、验收和已发布的原创对照（有则保留），不包含参考书出处附录、退库旧卡、应用私有信息或制作项目数据。按制作问题读适用条件，不以单词开启。

[招式与场景特效](fantasy-moves-index.md)统一按本镜机制借用。具体画面、光影、冲击拍和余态在每条的「第四步写法」正文，不另开一份运行说明。

从同一 GitHub 提交读取 `knowledge-runtime/manifest.json` 及所需文件。清单中的 `sourceCommit` 指已审核的公开参考册版本，不是下载清单时选中的提交；清单、卡库与 Markdown 则必须从同一不可变下载提交读取。按 `files[文件名].bytes` 和 `sha256` 校验下载内容。新请求可取新提交，进行中的制作保留已选择的完整版本。续镜、返修和平台专项保留独立模式，不参与普通视频执行稿。

## 招式与场景特效

[按类型浏览招式与场景特效](fantasy-moves-index.md)，[案例库](fantasy-moves.json)是可编辑原稿。环境异象、空镜、物件变化和科幻场效直接在同一库管理，不需要起招式名，也不受题材限制。每条除了名字，还写媒介、变化过程和可见结果；第四步先看已确认的当前镜头，就算小说换了招式名，只要三方面都对得上，也可以借相近的拍法。借写法不改作品内名称、不添能力或胜负。第三步已定镜位、时序、声音和结尾优先，视频提示词母提示保留输出格式。现场证据不足时使用通用写法，不猜原作设定。

编辑招式只更新 GitHub 内容。现有编号不改、新条目接着排；程序把虚构招式与场景特效从 `D.json` 的案例数据按镜读取。母提示 `video.md` 不含这些条目；生成的浏览索引不作为母提示，也不手改：

```sh
python3 scripts/fantasy_moves.py
python3 scripts/fantasy_moves.py --check
python3 scripts/export-knowledge-runtime.py --refresh-baseline --apply
python3 scripts/export-knowledge-runtime.py --check
```

## 独立特效设计：资料如何转为镜头条目

- [VFX Apprentice：效果的时机与间距](https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx)启发我们把起势、峰值和衰减分开。最强拍可以是突然停止或留出的空白，不要求加亮。
- [Riot 的视觉特效创作课](https://www.riotgames.com/en/artedu/visual-effects)强调效果要读得清、看得出属于哪个主体；我们用作校对轮廓、区域和视觉重心的方法，不沿用其游戏设定。
- [ActionVFX：烟雾合成与布光](https://www.actionvfx.com/blog/how-to-composite-atmospheric-smoke-fog)用来核对已有光源怎样照到雾、前后遮挡怎么成立；没有据此添加烟雾、灯具或损坏。
- [Runway 的视频提示词写作说明](https://help.runwayml.com/hc/en-us/articles/47313737321107-Text-to-Video-Prompting-Guide)用来区分镜头运动与主体、环境运动，再把同一时间段写清，不照搬品牌参数或示例台词。

据此写成原创条目，不移植课程原文。招式说动作如何改变局势；场景说空间让观众看见什么；纯特效说同一画面里的光、形、边界、节奏和余态如何被看懂。三者分开浏览，同镜确有两种证据时才合用；具体做法只在 [案例库](fantasy-moves-index.md)，母提示不收这些正文。

## 后续发布：只新增已经审核的四步方法

自动化先准备两册 Markdown、四类各 5 条的审核清单 `cards.json`（每条为 `[route,id,title,适用场景]`）。只在已经验证候选与待公开正文一致、对应目录都能读到正文后运行。目录写法为：

```markdown
- **适用场景**：一个明确的制作问题 → [方法标题](#stable-method-id)
```

先保留只改两册的审核提交，取完整提交 SHA，再把知识包写入后续发布提交。若需一次公开更新，可让这两个本地提交一次 push；应用只消费最终提交中的完整知识包。旧提交中使用“触发”的历史目录仍可读取，但新行不再使用该名称。

```sh
python3 scripts/export-knowledge-runtime.py --batch "$BATCH" --source-commit "$REVIEWED_BOOKS_SHA" --cards "$REVIEWED_CARDS"
python3 scripts/export-knowledge-runtime.py --batch "$BATCH" --source-commit "$REVIEWED_BOOKS_SHA" --cards "$REVIEWED_CARDS" --apply
python3 scripts/export-knowledge-runtime.py --check --source-commit "$REVIEWED_BOOKS_SHA"
```

预览不会写文件；同一批再次执行不会重写。保持目录、稳定锚点和正文对应，已发布条目变化要另外人工审核，不能在增量导入时覆盖。知识包的维护不改创作程序、不动既有项目。单独审校基础 Markdown 后才使用 `python3 scripts/export-knowledge-runtime.py --refresh-baseline --apply` 更新清单，再使用 `--check` 校验。此工具不访问网络、不提交和不发布。


## 查阅原创对照

分别打开 [A 改编](A.json)、[B 资产](B.json)、[C 分镜](C.json)、[D 视频](D.json)，按稳定编号定位。相关内容在[影视改编参考册](../references/screen-adaptation-reference.md)和[设计参考册](../references/design-reference-library.md)。`example` 和 `counterexample` 来自发布清单固定版本中的原创教学说明。没写例子的条目只保留原做法，不从影视原文、资料摘录或视频中填充。匹配的例子只借写法，不是当前作品的剧情。

`python3 scripts/export-knowledge-runtime.py --refresh-examples --apply` 可补齐已公开的原创对照，不改变原方法、分类、条目数量与特效库，之后用 `--check` 核对。
