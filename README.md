# su686 四步专业制作知识库

按眼前的制作问题查阅。可跨库借用做法，也可自行设计。案例里的情节和设定只作示范，创作流程与交付格式由接入应用决定。

| 制作中遇到的问题 | 从这里查 |
| --- | --- |
| 哪些前因要留下，观众何时知道真相？ | [A 影视改编](references/screen-adaptation-reference.md#scenario-navigation) |
| 换了角度或光线，怎样认出同一个人、同一件道具和同一处场景？ | [B 资产设定](references/design-reference-library.md#route-b1) |
| 动作在哪儿发生，切镜后怎么接？ | [C 分镜与表演](references/design-reference-library.md#route-c1) · [跨镜连续](references/design-reference-library.md#route-c5) |
| 怎样把已定镜头写成能送拍的画面和声音？ | [D 视频执行](references/design-reference-library.md#route-d1) |
| 什么在变化，怎样变化，最后留下什么？ | [招式、场景与纯特效](knowledge-runtime/fantasy-moves-index.md) |

借用特效时看媒介、过程和结果。不能只按名称套用，也不为原作增添能力。

## 本地查阅

在仓库根目录用 Node.js 查看分组，按适用场景挑选，再用编号读单条。以动作接镜为例。

```sh
node scripts/reference-reader.mjs routes C
node scripts/reference-reader.mjs list c2
node scripts/reference-reader.mjs read c2 cut-through-action-or-result
```

## 应用读取与维护

按[运行数据与兼容说明](knowledge-runtime/README.md)从同一提交校验双清单，读 V2 索引和所需正文。V1 八份载荷和原则文件保持冻结。

这里只维护知识和索引，不提交付费生成。[旧版 Skill、模板与 H3 框架](https://github.com/su2517108202-blip/su686/tree/395a238974705a7aaeaf32e73a96057772f368f7)仅供追溯。

[许可](LICENSE)
