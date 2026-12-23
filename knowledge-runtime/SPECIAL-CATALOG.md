# 专项知识库｜重做版

现行专项从头整理。分开解决三个问题：

- **招式**：观众怎么认出一种力，看到它作用在谁或什么上，出手与结果怎样连起来。
- **场景**：异象怎样改变空间、光和深度。不需要给每种天地现象都配施术者。
- **纯特效**：发光体、介质和真实受光怎样分层。同一个场面可以借火焰、折射、烟、水等手法，但不能套用另一场戏的动作和能力。

每条给适用场面、第三步可排演的动作与机位、第四步可直接借用的画面语言，以及何时不该用。先看形态与运动，再给反照、强拍、收束；不把颜色名字、粒子数量或一串负面限制当作主效。只借视觉方法，不替剧情新增真火、伤害、角色、结果或能力。不是每个瞬间效果都要登记素材或挂图。

[招式](cases-moves.md) · [高武招式目录](high-tier-moves.md) · [场景](cases-scenes.md) · [纯特效](cases-effects.md)

当前正文及索引来自新库。案例编号在**同一发布提交**中稳定；重做前已冻结的任务继续读取各自的原提交，不会迁移到新含义。不在当前分支保留旧专项作为检索备用。常规四步案例继续独立维护。

## 当前分类统计

招式 481 条、场景特效 484 条、纯特效 483 条。场景以自然地貌、建筑城市和异空间为主，纯特效从光学、材质与动态形态分别解决镜头问题。各按作用和可见证据取用，不按名字选热闹画面，也不要将分类规模当成效果质量的保证。

## B90 新增专项资料依据

只提取各来源支持的物理现象和观察方法；镜头写法、虚构延伸均原创，并非实拍、模型使用或成片证据。来源链接留证据记录，不放进运行JSON字段。

- fx-1444：美国地质调查局（USGS）夏威夷火山观测站，原始现场影像 [Crustal foundering on surface Halema'uma'u crater lava lake](https://www.usgs.gov/media/videos/crustal-foundering-surface-halemaumau-crater-lava-lake)，说明热液覆过较冷熔壳、旧壳下沉；另一段现场热成像 [Thermal image sequence of summit lava lake motion](https://www.usgs.gov/media/videos/thermal-image-sequence-summit-lava-lake-motion) 表明暗壳板块间的热裂隙、板块漂移、分合。借用点是覆没范围、暗壳退出和亮熔面暴露。与 fx-1329 区别：1329写坡面既有外壳裂缝开合，此条写液面独立浮壳被流体覆盖、下沉，板片消失且其他片仍可见。反例：固态岩壁、无熔湖浮壳的火焰场景；不可推断爆发。
- fx-1445：美国国家气象局 [Kelvin-Helmholtz glossary](https://forecast.weather.gov/glossary.php?word=kelvin-helmholtz)，明确风速切变与卷浪形态相关；NOAA 物理科学实验室 [Image Archive](https://psl.noaa.gov/data/image_archive/) 的稳定层结界面云波资料显示与海浪外形相似、但机理不同。借用点是并列卷峰与连续云带、云卷与地面分层；区别于 fx-1359 荚状云的站定层缘补消及 fx-1375 背风坡云瀑的越山下淌。反例：普通积云、直立风柱或与云不相连的地面龙卷。
- fx-1446：哈佛自然科学课堂演示 [Chladni Plates](https://sciencedemonstrations.fas.harvard.edu/presentations/chladni-plates)，演示砂在振动板低振动区聚成模式线；科罗拉多大学博尔德分校物理实验 [Chladni Figures](https://physicslabs.colorado.edu/demos/oscillations-and-waves/instruments/resonance-in-plates-bars-solids/chladni-figures/) 展示板形、频率对模式变化的影响。借用点是实粒迁位，低振区积砂、板形与支点共同约束图案；区别于 fx-1426 两列可见波列交汇出现亮暗瓣的叠加和 fx-318 共振显现灵相内部结构，本条不写光干涉或骨架、不是新法阵。反例：没有实板和砂粒的悬空声波；不能凭声振赋予攻击效果。

## B91 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1447（场景）｜冷夜冰晶灯柱
- NOAA National Weather Service, *Notable Weather Events of 2014*, https://www.weather.gov/cle/event_notable_2014 — 实际天气事件中记录灯柱是空气中的板状冰晶反射灯源而在光源上方或下方形成的竖光；来源可以是街灯、车辆灯、月光。
- NOAA NWS, *The Four Seasons, Winter 2020–2021*, https://www.weather.gov/media/btv/Newsletter/The%20Four%20Seasons%20Winter%202020-2021.pdf#page=6 — 光源、悬浮晶片与观察者的关系；不是实体上行光束。
- NASA Science APOD, *Light Pillars over Inner Mongolia*, https://science.nasa.gov/image-article/apod-2024-march-4-light-pillars-over-inner-mongolia/ — 实景图对应冷天邻近地面灯反射形成多色光柱。
- 原创场景与散薄、亮灭过程为基于反射机制的视觉演绎；不宣称实拍验证。区别于 fx-1305 幻日的横向亮斑，fx-1289 极光本身发光，fx-1140 已有移动发光柱掠过材质，及 fx-1391 穿孔云底冰晶垂纹。

### fx-1448（纯特效）｜独立异周期悬摆列
- Harvard Natural Sciences Lecture Demonstrations, *Pendulum Waves*, https://sciencedemonstrations.fas.harvard.edu/presentations/pendulum-waves — 实验展示独立、长度递增的十五个摆以不同周期运行，相位差可形成视在行波、驻波和交替重合图案，建议自上方或沿装置观察。卡片不照搬实验尺寸、周期或摆数，写法为原创并限定周期配置。
- 区别 fx-1216 相连串珠受力沿链传播、fx-1284 钟群受风错时摆动；本条不是逐级受力，而是彼此独立振子间因周期变化造成的视觉形态。
