# 专项知识库｜重做版

现行专项从头整理。分开解决三个问题：

- **招式**：观众怎么认出一种力，看到它作用在谁或什么上，出手与结果怎样连起来。
- **场景**：异象怎样改变空间、光和深度。不需要给每种天地现象都配施术者。
- **纯特效**：发光体、介质和真实受光怎样分层。同一个场面可以借火焰、折射、烟、水等手法，但不能套用另一场戏的动作和能力。

每条给适用场面、第三步可排演的动作与机位、第四步可直接借用的画面语言，以及何时不该用。先看形态与运动，再给反照、强拍、收束；不把颜色名字、粒子数量或一串负面限制当作主效。只借视觉方法，不替剧情新增真火、伤害、角色、结果或能力。不是每个瞬间效果都要登记素材或挂图。

[招式](cases-moves.md) · [高武招式目录](high-tier-moves.md) · [场景](cases-scenes.md) · [纯特效](cases-effects.md)

当前正文及索引来自新库。案例编号在**同一发布提交**中稳定；重做前已冻结的任务继续读取各自的原提交，不会迁移到新含义。不在当前分支保留旧专项作为检索备用。常规四步案例继续独立维护。

## 当前分类统计

招式 500 条、场景特效 527 条、纯特效 545 条。场景以自然地貌、建筑城市和异空间为主，纯特效从光学、材质与动态形态分别解决镜头问题。各按作用和可见证据取用，不按名字选热闹画面，也不要将分类规模当成效果质量的保证。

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

## B92 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1449（场景）｜腐枝发状冰
- Hofmann, Preuss & Mätzler (2015), [Evidence for biological shaping of hair ice](https://bg.copernicus.org/articles/12/4261/2015/index.html), *Biogeosciences* 12, 4261–4273. 实验与观察表明冰发在适宜温区的腐朽阔叶木形成，真菌生物活动对冰发形态必要，冰分离驱动冰的形成，并非真菌产冰热量驱动。
- EGU 原研究发布：[Fungus shapes hair ice](https://www.egu.eu/news/180/fungus-shapes-hair-ice-researchers-identify-fungus-responsible-for-peculiar-ice-filaments-that-grow-on-dead-wood/)；描述湿冷林中极细、似发纤维的冰与木孔关联。原创镜头据该形状及发生条件设计；光照融化是按剧情已有时间经过的视觉推论，不冒充成片验证。
- 区别 fx-1378 薄海冰晶羽，fx-1306 过冷液体触点扇晶，fx-023 窗面树状冰晶：本条是腐木表面水分及特定真菌相关的根附密集长纤细冰丝，而非海冰结晶、液面锋线或玻璃霜。

### fx-1450（纯特效）｜驻声场节点悬滴
- Caltech Undergraduate Research Journal, [Acoustic Levitation for Terahertz Spectroscopy](https://curj.caltech.edu/2020/06/22/acoustic-levitation-for-terahertz-spectroscopy-optimization-implementation-and-application/)；实验图8记录多个不同节点悬浮一、二和三粒液滴，证实可见的分层停位关系。
- University of Memphis Department of Physics and Materials Science, [Acoustic Levitation](https://www.memphis.edu/physics/demonstrations/acoustic_levitation.php)；站波声辐射力与物体重量相抵托浮小物体。Illinois Institute of Technology [Acoustically Levitated Liquid Droplet](https://www.iit.edu/events/acoustically-levitated-liquid-droplet)；稳定悬滴仍有细微多方向运动。仅借现象，由原创示例组织视觉，不保证普通声场、任意尺度能做到。
- 区别 fx-1446 实板低振动区砂纹、fx-598 虚构滴声无实际液滴及 fx-1448 独立悬摆相位形态：本条为有既定声场托浮微小物体、在若干实空间位置稳定悬住的独立现象，不是实板上聚粒，不是声尾，也不依赖悬线。

## B93 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1451（招式）｜叠柔膜承接
- Courbin & Stone (2006), *Impact, puncturing, and the self-healing of soap films*, Physics of Fluids 18 091105, https://www.princeton.edu/~stonelab/Publications/pdfs/From%20Howard/PhysicsFluids/CourbinStonePosterPhysicsofFluid06-SoapFilms.pdf 。原研究图2/3展示液滴或小球使液膜局部拉伸、穿越后复原；图4为小球依次经过多层液膜，部分运动能量被耗散，最后停在一层。上述证据仅支持实验条件下的可见外形与前后状态，虚构种核及承托法术写法为原创，不宣称任何尺寸的实物或虚构设定能按现实实验推导。
- 区别 fx-004 单穹膜受重及回稳、fx-1052 发光液膜受拉后留下破口、fx-1341 相贴两水膜囊的共同接面；本条是同一物件按原设逐个接触并穿过分离膜层，上一层复原而真正承托者持有物件，非破障、反弹或双囊接面。

### fx-1452（场景）｜黏流回卷落纹
- MIT Non-Newtonian Fluid Dynamics group, [Viscoelastic jets](https://web.mit.edu/nnf/research/phenomena/viscoelastic_jet.html)；研究组说明高黏度液流撞及固体表面能够连续变细并发生卷曲，网页附实验图像和视频示例。
- MIT News, [Boiling down viscous flow](https://news.mit.edu/2015/predict-patterns-viscous-fluids-0423)；研究人员第一手访谈与研究发布，概述实验及模型显示运动承面减速时，特定黏性液流可从直线落纹转成波浪和回卷，取决于相对运动及流体曲率。不复制研究示例，不给工程参数，原创工艺台视觉写法不是实拍验证。
- 检索现库黏液、黏稠、黏丝、蜂蜜、液绳、糖浆、流体盘绕等，未见同一机制。与 fx-1365 停风复风引发既有飘絮沉散及复卷、fx-1076 风退薄尘露出矿皮已有纹不同，此条以连续液流在运动承面形成并保留实际沉积纹为关键，不写空气携带的自由颗粒或预存纹样露出。

淘汰候选：彩色多灯影与 fx-650 相近；热空气折射与 fx-402、fx-989、fx-1034 相近，避免同义增补。

## B94 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1453（纯特效）｜尘旋扫尘留痕
- NASA/JPL, [Dust Devil Tracks](https://www.jpl.nasa.gov/images/pia19437-dust-devil-tracks/)：任务实际观测图像，暗条记录尘卷风触及表面而带去松尘，露出较暗的底面；NASA [Dust Devil Dance](https://science.nasa.gov/photojournal/dust-devil-dance/) 实际轨迹可见绕转及交叠；[Bright Dust Devil Tracks](https://science.nasa.gov/photojournal/bright-dust-devil-tracks/) 反例说明底面也可能比覆尘亮，不应固定所有尘痕为暗。原创虚构写法并非实拍，不扩张原设能力。
- 全库检索尘旋、旋风、沙柱、扫尘、轨迹、暗线、底色等；区别 fx-414 尘旋枕谷（尘自身外形和散去后空穴），fx-1076 风退薄尘露出已有矿面纹理（非追随旋风轨迹形成新露底路径），fx-1434 水龙卷（接水飞沫和漏斗，不留下清扫痕迹）。本条关键为风柱接地路径成为自身持久的表面记录，颜色由覆尘与底面决定而非光效固定。

### fx-1454（场景）｜辫状河分汇
- USGS, Leopold & Wolman (1957), [River channel patterns: Braided, meandering, and straight](https://www.usgs.gov/publications/river-channel-patterns-braided-meandering-and-straight)；研究讨论河心沉积洲发展及水流进入侧翼水道；USGS [Find-A-Feature: Confluence](https://www.usgs.gov/educational-resources/find-feature-confluence) 明确描述因岛屿分隔的水道可在下游再次会合；[PROFESSIONAL PAPER 422-D](https://pubs.usgs.gov/pp/0422d/report.pdf#page=33) 原始研究配文说明多水道围绕冲积岛形成辫状格局。例中镜头、色泽、渡口为原创示例，不承诺所有河段形态、深度或流量相同。
- 全库检索分汊、辫状、沙洲、河心、河滩、河流相交等，区别 fx-378 埋沙洄汊（洲尖背面局部逆水及暗沟）及 fx-129 二河拒合（两股能量稳定隔开），此条核心为同一水系实际绕洲分开重汇、切换机位仍有同一地形定位，非逆流或水体对抗。

舍弃其他候选：鸟翼收合/展开制动与多个既有羽翼及翻身条目接近，未找到足以新增的独立证据；普通水道合流不添加独立条目，避免同义扩写。

## B95 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1455（招式）｜幕影斗偶
- UNESCO [Chinese shadow puppetry](https://ich.unesco.org/en/RL/chinese-shadow-puppetry-00421) 原始非遗档案：皮革或纸制彩偶，以杆操纵，背光透幕形成动态影像；制偶有多个活动关节并有同时操偶的技艺。Met [Chasing Shadows: Shadow Puppets Tell Tapestry Tales](https://www.metmuseum.org/exhibitions/listings/2014/grand-design/blog/posts/chasing-shadows) 表演者访谈说明透光染色材料、幕框、投影和操杆。原创虚构幕影对阵以这种明确的操控关系及连续关节轮廓为造型参考，不声称真实技艺具有法力、物理冲击或已证实生成效果。
- 全库查重皮影、操偶、关节、纸偶、影幕、投影等。fx-069 山脉外相借影重在山影成形；fx-1293 既有实体影从地面折立成界；fx-997 两门影相合重在空间投影折叠。此条关注同一幕面内两方各自关节与操控关系、影偶接点及可读结局，不将投影变成自由立体分身。

### fx-1456（纯特效）｜落衣显形
- 日本艺术文化振兴会、国立剧场 [Hikinuki / Bukkaeri](https://www2.ntj.jac.go.jp/unesco/kabuki/en/production/performance1.html) 官方演出教学含演出实例；Bukkaeri 是外层衣装上部退落后挂在腰间，用下层服装显露人物真实性格或身份的舞台方法。其[官方术语释义](https://www2.ntj.jac.go.jp/dglib/modules/kabuki_dic_en/entry.php?entryid=1260) 同样记载腰下留着原外层的外观变化。条目为原创影视写法，不将歌舞伎舞台技法视为幻想魔法证据，也不保证生成质量。
- 全库查重变装、外衣内衣、退落、伪装、真身、衣层等，跨 A–D 检索歌舞伎、早替、内外换装。区别 fx-006 砂衣换骨（外壳开裂后新形），fx-783 甲片折裙透缝（材料片材翻角），B reversible-coat-shared-seams（原衣翻穿），本条不破坏或消除外衣、不把内层露出视为光色替换，强调同一次身份揭示的前后可见连接。

## B96 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1457（招式）｜双龙逐珠
- Smithsonian National Museum of Asian Art [Dragon Dance](https://asia-archive.si.edu/learn/for-educators/teaching-china-with-the-smithsonian/videos/dragon-dance/) 官方教学附该馆 2014 民俗节浙江婺剧团演示，文字说明龙体多个连接关节、引珠的上下左右运动带动长龙波形，表演者需协调；Macao Cultural Heritage [Dragon Dance](https://www.culturalheritage.mo/%28X%281%29S%28vtiivkiqqv1s1tgtii23s4ka%29%29/en/detail/102242?AspxAutoDetectCookieSupport=1) 非遗档案说明持龙头、身、尾随引珠完成交叉、绕行等形态。新加坡国家图书馆 [Dragon dance](https://www.nlb.gov.sg/main/article-detail?cmsuuid=848b0702-f59e-4ab6-8dc7-3f7f218131b7) 资料补充双龙追珠、绕而不缠的表演形态。本文原创虚构场面从长身协调与引物变化提炼，不代表实际法术或已验证AI生成质量。
- 全库查重龙珠、龙首、舞龙、双龙、长身、龙形等；fx-980 云海龙形卷住赤火长鞭强调实际牵制缠绕；fx-1324 法龙停时强调法域刻度；fx-1433 金火苍龙与鳞墙交锋强调接触受火鳞片转动。该方法是两方长身追同一对象时分段跟随、轮廓和归属，不改变原作胜负。

### fx-1458（纯特效）｜透反现影
- Australian Centre for the Moving Image [Pepper's ghost effect, triangles, cyan and red](https://www.acmi.net.au/works/107655--peppers-ghost-triangles-cyan-and-red/) 2018 年 Taree Mackenzie 作品藏品及艺术家原话说明透明斜介质同时反射、透射光，将两图像合为可见幻景；The Children's Museum of Indianapolis [Pepper's Ghost](https://www.childrensmuseum.org/page/482) 馆方实际展览制作说明同一玻璃中同时看到传来的反射影像与背景。所写虚构光形只迁移可见机制，不等于实际体积成像或已实拍。
- 全库查重虚像、玻璃、幻影、透反、佩珀、反射等并检索 A–D。fx-1274 相向双镜强调层层映像渐暗，B glass-normal-and-anomalous-reflections 强调同一真实物正常/异常映像而非另处独立光形叠入背景；本条为独立两路光在同一介质和观察关系中重合并随源强变化退场。无证据时不增加此效果。

## B97 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1459（招式）｜合驭兽相
- Smithsonian Asian Pacific American Center 馆藏原始影片及说明 [Lion dancers from the Chinese Youth Club at a Double Ten (Taiwan National Day) festival in DC’s Chinatown, ca. 1968](https://learninglab.si.edu/resources/view/6955624) 记录二人分别操持狮首和后身、协调步伐与动作共同演绎一头狮。Smithsonian National Museum of Asian Art [Lion Dancing for Lunar New Year](https://asia.si.edu/whats-on/blog/posts/lion-dancing-for-lunar-new-year/) 原表演参与者 Michael Smith 亲述九人团队中两人分别扮头和尾，队员轮换各自职责，描述表演中的动物姿态和礼仪。两篇原资料均核实；本文仅从共同操持和整身姿态应答迁移至原创虚构视觉场景，不声称真实舞狮具有法力，不搬用文化寓意，不提供现实武术训练或危险动作指导。
- F 全库检索狮与首尾操持、A–D 检索双人操持、同一兽体等；区别 fx-1457 双龙逐珠（两条长身主体各自跟随引珠及首身尾递进路径）、fx-1455 幕影斗偶（两位分别控制两具影偶）、fx-1086 青狮吹开空塔群（风作用于塔门），本条核心是两个已有操持者共同组织一具兽形前后段的姿态和回应，不是把舞龙方法换兽名。
- 另查雾旋环：与 fx-1442 气泡环翻卷上浮及同类旋环现有机制相近；风成雪卷已由 fx-1376 覆盖；不为了数量追加。

## B98 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1460（场景特效）｜灯内巡影
- Royal BC Museum [Chinese Freemason’s Lantern](https://royalbcmuseum.bc.ca/assets/2013-02-07-Tradition-in-Felicities-Backgrounder.pdf#page=1) 馆藏背景资料记录半透纸围合的六角彩灯、内层小骑者环行及原有局部装饰活动，现物受保护而不恢复实际运行。文化和旅游部文化传播网 [Chinese Colored Lanterns](https://en.chinaculture.org/2014-12/01/content_579132_2.htm) 说明苏州走马灯中内层剪纸图形围绕灯体巡行的传统。两原页已核对。仅迁移固定与活动部分的可见空间组织，原创戏台例不是原馆藏复原、不是操作教程，也不声称AI已经生成合格效果。
- F全库检索灯罩、走马灯、灯影、旋影和投影等；fx-1187 固定光的旋转遮挡片仅改变透光量，fx-1345 风机旋叶投影在坡面掠过为外部影子，fx-1293 影形从地面折立成界而非固定透光灯壁内的一组图案。此条核心是原有灯面逐面同组图形巡行与外框装饰位置不变。
### fx-1461（纯特效）｜观孔连帧幻动
- Science Museum Group 原馆藏 [Zoetrope strip: Seesaw](https://collection.sciencemuseumgroup.org.uk/objects/co8593659/zoetrope-strip) 记录筒内一列描绘连续动作不同相位的图带，转筒从侧面观孔观看产生循环动作；Tokyo Photographic Art Museum [Art Class Animation](https://magicaloop.topmuseum.jp/history_en.html) 馆方教学说明快速移动的相位图和观察小孔的相关条件；Veras 等作者 [The Silhouette Zoetrope](https://pmc.ncbi.nlm.nih.gov/articles/PMC5407514/) 原始实验论文展示不同剪影相位、遮挡窗口与观察到的动作并非实际实体的一种特定装置。没有将论文原型独有的大小、镜反等现象套给普通转筒。仅迁移通用离散图形与条件性运动错觉，未实拍，不指导设备制造或频闪设置。
- 跨库查重转筒、走马盘、西洋镜、频闪、观孔、分帧、图形连续动作；C s89-periodic-occluder-steady-source 讨论定光源的周期遮挡而非图形相位动画；fx-1448 独立摆球呈现相位行波为实体真实摆动，fx-1460 是完整图形沿实体环行路径依次经过灯壁，并非不同动作相位在同一局部形成连贯动画。因此两条不属同机制换名。

## B99 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1462（场景）｜移步合纹
- MAC VAL 艺术博物馆原展览资料 [Felice Varini](https://www.macval.fr/Felice-Varini?id_serie=10) 记录画在墙、窗和顶面上的作品跨实际室内深度展开，整合形状须由精确视点观察。[La maison rouge 展览档案](https://archives.lamaisonrouge.org/en/exhibitions-past-detail/activities/felice-varini-quatorze-triangles/) 说明作品基于建筑空间和材料选择观看点，从该点读出图形；[Christie's 委托作品原发布及艺术家说明](https://press.christies.com/felice-varini-disques-evides-excentriques-a-new-spatial-painting-created-for-christies-spaces-on-view-from-10-october/) 互证观察点改变时完整构形与碎片的关系。仅借视觉机制，不复制原作品，不声称真实建筑变化或AI已实拍。
- 查重 A–D/F，检索错视、变形画、视点、碎片拼合、柱镜、视差等，区别 fx-1278 圆柱镜将变形铺面图还原（反射媒介），fx-997 双扉折半街景（空间门中投影相接）及 B s98-trompe-loeil-knit-vs-physical-accessory（衣片错视平面装饰）。此条没有反射媒介或移动拼片，完整形状源于跨固定建筑承面的单一观察关系。

### fx-1463（场景）｜风行鳞幕
- Ned Kahn 艺术家原作品档案 [Articulated Cloud](https://nedkahn.com/portfolio/articulated-cloud) 记载由大量可随风运动的半透明白色方片构成建筑表层，固定金属空间框承担支持。[Children's Museum of Pittsburgh 原馆方资料](https://pittsburghkids.org/about/our-story/) 记录该作覆盖中央馆区作为风动艺术。[Pittsburgh 公共艺术导览](https://opapgh.org/wp-content/uploads/2020/08/OPA_ArtinPublicPlaces_Full_2016.pdf#page=86) 记录单块活动与光影变化，原创只迁移风动活动层与固定建筑的辨识，不是工程或安装方案，不保证实拍结果。
- 查重 A–D/F 风动幕墙、风、可动片、鳞片、风幕、阵列及活动网架；fx-765 受压羽片依次开合，fx-1053 法相光翼收合遮光，fx-1259 两层细网错位游移纹，fx-1370 镜群承火流依次偏转均与建筑固定网架上的局部风动外皮不同。原风响应与独立片位置才是本条核心，不把风格颜色换皮当增量。

## B100 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1464（场景）｜取物止步
- Kyoto National Museum 原馆藏 [Karakuri Doll (Automaton), Tea Server](https://knmdb.kyohaku.go.jp/eng/31019.html) 记录江户时期机关偶运杯、头部随行进而动、空杯放回后转向返程。日本国立文化财机构 ColBase 的 [Japan Search 同馆藏条目](https://jpsearch.go.jp/item/cobas-171924) 日文解注明托盘置杯出发、客人取杯时停步、放回后归返。Japan Tourism Agency 官方 [Karakuri Exhibition Hall](https://www.mlit.go.jp/tagengo-db/en/R1-00942.html) 原网页同样说明其放杯前行、取杯停步。网页均实际打开核实。只迁移可见取放与行动状态因果，不复制馆藏造型或提供机关制造方法，原创场面未实拍。
- 全 F 与 A–D 检索茶运、机关偶、杯盘、承托取放与停止返程。旧 fx-1381 是杯底水迹，fx-1455、1459 分别是双方独立幕影操持和双人共控兽相；一般道具交接条目记录握持状态而非取放造成独立机关侍者的有限行止，故不属于同机制换名。

### fx-1465（场景）｜阶盏循环
- 艺术家 Tony Bloom [Waterwork 原作品档案](https://tonybloom.ca/portfolio/waterwork/) 实际打开核实，说明上层装置受注水倾转，向下层排水后恢复，图示两层处于不同的排水与重蓄阶段。King County 公共艺术机构 4Culture [Donald Fels: Water Plant](https://www.4culture.org/public_art/water-plant/) 原作品介绍同样记载独立承水构件渐满、倾注和复位。仅迁移真实画面可见的两层接力水量、落点及动作先后，不直接复刻原作品或宣称已验证生成质量。
- F 与 A–D 检索蓄水倾转、排水复位、翻斗、容器重心和上下层；fx-298 是水面承托实体后局部凹陷溢流、fx-526 是整体海面倾斜与回正、fx-1271 屋棚积水改变柔性棚面。此卡重点为两个既有承水单位之间交接水量及各自回稳时序，不同于单整体倾斜或风动幕片。

## B101 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1466（场景）｜夕照金瀑
- 美国国家公园管理局 [Horsetail Fall](https://www.nps.gov/yose/planyourvisit/horsetailfall.htm?pubDate=20250217) 现场原档及配图已实际打开。落日逆照时真实水瀑可呈橙色；必须有瀑流和清晰光路，甚至少量薄云或霾也可能令其减弱消失。仅迁移可见自然条件、水流持续和颜色变化的关系；不直接使用其照片或影片，不宣称本例已实拍。
- 全F及A–D检索瀑、落日、夕阳、火瀑、瀑金红。fx-1164 是地热水阶薄矿膜的色温，fx-1396 是水击曲坡展开扇形水幕，fx-1080 是发光裂谷照岩层；均非低日逆照让正常水瀑产生暂时火状错觉。

### fx-1467（纯特效）｜海冰盐流管
- Testón-Martínez 等，实验论文 [Experimental modelling of the growth of tubular ice brinicles from brine flows under sea ice](https://tc.copernicus.org/articles/18/2195/2024/index.html)，The Cryosphere 18（2024），DOI 10.5194/tc-18-2195-2024。已打开正文，图1–2为自然海冰下冰管及机制，图4–5、7–9记录冷流外围先形成薄壁、增长和加厚，图3为窄空间不能形成正常管形的反例。仅移用其可见空间关系与过程，不抄实验参数或使用受限素材；无实际生成或成片验证。
- 全F及A–D检索冰下、海冰、冰锥、冰管、空心结晶、盐流、卤水。fx-1378 为薄冰表面向上生长的霜花，过冷水接触既有晶面扇形冰花为液面触点平面扩展，并非冷盐流外围三维中空冰管向下持续生长，故不同。另查卷浪状风切云已存在fx-1445、磁响应液面尖峰已存在fx-1291，明确剔除而非同义重发。

## B102 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1468（纯特效）｜高空红色精灵
- NASA Science [A Gigantic Jet Caught on Camera](https://science.nasa.gov/science-research/heliophysics/a-gigantic-jet-caught-on-camera-a-spritacular-moment-for-nasa-astronaut-nicole-ayers/) 原始机构观测与项目科学说明已打开：红色精灵常在雷暴高空独立出现，和云顶向上贯通的巨大喷流不同；[NASA SVS 2012原始拍摄说明](https://science.nasa.gov/svs/elusive-red-sprite/) 核实短至毫秒级。仅借鉴自然现象的可见高度、因果和闪现边界，未使用图像、未实拍。
- 已查全F及A–D：红色精灵、sprite、闪电、云顶、云上、高空、雷暴等；fx-1142 云内雷光显云体形态、fx-964 高空冰幕受落雷、fx-1061山缘绿色闪电非此类与云顶之间保留暗区的独立短辉。
### fx-1469（场景）｜深海有机絮雪
- NOAA [Snowstorm Under the Sea](https://oceanexplorer.noaa.gov/expedition-feature/19gulfofalaska-logs-aug1/) 原始2019年科考参与者说明及录像记录，及 [What is marine snow?](https://oceanexplorer.noaa.gov/ocean-fact/marinesnow/) 官方自然事实记录均打开，验证有机絮团下沉、团聚、生物利用、密度与海流影响。不复制原影像或正文，仅迁移水中三维颗粒的观察与灯光关系；未实拍。
- 全F及A–D检索海雪、marine snow、海底浮粒、有机碎屑、下沉、滤食、悬浮颗粒等。区别于 fx-1231 流道荧光示踪的涡流和稀释、fx-1183 潮水浮藻发光、fx-1390 空气中雪烟、既有水底泥沙和碎屑受力；本条是沉降有机团粒作为原生水下环境层次，不靠搅起底泥或自发光。

## B103 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1470（场景）｜间歇同步萤群
- 国家公园管理局与研究团队 [Synchronic Firefly Research at Congaree](https://home.nps.gov/rlc/ogbfrec/synchronic-firefly-research-at-congaree.htm) 原始现场研究说明已打开，第27、37、43–54行明确 Photuris frontalis 群体持续节律而个体轮流暂停并重返同步。仅迁移具体可见行为，不复制图片、原文，不宣称已实拍。
- 全F与A–D检索萤火、萤光、生物发光、同步闪、群体同步、连续闪等。fx-1028是雪原封萤火环，fx-1187为遮光片产生周期半影，fx-1010等光点不涉及独立生物间歇同步进退；本条不同于普通闪烁，不写整体齐明齐暗。
### fx-1471（纯特效）｜珠链上跃弧
- 原论文作者John Biggins署名的剑桥大学Cavendish物理系研究报告 [Unravelling the Chain Fountain](https://www.phy.cam.ac.uk/wp-content/uploads/2025/03/cavmag-14.pdf#page=12)，已打开报告第12页，说明连续珠链落向低处时先拱过供给口及承托给予反作用的解释，并附研究现象照片。仅迁移运动形态及物量连续关系，未重现实际装置、不复制影像。
- 全F与A–D检索链泉、链条喷泉、链珠、供给口、链节、容器、落链、弧顶等。fx-1216密集悬珠串传递脉冲有相位差、fx-1267神鲸腹下悬珠由气流托成弧、fx-1335金属链传力亮点迁移，非同一连续珠链从容器逐节跨弧落地；泥泡候选与fx-1209重合而弃。

## B104 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1472（场景）｜卡门云涡列
- NASA Earth Observatory 原始卫星观测说明 [Atmospheric Vortices near Guadalupe Island](https://science.nasa.gov/earth/earth-observatory/atmospheric-vortices-near-guadalupe-island-987/) 已打开，265–269行确认高岛下风交错双列涡、云层可视化的涡芯及其向远方传播后趋弱。仅迁移视觉结构与空间关系，不复制原图或原文，未实拍。
- 查F全库与A–D相关正文：fx-1359固定荚状云、fx-1375山地溢云雾瀑、fx-1390旗形雪烟、fx-1445风切卷浪云、fx-1152双谷交汇均不是岛后成列反旋并渐弱的低层云涡。fx-031云帆遮露与fx-035风幕也不具本机制。
### fx-1473（纯特效）｜玻璃泪滴速裂
- 研究者Srinivasan Chandrasekar的一手回顾与高速摄影说明 [17th-century mystery solved: Prince Rupert’s drops](https://engineering.purdue.edu/IE/news/2022/chandrasekar-coe-blog) 已打开，133–143行。1994原论文摘要 [The explosive disintegration of Prince Rupert's drops](https://www.tandfonline.com/doi/abs/10.1080/01418639408240284) 检索结果可读，直开受限；研究者本人说明已完整核证。只迁移特定材料已有裂纹前缘方向、快速分叉和整体细碎，拒绝任何实物制作或破坏指导，不复制图片或原文。
- 查F全库与A–D相关关键词玻璃尾、玻璃滴、残余应力、细尾、粉末、鲁珀特等，无同义条目；已有一般玻璃裂纹、遮罩破碎、冰裂范围等并非具特殊残余应力的泪滴形透明玻璃的贯入速度与整体崩解。原创教学例未实拍。

## B105 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1474（场景）｜浅水薄冰推石及新泥痕
- NPS发布的研究者本人观测报道 [Mystery Solved Mysterious “sailing stones” of Death Valley seen in action for the first time](https://www.nps.gov/deva/learn/news/racetrack.htm) 已打开，25–34行证实罕见的浅水、薄冰、晴日碎裂浮板、轻风驱动挪石、露出水面且不被冰抬起、软泥留痕与多石同步移动；远看极慢，静止参照特别重要。原型研究没有观察到最大石块的实际移动，故不夸成巨石通用。仅迁移视觉结构，不复制图片或原文，未实拍。
- 查完整F库相关关键词与语义：fx-1374 湖岸冰堆是浮冰自身积聚上翘，不是薄浮板推挪裸石；fx-1435 湖床泥裂积雨是静态裂隙积水，不是石块随冰缓慢移位留下成组泥痕；fx-1363 河道潮涌已覆盖涌潮，舍弃此轮涌潮候选。
### fx-1475（纯特效）｜冰内滞留气泡
- USGS原始科考照片及说明 [Methane bubbles trapped in thermokarst lake ice](https://www.usgs.gov/media/images/methane-bubbles-trapped-thermokarst-lake-ice) 已打开，8–17行确认冬季气泡陷于热融湖的冰中；同机构实际科考报道 [EROS Aids in Surveys of Greenhouse Gas-emitting Arctic Lakes](https://www.usgs.gov/news/eros-aids-surveys-greenhouse-gas-emitting-arctic-lakes) 8–14行确认可从透明冰下观察不透明圆斑。仅迁移固体内部静态圆斑的视觉与观察层次，反光视差为原创表现建议，不复制图或文字、不涉及气体处理或点燃、不声称实拍。
- 查F全库关键词冰泡、冰下气泡、冻湖、气泡封存、圆斑；fx-020 冻湖底古城显现属于透视显形非冻冰内气泡；fx-1306 接触结晶为动态冰花；fx-1378 霜花在冰表生长；fx-1392 盐壳水镜与fx-1467 冰下冷盐流外围中空冰管均不同。另查双折射发现 fx-1275 已覆盖故弃。

## B106 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1476（场景）｜深海高盐水聚成水下湖
- NOAA 2018 实际下潜原始科考日志，科研人员 Adam Skarke [A Waterfall Under the Sea](https://archive.oceanexplorer.noaa.gov/okeanos/explorations/ex1803/logs/apr27/welcome.html)，66–74 行：深海底低洼浓盐水、白色贝壳、浅褐色斜坡及深色沉积条纹，明确区分观测流痕与推断流路；高密度卤水可沿海底流入地形洼地。另见 NOAA [Brine Pool 2014 expedition photo](https://oceanexplorer.noaa.gov/multimedia/daily-image-media-20200917/) 59–60 行和 [2017 expedition photo](https://oceanexplorer.noaa.gov/multimedia/daily-image-media-20200720/) 59 行，另一个池中岛屿、碳酸盐岩及池缘生物。只迁移嵌套液体空间和可辨流痕，非复刻影像，未实拍。
- 检查1475条原始库。fx-1059 地下盐海反灯影非海中分层，fx-1360 两河在同一水平汇口水色分界非密度使液体在海床低洼保持独立层，fx-1467 冷盐流结冰管非浓卤水聚池。现有雪卷已由fx-1376覆盖，弃掉此轮雪卷候选。
### fx-1477（纯特效）｜色素波在体表分区传播
- 研究团队第一手发布 [Passing clouds in cuttlefish](https://www.mpg.de/8336540/colour-waves-cuttlefish)，116–125行说明体表色素细胞、暗带叠加静态底纹、四个传播分区及独立方向；同时工作的分区同拍同步，功能仍不明。原始论文 Laan et al. 2014 [Behavioral Analysis of Cuttlefish Traveling Waves and Its Implications for Neural Control](https://www.sciencedirect.com/science/article/pii/S096098221400743X) 摘要及讨论公开索引可核相同机制，DOI 10.1016/j.cub.2014.06.027。PubMed索引可见研究摘要，直开浏览器验证 https://pubmed.ncbi.nlm.nih.gov/25042589/ 。原研究和实验者官方报告互证。仅迁移体表非发光色素变化、稳定底纹及运动方式为原创数字视觉示例。
- 查全1475条体表、皮肤、色素、乌贼、变色龙、暗带、色带、行进纹、波形等关键词。fx-1307 虹膜符辉随瞳孔收放、fx-1448 悬球物理摆动产生群体行波错觉、fx-1440 已绘荧光暗纹由外部激发可见均不同；不是实体、照明变化或发光纹。

## B107 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1478（场景）｜蜂窝风化岩
- 美国 NPS 原始现场地学记录和图片 [Tafoni](https://www.nps.gov/articles/tafoni.htm) 21–32行：垂直/倾斜面成簇孔洞、风化形成较硬间带、不同胶结部位产生局部凹穴。另见 NPS 管理地貌说明 [Tafoni Boulder](https://www.nps.gov/places/tafoni-boulder.htm) 21、31–34行，花岗岩盐蚀造成硬壳、拱和窗。迁移形态、固定岩肋和空间遮挡到原创虚构镜头；不声称风化真实拍摄或单一成因覆盖所有岩体。
- 全1477条查蜂窝、蜂巢、风蚀、孔窝、密孔、麻孔、风化、岩壁等；fx-1181 为峡谷水雾柱光分温，fx-1389 为柱状节理岩壁，fx-358 为砂堰剥席等，非蜂窝风化留下相间硬岩肋和洞深。
### fx-1479（纯特效）｜日缘短绿闪
- 欧洲南方天文台 ESO P. Horálek 原始序列摄影 [Green flashes at sunset over Paranal](https://www.eso.org/public/images/2015_01_26_paranal_green-cc/) 1–8行：14张末段上缘的连续观测，暖片与从黄色转鲜绿色的另一薄片，温层折射导致日轮形态变化；NASA [A Green Flash from the Sun](https://science.nasa.gov/image-article/apod-2000-may-07-a-green-flash-from-the-sun/) 解释低远地平线短秒级可见而太阳本体未变色。原创虚构迁移未实拍，不另推荐真实观日方法。
- 全1477条查绿闪/日缘/日盘/太阳与绿色/日落/折射，fx-1061 山缘绿色闪电、fx-402 热浪裂光、fx-1089 白崖改变日落视野、fx-1466 逆照火瀑均与末片日缘的折射色分离不同。
- 本轮另查美国 USGS/NPS 泥锅及 Scripps 浮游生物受扰发光；fx-1209 与泥泡喷口同机制，fx-1151、1183、1292、1393已覆盖海湾浪脊/桨尾发光，因此弃掉两个重复候选，不凑数。未找到独立招式类依据，未补招式。

## B108 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

### fx-1480（场景）｜冰川融水竖穴
- NASA IceBridge 原始航拍记录 [Chutes and Fissures in Greenland](https://science.nasa.gov/earth/earth-observatory/chutes-and-fissures-in-greenland-85858/) 269–273行：2015年5月6日Ryder冰川冰磨及其作为表面融水进入冰下的通道；[Moulin on Ryder Glacier](https://airbornescience.nasa.gov/image/Moulin_on_Ryder_Glacier) 原图说明水从冰面沟槽进入洞；NPS [Anatomy of a Glacier](https://home.nps.gov/glba/learn/nature/anatomy-of-a-glacier.htm) 冰磨与冰裂缝区分。仅借观察事实和通道遮挡逻辑，原创画面未实拍。
- 查全1479条：fx-1346冰穴顶窗透光、fx-1195黑火山沙地面融雪低沟、fx-1421红土沟汇水、fx-162虚构阵体穿城心竖井，均不涉及冰川原生融水进入贯冰竖穴和未知洞底的同一关系。
### fx-1481（纯特效）｜乳状云云腹
- NOAA [Weather Glossary: M's](https://www.noaa.gov/jetstream/appendix/weather-glossary-m) 138–139行形态及天气关联，NOAA [Types of Clouds](https://www.nesdis.noaa.gov/about/k-12-education/atmosphere/types-of-clouds) 乳状云可附着在多类母云底部。原事实只支持袋状云腹与母云关系，不因其外观推断雷暴强度；原创侧光与镜头未生成。
- 全1479条查乳状、乳房、袋状、云底下垂、云砧、圆钝云袋：fx-1391穿孔云下冰晶垂丝、fx-1434海面水龙卷、fx-1334云隙光与fx-1271柔性遮雨棚积水形变无同义。
### fx-1482（场景）｜饼状海冰
- NASA [Sea Ice](https://science.nasa.gov/earth/earth-observatory/sea-ice/) 308–310、416行粗糙水面圆饼浮冰与堆叠、碰撞结构及摄影图；海冰物理研究 [Physics of the Seasonal Sea Ice Zone](https://ntrs.nasa.gov/api/citations/20240008423/downloads/LRoachAnnRevMarSciPhysicsAcceptedA.pdf?attachment=true#page=8) 474–482、492–506行说明碰撞导致翘起边沿并随波浪运动，形成时间、合并条件有差别。只转译真实独立浮冰短时互动，不加快自然结冰或虚构必然永久骑叠。
- 全1479条查冰盘、圆冰、冰饼、雪筒、海冰及薄冰；fx-1378霜花生长、fx-1422平面海冰潮汐抬落、fx-1436冰川冰崩浮渣及fx-1475冰内气泡均异于冰饼碰缘和随波浪的独立浮动。
- 雪卷及钙华梯池研究因fx-1376、fx-1164已覆盖，弃两近义候选；没有证据独立的招式，不补招式。不使用私有项目资料，无实片与模型采用声明。

## B131 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

- fx-1483：碱湖退水显露水下成形的灰质塔群：加州州立公园《Geology of the Mono Basin》Tufa 段公开政府地质说明 https://www.parks.ca.gov/pages/514/files/MonoLakeFinalWeb2014.pdf#page=4 说明钙质淡水泉与碱水碳酸根相遇在湖中长期沉积成塔，水位下降后露出，露出后停止该种生长。州立公园自然保护区说明 https://www.parks.ca.gov/?page_id=514 复核。全文检索 tufa、Mono Lake、石塔、灰华、凝灰岩、钙华、碳酸钙、石灰岩及湖/泉尖柱矿柱岩柱等。近邻 fx-1164 地热梯池是流经阶壁矿膜显色；fx-1420 洞穴天窗浮尘是光束和石灰岩空间关系；无碱湖水下成塔与退水显露的同机制。写法的跨时显露固定塔体、近景湿干差与倒影系原创视觉迁移，不保证特定真实景区水色或实际水位变化。
- fx-1484：冷溪晶浆沿主水道堆积并在局部卡点滞留：NPS《Yosemite National Park Geologic Resources Inventory Report》 https://irma.nps.gov/DataStore/FileSource/Get/2188442?filename=yose_gri_rpt_view.pdf#page=53 明确瀑雾冰晶随流合为浆、局部阻滞累积成暂时堆积并改变水向；同报告页28说明近冰点湍流结细晶和实际安全风险： https://irma.nps.gov/DataStore/FileSource/Get/2188442?filename=yose_gri_rpt_view.pdf#page=28 ；NPS Frazil Ice https://www.nps.gov/yose/planyourvisit/frazilice.htm?vm=r 说明低温、较高水流下的瀑雾结冰并漂下溪流。全文检索 冰浆、frazil、针状冰、悬浮冰晶、冰晶溪流、雪泥、冰沙、冰泥、河水冰晶等；近邻 lift-trapped-material-delayed-release 为举重物时脚下雪泥被带起的释放；fx-1482 为圆饼海冰片独立抬落；fx-1306 为过冷水触结晶面的扩展冰花；无细冰晶浆顺溪聚散、局部卡点增厚和水缝绕流的组合。仅原稿指定阻滞才编写；原创数字例未实拍，不接触实地冰浆。

## B136 新增专项资料依据

仅为来源核证及原创场景方法，不代表实拍或模型选用。

- fx-1485：暮地入暗后高空夜光云仍呈银蓝波纹：独立复查 B135 五类全部 3900 条、3900 唯一稳定 ID，按现象专称、光照高度、时间与结果关系检索并计算全字段中文2–3字TF-IDF近邻。既有无夜光云／极地中层云；最邻 fx-1391 落日穿孔冰晶垂丝、fx-1479 末日缘短绿闪、fx-1305 幻日、fx-1289 极光帘、fx-941 冰湖倒影，均不等同于地平线外日光仍照高层冰晶云。NASA Earth Observatory《Another Lively Season of Night-Shining Clouds》（2020-07-09）https://science.nasa.gov/earth/earth-observatory/another-lively-season-of-night-shining-clouds-146950/ 正文 L270–274 及 AIM/CIPS 段，支持高层薄波状冰云于暮晓受已在地平下的日光、蓝白色及季节地点依赖；《Glow-in-the-Dark Clouds》（2016-12-02）https://science.nasa.gov/earth/earth-observatory/glow-in-the-dark-clouds-89203/ L243、268–272 明确非自发光，支持高层受光分层。NASA APOD 2019-06-26 https://science.nasa.gov/image-article/apod-2019-june-26-noctilucent-clouds-reflections-and-silhouettes/ L243–249 的原景说明验证云层、暗地景和湖面镜像关系，未下载/复制受版权照片。原创写法只调用原设云层、水域、观察方向、光角和时程，无自发光、添灾、规定时长或全场增亮；遮挡和水面倒影均以原场景存在为前提。各文字字段最长192字≤420，线索最长16字≤32；在独立临时目录为组合格式跑正式 fantasy_moves.published_video，旧1484+候选2全部1486条成功，此候选稿仍无正式编号。不代表实拍或实际模型应用。
- fx-1486：水下熔岩从暗玻璃壳的局部新口伸出圆鼓枕叶：独立复查 B135 全部3900条、3900唯一稳定ID，全字段现象专称、冷壳、岩浆入水与接合形态检索及中文2–3字TF-IDF近邻。无枕状岩／水下熔岩已有机制；最邻 fx-1329 坡向裂缝显热芯、fx-1444 熔岩湖浮壳覆沉、fx-411 坡面冷却玻纹、fx-1021 熔面硬化、fx-1389 海崖柱状节理，均非水下熔岩局部挤出新圆枕、表壳急冷而内部续鼓并保持各叶之堆积。USGS California Volcano Observatory《Don’t try to have a pillow fight with these pillows!》（2026-07-29）https://www.usgs.gov/observatories/calvo/news/dont-try-have-a-pillow-fight-these-pillows/ L7–16 图注及正文，验证遇水外壳快速玻璃化、里部膨胀、再次挤出并堆叠；NOAA PMEL NeMO《Pillow lava》https://www.pmel.noaa.gov/eoi/nemo/explorer/concepts/pillows.html L10–13，验证低挤出速率时形成球鼓、短管、擦纹、相连供给、独立堆积而非熔成铺面，也非中空；NOAA Ocean Exploration《Pillow Lava》2016马里亚纳实测图说明 https://oceanexplorer.noaa.gov/multimedia/edu-themes-vents-and-volcanoes-media-multimedia-pillow/ L58–63 支持新熔体穿过冷壳及擦纹形成。USGS James G. Moore原研究《Mechanism of Formation of Pillow Lava》（1975）https://www.usgs.gov/publications/mechanism-formation-pillow-lava L6–11 复核遇水冷凝成枕机制及原始观察边界。原创数字写法仅当已有活动过程才显新叶和局部暖亮，原设为凝固岩群则只呈静态，不虚构爆发或增灾，没有危险接近操作或新能力。各文字字段最长179字≤420，线索最长15字≤32；在独立临时目录为组合格式跑正式 fantasy_moves.published_video，旧1484+两候选全部1486条通过，此候选稿仍无正式编号。不代表实拍或实际模型应用。

## B137 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1487：水下仰视以斯涅尔窗内的压缩天景区别窗外全反射：独立读取B136 A677+B580+C601+D563+F1486=3907条且3907唯一ID，D的专项镜像未重复计数；对全文主要字段中文2–3字gram自建TF-IDF余弦检索并结合机制术语/语义复读。近邻fx-1155、fx-992为移动焦散，fx-1442为空心泡环，s70-camera-crosses-actual-water-surface为摄像机跨越真实水气介质交界，reflective-surface-local-glare为反光遮住线索，fx-688是水面反打顶面，fx-1217为波峰遮住水平入射束，fx-1247及fx-1439是导光板内全反射与刻纹/接触逸光；无相当于同一水下观察位内压缩水外天景和区外反映水下的相邻双视区。实际下载并读取David K. Lynch 一手原研究全文《Snell’s window in wavy water》，Applied Optics 54(4), B8–B11 (2015), DOI 10.1364/AO.54.0000B8，https://thulescientific.com/Snell%27s%20Window_AO%202015.pdf，PDF页1 Introduction、页2 Fig.1–3、页3 §3 Dark Region Around Snell’s Window，明确平水水下角视域约97度且与深度无关、低仰角天景折射压缩、波面可出现参差边沿/分离天景片/窗内暗斑、区外全内反射与水下照度关联；Optica官方研究说明 https://opg.optica.org/spotlight/spotlight-modal.cfm?id=301426 独立核摘要。USRA实际观测原摄影者说明 https://epod.usra.edu/blog/2014/06/snells-window.html L13–18核对云、日亮、波面不规则边沿与独立角视域。稿中区分角视域和画面宽度且条件限定清水、镜头仰视、原物存在及必要的水面波动；不是固定实体光圈、切镜滤镜、黑环或新增天空。场景、观察位和原照明均尊重原设，连续视效可直接复用而未实拍。字段最长208字、线索最长16字，各媒介/过程/结果2条。调用已发布官方fantasy_moves.published_video只读校验，旧1486加2条临时内存候选合计1488通过，无实际分配稳定ID或改仓。
- fx-1488：已有强多色性晶石随观察方向改变透过体色而非闪出彩虹：独立全文检查B136五类3907条且唯一ID3907，主要字段中文2–3字gram TF-IDF并逐条复读。最邻B s93-retroreflective-trim-source-observer回归反光、s101-angle-dependent-print-fixed-carrier角度变图印件、F fx-1275双折射偏移同标双像、fx-1157矿材厚薄透度、D layered-crystal-transit层间内部亮区传播；同样核fx-1200晶棱色散投纹、fx-646折返回彩边、fx-1230应力偏振彩纹、fx-1184薄膜干涉、fx-1441衍射角度显色、fx-1232有控制的透度变化与fx-416柱座投谱。均不等同于固定照明同一晶体在不同晶格方向上吸收差异导致的透过体色。独立核GIA Richard W. Hughes原研究 https://www.gia.edu/gems-gemology/fall-2014-introduction-pleochroism-faceted-gems L59–75 方向相关结构、偏振分量不同程度吸收、某些矿种肉眼可辨色差，L89–112 光路经不同刻面改向导致体色局部差异，实际晶石的验证与图示近似边界；GIA堇青石实物资料 https://www.gia.edu/iolite L27–49与L60–70，蓝紫和淡黄近无色体色及转向依赖。候选限定原资产存在且有确证强多色性、照明稳定、不同观察方向、刻面混合光路和回原向相同色态，不将某种材料颜色套所有透明物，不冒充彩虹色散/应力/主动灯色/新法术，保同一石体刻面包裹纹和镶边及原演员动作，符合专业可直接复用。字段最长194字、线索最长14字，各媒介/过程/结果2条；官方fantasy_moves.published_video只读校验旧1486加2条临时内存候选1488通过，未实拍、未调用付费模型，不分配正式ID。

## B138 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1489：残存照影法片重现同一虚像而缩窄可见取向：独立核对B137 raw A678/B582/C602/D564/F1488=3914条、3914唯一ID，未将D的镜像专项重复计数；自建中文2–3字TF-IDF全文余弦，另按全息/全像/存影/照影/残片/视角等机制检索。近邻s72-returned-object-incomplete-components为归还物缺件状态而非光像，s88-curved-transparent-optical-image-boundary为即时透镜折像，fx-1462多建筑承面纹段仅特定视点拼合，fx-1458是透反合成异处已有光形，fx-1262是柱纹板切换不同图像，fx-1274相向双镜多次反像；定向复读fx-149存影抽离、fx-283碑上受照旧影局部、fx-285双镜各有独立内容空缺、fx-1461旋筒相位图、fx-059实体碎片修复，均非分布式记录局部重现原尺度旧像且观察角/细节受限。实际打开Schnars、Falldorf一手原文https://www.light-am.com/en/article/doi/10.37188/lam.2022.028 （2022）L91–93,201–207,285–306，确认有限孔径分辨率下降及实验图8–10从同一记录边部读同一物不同小角度像；独立打开Ohio State托管Christopher Outwater、Van Hamersveld原著https://www.asc.ohio-state.edu/kagan.1/holography/links/book.html 第三章L257–267，明确同一旧物原尺度与观察窗缩窄以及部分部位不可视；UCSB Physics128原教材https://web.physics.ucsb.edu/~phys128/experiments/holography/HolographyFall06.pdf （PDF印刷页6，Activity I–II，本次网页提取L123–140，作者行号为另提取版）核视差、分布信息与破片观察边界。原虚构照影法器已具有分布记录、部分调用及原唤影动作才可迁移，不承诺任意残片全角度或恢复未记录信息，不新增真实制作参数、情节能力、隐秘事件或修复。场面具体可执行，原尺度深度与缺片物态都不变；原稿未实拍。字段最长203字、各线索最大15字及各2条；官方published_video临时内存校验旧1488+新2合计1490通过，无实际分配稳定ID或仓库修改。
- fx-1490：单面法带绕行一周使随面标记反向而轨路不断：独立核对B137全3914条/唯一ID3914；全文2–3字TF-IDF加语义复读及定向检索莫比乌斯/莫比厄斯/单面/不定向/半扭/定向翻转/一周两周复位等。近邻fx-1173是符叶绕自身轴的正反观察，fx-089空间闭环返同塔但不重置时间，fx-257朝向翻面反照，s88-two-sided-object-distinct-reader-knowledge是双面道具两人认知差，s89-one-sided-ability-traversal-reverse-position是同一界面两向穿过结果不同，fx-076同纹转移，s73-route-distance-not-site-relocation是路程改变但地物不移动，均无理想单面薄曲面同一中心线绕行后切向不变而横向翻转、再一周恢复的定向搬运。独立查UW–Madison原展项https://www.physics.wisc.edu/ingersollmuseum/exhibits/mechanics/mobiusstrip/ L30–49与79–88单面半扭连续性；Nykamp原互动稿https://cse-docker-mathinsight-prd-01.cse.umn.edu/moebius_strip_not_orientable L20–29逐圈沿带连续搬运法向反向；Open University原教学https://www.open.edu/openlearn/science-maths-technology/mathematics-statistics/surfaces/content-section-3.2 L195–216图56实际沿中心闭曲线搬运不对称标记，回到同位置时沿途方向仍同、横向已倒；Berkeley设计者https://people.eecs.berkeley.edu/~sequin/moebius/moebius.html The Moebius Property L24–33明确数学薄面与有厚度构筑物区别。候选局限原已有单面闭合、贴面标记与方向异象，不创造重力/空间门/传送或时间重置，不强迫第二圈，真实前进轴与人物/环境固定参照保持，描述背向是局部朝镜方向而非另立第二面。只提供数字虚构画面，无现实制作或实拍。字段最长228字、线索最长16字及每类2条；官方published_video临时内存校验旧1488+新2合计1490通过，无实际分配稳定ID或改仓。

## B139 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1491：同高密林的冠羞缝随风微合又显露互补冠缘：Putz 等1984实地论文（静风互补、风中相碰、并非唯一机制、漏光条件）https://repository.si.edu/bitstream/handle/10088/17792/serc_Putz_etal_1984_AmMidlNat_112_24_28.pdf ；van der Zee 等2021原论文（表面三维互补）https://pmc.ncbi.nlm.nih.gov/articles/PMC8557382/ ；Markham 与 Fernández Otárola 2020真实研究数据 https://datadryad.org/dataset/doi%3A10.5061/dryad.34tmpg4hk 。独立全库3924唯一ID逐字检索、2/3-gram两套TF-IDF及实际最近邻fx-1256、fx-1210、fx-359、fx-1347等已人工对照，不重复，场景写法合格。原作者已将第三项作者姓名纠正为出版商及原始数据共同确认的 Mauricio Fernández Otárola，复核仅修改该姓名，正文SHA不变，来源SHA更新；证据可核 https://onlinelibrary.wiley.com/doi/abs/10.1111/btp.12877 。
- fx-1492：封闭长湖单节点涌荡时两端水线反相往复：Greeson 1971 USGS 72-139 正式原始湖泊水位观测 p60/对应PDF75页显示单节点纵向振荡约2.4小时且两端分属升降、两岸幅度可不同，实际下载核过PDF https://pubs.usgs.gov/of/1972/0139/report.pdf ；NOAA驻波机制和时间尺度 https://oceanservice.noaa.gov/facts/seiche.html ；USGS码头2021-06-13全天实际厘米级水位重复曲线 https://www.usgs.gov/media/images/plot-yellowstone-lake-level-june-13-2021-showing-a-repeating-seiche-wave 。独立全3924唯一ID全文2/3-gram TF-IDF与关键词，近邻fx-321、fx-1483、fx-422、fx-1180、d-continuation-fluid-rest-respects-wet-dry-line、receded-waterline-wet-mark、fx-976机制不同。正确区分湖盆反相驻波与单向水量变化、局部波形叠加，不缩短真实周期、仅按已有时序显示。用正式手册渲染器对旧1490条和新增2条只读合并校验，1492行的固定schema、名称/别名唯一性和线索格式均通过；不宣称实际模型选读或实拍。

## B140 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1493：固液折射率选择性匹配使透光与侧向散射呈异色：独立核实庆应义塾大学作者原文摘要及2022年完整出版信息 https://www.keio.ac.jp/en/researcher/100011406/published-papers/ （原论文记录L198–207：开孔聚合物膜浸液后选择透过匹配波段、散射产生色彩，温度及固液折射率可改变匹配颜色）；ACS原摘要 https://pubs.acs.org/doi/abs/10.1021/acsapm.2c01230 及庆应原论文记录 https://keio.elsevierpure.com/en/publications/control-in-coloration-and-estimation-of-the-refractive-index-by-p/ 的检索内容一致；另Friedrich-Alexander大学作者论文原PDF https://open.fau.de/server/api/core/bitstreams/eb9c83d1-c5d4-48f2-afdd-4c20837c4857/content （Fig17、Fig22–24、结论）核实粒填固液材料光源轮廓在相应光路下为匹配波长的色彩、散射与源距及观察方向有关，机构原始摘要 https://cris.fau.de/publications/200854738/ 同证。原稿将色例与真实材料结果区分，有原始照明、入射源、透光方向、侧向散射、适用条件与无条件不变色反例；未固定精确互补色，不凭空加光源。独立全3933唯一ID全文2–4gram TF-IDF及机制关键词检索（f-review-independent.log），读近邻fx-1441、fx-1488、fx-644、fx-1200、fx-1232、fx-1425、fx-977、fx-1241：分别衍射、定向吸收、棱镜分色、调光、温敏底色、双侧光染雾和染料透色，均非同一固液复合介质折射率相合通道的透射及散射色差。正式渲染器全部1494条模拟验证，字段合规，未真实生成。
- fx-1494：半透明聚合物发生实质拉伸损伤后局部应力白化：独立研读Pawlak公开原研究 https://pmc.ncbi.nlm.nih.gov/articles/PMC3602635/ （Fig9–11和结论，L317–336：PE拉伸微空穴的光散射、颈缩段同一处反照较白与透射较暗；应力释放后晶相复原与白化不等同），原Polymer实验论文 https://www.sciencedirect.com/science/article/abs/pii/S0032386197856170 （L29–55：Liu等1997，实际拉伸iPP试样中有白化及类似银纹形态、也有屈服后仍透明的试样）。原稿只选原设材料真实有此损伤的场景，局部同形变、乳白与失透不强加同步、原定不可恢复损伤才继承白痕，不用白度推具体缺陷或强度，也不新增断裂。独立全3933唯一ID全文2–4gram近邻和关键词复核逐读fx-1230、fx-1184、fx-993、fx-1276、fx-1337、fx-1473、fx-726、fx-786及medium-changes-first-visible-material-cue、fx-097：各为偏振应力彩纹、膜厚干涉、网格回弹、受力发光、封存气泡、玻璃崩解、釉层脱壳、雾夹层、状态转化或亮痕，均非普通光下局部真实损伤内部散射变化与透反差。正式渲染器1494条模拟格式通过；未实际生成。

## B141 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1495：三系法印整体相联而一系退去后余两印独立：独立下载 Liang 与 Mislow 1994 原论文 https://webhomes.maths.ed.ac.uk/~v1ranick/papers/liangmislow.pdf ，PDFKit实际研读p27 introduction与Fig.1(a)（三互不相交闭曲线整体相联，任取两条不链结，一条断开则剩余两条可分离，经典约化图六交叉）、p29–30（平面所在与度量圆并非同一条件，三圆不可能），Howards 作者原稿 https://users.wfu.edu/howards/papers/arbitraryrings.pdf 第1–2页旁证三完美圆不构成经典联环、非圆凸闭曲线可形成，作者官方出版目录 https://users.wfu.edu/howards/papers.html 核卷年2013及论文名。卡写法仅原设三环法印、保持独立闭缘，不将多环投影误作真正拓扑或增加实体接点，原定一印退场才解除，余印运动仅原设已定，不凭拓扑新增推力、爆炸或施术；纯虚构可拍文字，不含真实器械或攻击制作。独立重算28载荷SHA、全文3941唯一ID 2/3/4-gram TF-IDF+机制关键词（f-review-independent.log），逐读fx-1490、fx-1489、fx-868、fx-844、fx-1431、fx-1088、fx-1110、fx-279、fx-390近邻，分别为半扭法带、残片照影、两环投影、两环扣合、额外跨环连线、三层旋壁脱嵌、分层转速、规则中断、气泡水环，均无三独立闭曲线整体三元相联而两两不链结及第三环退场后可分离的机制。正式渲染器以未分配编号的内存1496条验证字段和索引均通过；未生成。
- fx-1496：幻印曲边在正视与反射视点显出不同完整轮廓：独立实取作者2016原论文 https://www.mdpi.com/2073-8994/8/4/21 第1、3节及Fig4（搜索工具原文可读：同一竖直扫掠曲面上缘三维曲线，在两特定向下相反视向投影为两平面形状；视觉将其解释成平面截缘；镜面仍服从光学），明治大学作者原始演示 https://www.isc.meiji.ac.jp/~kokichis/ambiguousc/ambiguouscylindere.html 实际下载文本核实圆和矩形在相对两侧斜视呈现，并明确其同框镜面需匹配反射角、普通竖直镜不成立；作者2025原论文摘要 https://www.jstage.jst.go.jp/article/ipsjjip/33/0/33_974/_article/-char/en 明确同物两视向而非换物。原稿仅原设支持相应双视外形时，保持同一非平面窄壁曲缘及共同空间，形态具体圆方是有条件的原创迁移，镜面无独立物体或光源，不夸称任意两形/任意镜位，不新添幻视能力。独立全文3941唯一ID 2/3/4-gram TF-IDF及机制关键词近邻（f-review-independent.log），逐读fx-1462、fx-1262、fx-1278、fx-1458、fx-693、fx-1173、fx-1379、fx-073、s101-angle-dependent-print-fixed-carrier、glass-normal-and-anomalous-reflections、reflection-leads-fixed-plane；分别是多承面线段拼图、视向显示不同图案、曲面镜变形图案还原、透反加独立虚影、平面环透视压缩、符叶正背纹、移动高光揭纹、多个同源化身、方向切换印件、异常反射层及错时动作，不等同单一空间曲缘的两视向完整投影认知差异。正式1496条内存格式与索引验证通过；无真实生成。

## B142 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1497：滩角凸脊分开上冲浪舌并在低湾汇聚回流：独立打开 Coco 等2003原刊完整论文 https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2002JC001496 第2节[9]–[15]（L142–165，滩角形成与地形/冲流反馈、角脊向低湾分流及相差的三种影响机制，明确并非固定回落进度），第3–5节和图3–4（L183–208，三组现场实验及岸坡测绘/视频浪舌追踪）；另实取 Masselink 等2004原刊 https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2004JC002339 第3节[11]–[13]（L163–181，九潮周期测绘与实地所见horn-divergent冲流、较缓浪形成与强浪磨去，地貌变化时间尺度和真实条件明确）。稿件将坡脊低湾的真实空间、同一浪薄水分汇、位置差与湿砂留痕作为关联连续镜头，不臆定每浪分叉、湾必晚退或地形立即重置；非实拍声明。独立核实际28 V2载荷字节及SHA、全3949唯一ID，独立2/3/4gram TF-IDF全文双查询与机制词检索，逐读fx-790、fx-1404、fx-1368、fx-1363、fx-1396、fx-1421、fx-1393、fx-375、fx-378、fx-721等，分别为受压湿砂、矿砂分选、退水露痕、单潮头、水柱贴坡、陆地支沟、浮游生物光、双河交会、单股洄流砂束及阶滩反浪，不是同一岸浪受节律性滩角地形分流/相差变化。正式渲染器只读内存新增两条共1498条全部字段、连续ID及分类成页通过。
- fx-1498：干寒阳光下的刃状消融雪峰保留干尖与湿凹槽：独立打开 Lliboutry 1954《The Origin of Penitents》原刊全文 https://www.cambridge.org/core/journals/journal-of-glaciology/article/origin-of-penitents/FACAAF8EF9A38B0F14AE85DC6805B8C7 第II–III节（L489–511，实地所见晴日尖刃硬干而槽内润湿、有液水的条件、辐射不均与升华/融化区别；L512–513雪滑局部损毁后约一周才形成30cm地貌），第IV节L567–587说明时段和季节条件差异、冬槽也可干，不能绝对化。Nicholson 等2016原刊 https://tc.copernicus.org/articles/10/1897/2016/ 原始三维扫描摘要L237–242证实2013年11月至2014年1月地貌变化、数目减少而剩余刃列更宽与凹槽加深以及微气候条件。稿件描述既定干寒场景有真实尖刃/槽条件、局部湿润与原照向、立体遮挡，限制原短镜不假造生长/坍塌/险情，不强加融水或具体地貌尺度。独立核28 V2载荷字节与SHA、独立全3949唯一ID 2/3/4gram TF-IDF全文双查询、机制词检索逐读fx-1195、fx-603、fx-376、fx-1270、fx-1362、fx-287、fx-435、fx-1480、fx-1406、fx-1467、fx-1242、fx-727等分别为残雪地面融流、虚构延迟声、碎晶横雪、木端薄雪、悬挂冰、影像记忆、供暖解冻、冰川竖穴、碎晶受光、冷盐冰管、覆霜旗、相向结晶，非长期差异消融残刃与同连续坡面峰槽干湿微环境。正式1498条原格式内存校验与分类索引输出通过，无付费生成。

## B143 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1499：曲面与平面透明件贴合处的牛顿环反射干涉：独立核实Harvard实际原讲演记录 https://sciencedemonstrations.fas.harvard.edu/presentations/newtons-rings （L30–39/63–72：两内界面反射、薄气层、真正接触暗心、首亮带近白及后继色彩、环半径平方根规律）；本机实际取University of Colorado Boulder原演示 https://physicslabs.colorado.edu/demos/optics/interference/thin-films/newtons-rings/ （实际反射暗心、半径增大环距变小、不同波长不同半径及真实观测图描述）与UMass原目录 https://courses.umass.edu/plecprep/optics/6d3010.html （改变间距时图案变化）。原稿仅适用原已有近接曲面/平面和实际反射观察，保留已有背景光、几何和接面动作，白光才彩纹，非接触/透射/镀层不强求暗心；不新增操作或光源。独立核B142全部28载荷字节/SHA、全3958唯一ID四查询2/3/4gram TF-IDF及机制关键词（f-review-independent.log），实际读近邻fx-1184膜自身厚度虹彩、fx-1321夹气银反泡移、fx-1439触近全反射逸光、fx-1230固体应力偏振、fx-976及fx-1426交叠波干涉、fx-1493固液谱选择等，均非实体曲平接面薄气层反射等厚环，未实质重复。正式原renderer只读内存1500条全字段、ID与分类索引通过。仅数字创作，无实际生成。
- fx-1500：流致双折射液经既有圆柱障碍显出偏振观察光纹：独立核Moss/Rothstein 2010 JNNFM原论文作者机构可读全文 https://www.ecs.umass.edu/mie/faculty/rothstein/pub_files/JNNFM2010v165p1505_1515.pdf#page=2 （§3.2 L234–260；Fig.4–6 L242–298，交叉偏振观察方向区别剪切与拉伸区域，前停滞区及柱后亮纹，柱后延展及材料响应差异）；该PDF本机TLS错误但网页原论文全文实际读通，另作者机构同源版本 https://people.umass.edu/jpr/pub_files/JNNFM2010v165p1505_1515.pdf#page=2 与出版者原摘要 https://www.sciencedirect.com/science/article/pii/S0377025710002107 核书目。实际取ETH Lane/Rode/Rösgen作者原研究记录 https://hdl.handle.net/20.500.11850/492916 （原摘要实验与光学偏振测量），以及独立下载作者论文原PDF https://www.research-collection.ethz.ch/server/api/core/bitstreams/844ce047-74c7-4ed8-8e54-44ce842f9b3b/content （p1摘要、p2引言、结果与讨论：随机取向、流动定向、真实几何及历史影响）。原稿明确仅原各向异性组分、透明流道、柱体与既有偏振视图，流态/光程/偏振方向共同决定亮暗，条纹不是速度箭头、自发光或染料，原材料确有响应才延展或松弛，保持原圆柱与动作，不新增设备或破裂。独立全3958唯一ID四查询2/3/4gram TF-IDF、机制关键词与近邻全文：fx-1230固体应力彩纹、fx-1275双折射晶体双像、fx-1231荧光示踪、fx-1246方向性高光、fx-1494聚合物损伤白化、fx-1493固液谱选择、fx-1261真实混合发光等均区别液体流动取向的偏振透光纹，no重复。28载荷SHA及正式原renderer内存1500条字段、连续ID、索引通过。仅数字视觉，无付费生成。

## B144 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1501：六楔法环的闭链翻面：独立实际下载OIST作者机构原PNAS论文 https://oist.repo.nii.ac.jp/record/1001/files/Schonke-2019-Single%20degree%20of%20freedom%20everting.pdf （独立PDF SHA同作者，原刊90页Classical Kaleidocycles段与Fig.2 Upper确认K6六全等四面体、周期翻面显不同实体面、三重对称与完整翻面对相邻碰撞的条件）；实际取得OIST研究者原采访 https://www.oist.jp/news-center/press-releases/m%C3%B6bius-kaleidocycles-sensational-structures-practical-applications （正文区分经典六三棱锥和新非定向闭链）。原稿不提供原论文的实体尺寸或建造法，只将已设可翻环转换成虚构数字视觉，法环整体姿位与实体局部朝向独立，保相邻关系、符面、原光色，停在原末态；明确非任意全等棱体能连续翻面，既无武器或人物额外操作，也无新增能力。独立验证28载荷bytes/SHA、3966唯一ID完整2–4gram TF-IDF两核心和两全文查询、机制关键词和实际近邻原文；fx-1490单面法带定向反转、fx-1495独立三环整体联结解除、fx-1496双视同体曲缘、fx-692整体空心三角转向、fx-1173单符叶翻面、fx-793单矿片转亮、fx-1463分别转角固定骨架、s140条板门与旋转道具单件连续不重复本法。正式原renderer1502条内存全字段/连续ID/分类索引通过，文本最大278字、cue最大15字。无实际成片声明。
- fx-1502：双菱法纹的非周期同边续接：独立实际下载Roger Penrose原刊1979 PDF https://web.ma.utexas.edu/users/radin/Pentaplexity.pdf （SHA同作者、原刊36页Figs.13–15及另一对四边形段，适宜匹配规则才限制两菱形形成非周期铺图），核Bielefeld数学研究项目原始页面 https://tilings.math.uni-bielefeld.de/substitution/penrose-rhomb/ （Info正文明确同一块砖的弧应连接相邻砖的弧，匹配规则确保非周期铺砌）。原稿以已有合法图案边标显隐/续接，宽窄双形同边长、共边完整、旧位置朝向保留、有限画面不声称证明无穷，不承诺任意局部摆放可延展；仅原已许可阵纹及动作时使用，未复制来源具体图案或新增剧情、操作或能力。独立核28载荷bytes/SHA及全3966唯一ID，全文2–4gram TF-IDF两机制两完整稿、关键词及实际近邻逐读，fx-435原菱砖解冻、fx-831四角电闪、fx-859错时光斑扫退、fx-867符边回纹推进、fx-1496异视轮廓、fx-001独立阵形归位、s140互补图底镶嵌、s137石纹配图及surface-reaction-trails-source-with-a-limit既有表面反应和continuous-pen-stroke-over-cut连续未完成笔划，均非双菱边标匹配非周期构图。正式原renderer1502条字段、连续ID、分类索引内存校验通过，文本最大263字，cue最大15字，纯虚构数字效果、无实拍声明。

## B145 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1503：密度内波显出交替海面粗滑光带：独立实际打开UCSD Scripps作者机构原刊全文 https://airsea.ucsd.edu/wp-content/uploads/sites/10/2021/08/2021_Lenain_Pizzo-Journal_of_Physical_Oceanography.pdf#page=2 ，摘要及原刊2736页Fig.1确认2017年Point Sal实测内波诱发流调制短表面波，形成粗滑带；长涌方向可另于短风波及内波，部分实测有泡沫集中。另独立核NASA原2016观测说明 https://science.nasa.gov/earth/earth-observatory/waves-above-and-below-the-water-87519/ 第276–281行，说明高位反光区光滑浅亮、粗糙散射深暗及非水面巨浪；NASA原STS98影像 https://science.nasa.gov/earth/earth-observatory/internal-waves-strait-of-gibraltar-1224/ 第260–264行确认地形折绕与明暗取决于太阳/地球/观察位几何。原稿把机制写成C/D可复用的贴水连续粗滑纹与反光角依赖，保原长涌、岸线、视点、原剧情，明确无对应条件则不用、可反差反转、不是发光、油膜、水色差、巨浪灾害或新能力。独立逐项读3974唯一ID，2–4gram TF-IDF全文及机制查询、关键词实质近邻；fx-1476高盐池、fx-372潮洞透蓝、fx-992水下焦散、fx-1183浮藻发光、fx-1487斯涅尔窗、fx-1405溪底苔色、fx-1447片晶竖光带/其他照明等均不同。B144 V2 28载荷bytes/SHA全一致，正式renderer内存1504条全字段连续ID与3类索引通过，最大候选文本230字、线索12字。无实际成片声明。
- fx-1504：风成雪脊的贴地斜光纹理：独立打开Studinger等原始同行评议实测全文 https://tc.copernicus.org/articles/14/3287/2020/ ，图2与3.1第329–348行核同一区域自然色低角光图像的实体雪脊亮面短影、主脊平行长期平均主风、局部次要相交方向可反映历史季节风向；3次测量资料另见第369–373行，同一段3日重复测量无显著整体变化。独立开NSIDC附NOAA Fred Walton原照片 https://nsidc.org/learn/cryosphere-glossary/sastrugi 确认风成雪纹尺度复杂度可变、常平行主风。原稿固定地貌/现有地标与人物落脚、原机位及侧阳光真实局部阴影，与原本有的瞬态飞雪分层；没有多期风证据不强加交织，也不把脊纹当瞬时测风或雪刃消融、冰山、规则栅栏、冰挤压或云层漂移，不规定时间窗、不添剧情。独立全3974唯一ID、2–4gram TF-IDF全文及机制检索/关键词逐读近邻；fx-1376滚动空心雪卷、fx-1498干寒阳光消融雪峰、fx-1390瞬时旗形雪烟、fx-1406雪粒晶闪、fx-1014天窗雪帘、fx-513纸灯遮远雪山、fx-1478岩壁蜂窝风化孔、fx-1453尘旋扫痕及C通用地标切换非风成实体定向雪脊。B144 V2 28载荷bytes/SHA一致；正式renderer1504条内存全字段及连续编号和3类索引通过，候选最大文本230字、线索12字，无实拍声明。

## B146 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1505：偏心平面环纹旋转产生虚立体锥深：独立实际打开日本心理学会1995原刊及勘误 https://www.jstage.jst.go.jp/article/psycholres1954/37/3/37_3_178/_article/-char/en 第80–82行，实验证实线或点构成的多重偏心圆旋转可以形成锥深感，但实际主观高度并不符合特定预测。另核Wilson等1983原著摘要 https://pubmed.ncbi.nlm.nih.gov/6657425/ 第230–232行，缓转偏心圆产生锥或锥孔的空间幻觉；核Proffitt本人弗吉尼亚大学论文主页 https://uva.theopenscholar.com/dennis-proffitt/publications/stereokinetic-effect-and-its-relation-kinetic-depth-effect 第15–18行，变的是嵌套轮廓相对位置，轮廓保持不发生真实斜面透视缩短，平面动画也可表现。候选写法将圆心连续相位位移、固定轮廓尺寸、原载体实际遮挡和原停转/侧视状态连为一体，可直接转作C/D数字镜头描述；仅原有偏心平面旋转和原有视深需求，非实体锥或门，不把观察者体感当定量或剧情新增，旋转可读性与个体差异仍取决于观看条件。独立读取全部3983唯一ID，以2–4字gram TF-IDF全文和机制查询筛近邻并人工逐读关键词及最高相关；fx-1007是长亮杆运动余像、fx-1461是相位图经观孔产生连续动作、fx-1496不同实曲边投影、fx-1499光学膜厚干涉、fx-868不同真实平面环投影重合、fx-864真实环面倾角、fx-389移动流纹使实地貌假摆、B s60-eccentric-knob-moving-index真实旋钮标识，均无保持轮廓的偏心嵌套形运动视深机制。B145基线V2 28载荷bytes/SHA及V1 B89指针核实一致，正式renderer内存追加2条后1506条连续编号且3类索引与字段验证通过。未生成、未实拍，不声明成片已测。
- fx-1506：偏振均匀视场中的淡黄蓝交叉刷纹：独立实际打开Royal Society原刊开放全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC4528539/pdf/#page=1 第48–51及62–71行，均匀偏振视场的淡黄蓝形刷交于固视点，恒定光场中短时淡去，相对眼视觉主轴的偏振变化可恢复显著度，角膜双折射导致所见方向与物理偏振角对应并非精确线性；另核第125行存在未通过初步任务的个体。核Mottes等2022原著摘要 https://pubmed.ncbi.nlm.nih.gov/35709591/ 与原期刊 https://www.sciencedirect.com/science/article/pii/S0042698922000827 检索结果，确认眼内结构参与、线偏振白光可见淡黄领结纹、113人心理物理测试及微弱性。候选以原人物主观注视点锚定局部软边黄蓝色瓣、取向变化和适应衰减，客观反打不见刷纹，保持原场及剧情；仅既有偏振主观知觉条件或原明示相符视感，不作实物发光纹、探秘或测角超能力、不推荐直视强光，未固定个体色强或秒数。不采用一般光学偏振拍摄替代。独立全部3983唯一ID、2–4字gram TF-IDF全文/机制及关键词核近邻；fx-1230透明件应力双折射，fx-1500液体流致双折射，fx-651粉体角度性色，D s145-cross-polarized-controlled-illumination-painted-surface摄影交叉偏振减反光，D s93-polarization-reflection-not-surface-disappearance玻璃或水减反光，B same-space-different-mind-effects及C subjective-move-ignores-decoration是一般主观空间叙事，不是固视点眼内偏振刷纹，机制与应用无重合。B145 V2 28载荷bytes/SHA及旧B89指针一致；正式renderer内存1506条与三类索引通过，最大候选文本239字符，线索15字符，无实拍声明。

## B147 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1507：同一四联符片由三角展开再合成方印：独立下载原作者Demaine等2005全文 https://erikdemaine.org/papers/HingedPolyforms/paper.pdf （244047B，SHA256 b7791c1570a1a8be28a9321ed9c70ac9431a38911b2f322395bea9e0768550bf），PDFKit逐读第2页并审实际图1：同四块正三角形分割件在三个共享顶点处相连，开链展开再合方形；文中明确节点不拆、禁止翻面扭转与相接铰点交叉，终态不重叠，数学抽象仅允许中间重叠。候选的同片保真、笔画随各片、原角色/实际环境光不改、顶点连接连续和终态完整可直接用于C/D可见过程，边界限定原设已有对应可重拼结构而不泛指任意路径、并不承诺现实机构不碰撞或新增能力，纯数字图形。全库最高近邻fx-1496不同视向的同曲线投影0.0255、fx-1501六楔闭链立体翻面0.0233、fx-1502双菱非周期逐边铺纹0.0212，复读fx-1495去除一环的链接关系、fx-692空心三角整体翻面、fx-1082金属转轴槽辉逐片接力、fx-633光瓣开合、B prop-motion-proxy-before-surface折展道具先预演、s68-hinged-slot-reveal-keeps-body开角槽内露光，均不具同组定长平面刚片等积正三角→方形开链重拼机制。Dudeney、等面积、开链、符片在原有全文无同项。文本字段最大273字、单条线索最大14字。独立核实B146 V2 28个载荷实际字节及SHA和旧V1 B89嵌套指针；读取raw A690/B600/C613/D581/F1506共3990条唯一ID，独立2/3/4字gram TF-IDF全库与机制词检索，逐读实质近邻。正式 fantasy_moves.py 内存追加两条后1508连续编号、招式493/场景511/纯特效504，字段及四份索引产品通过；线索各组≥2，候选未赋正式编号。没有实拍、软件或仓库改动。
- fx-1508：等距法域分区随原阵眼位移重划共边：独立核CGAL原作者官方手册 https://doc.cgal.org/6.2/Voronoi_diagram_2/index.html 第24–39行：最近点分区、等距共享边与多个最近点等距交会、普通欧氏点与加权距离边界不同；独立下载CMU原课程讲义 https://www.cs.cmu.edu/~15451-s15/LectureNotes/lecture17/voronoi.pdf （514884B，SHA256 d7e3666a07f54d929aba1225a0e352c6be7e9ce02b470f8238419bd2f49eed02），PDFKit逐读1–3页，明确最近点半平面分区、非零长共边与Delaunay对偶、四点等距的非一般交会和空圆性质；核Rubin原IEEE 2013论文 https://ieee-focs.org/FOCS-2013-Papers/5135a519.pdf 第16–24、45–54、93–104行说明一般位置下空圆四点换邻导致对偶边翻换，不属任意移动必然换邻。候选仅原设相异等权平面点、原有最近阵眼图面、允许既定移动才适用，实际移动中共边挪动和转角，真正四点最邻等距且换邻时旧边缩点新共边伸出；图幅边缘退去与内换邻区分，不把Delaunay连边当Voronoi分界、不增实体攻击/防御或真实规划、保留同一阵眼标识、固定原地标和人物动作；数字图形推演不宣称实拍光波。全库最高机制近邻 s78-domain-eye-relay-with-perimeter旧新阵眼支持切换与外围连续0.0151，fx-1232导电玻璃分区调光0.0127、fx-1477色素带局部移动0.0126、fx-1502非周期纹样接边0.0124、fx-966两阵争同一枢点0.0113、s77-mobile-domain-center-attachment领域整体随人/固定、fx-983两冰火域边缘按发力变化、fx-1431固定跨环连接断线，均不是相异最近点集合中等距共边随一节点位移动态改划。Voronoi、沃罗诺、泰森、最近阵眼、中垂线、共边无原有同机制。两候选各系可见几何结构，互无重复。文本字段最大312字，单条线索最大15字。独立核实B146 V2 28个载荷实际字节及SHA和旧V1 B89嵌套指针；读取raw A690/B600/C613/D581/F1506共3990条唯一ID，独立2/3/4字gram TF-IDF全库与机制词检索，逐读实质近邻。正式 fantasy_moves.py 内存追加两条后1508连续编号、招式493/场景511/纯特效504，字段及四份索引产品通过；线索各组≥2，候选未赋正式编号。没有实拍、软件或仓库改动。

## B148 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1509：夜海乳白生物发光持续铺至地平线：Steven D. Miller（单独署名），PNAS 119(29), e2207612119 (2022), https://doi.org/10.1073/pnas.2207612119；已独立打开 NOAA 存档全文 https://repository.library.noaa.gov/view/noaa/54100/noaa_54100_DS1.pdf 。Results 第1—2页：真实船员日志与访谈支持夜海大面积稳定柔光持续至地平线，艏波局部变暗而船后尾迹亮度无显著变化；Fig.2 图像及第2—3页文字支持海面亮域对帆的向上回照与甲板栏杆暗部并存。Discussion 第3页说明不同目击者色觉有差异、微生物组成与光源深度等仍不确定。NASA原始卫星项目补证 https://science.nasa.gov/earth/earth-observatory/hunting-milky-seas-by-satellite-149017/ 。脚本将现象转为符合已有剧情条件的原创数字视觉写法，不把近海扰动瞬闪、月光、激烈波峰粒子混入，不硬规定纯白、暗船尾或生物机制。
- fx-1510：寒河既成圆冰盘随水流缓慢自转：Dorbolo et al., Phys. Rev. E 93, 033112 (2016), https://link.aps.org/doi/10.1103/PhysRevE.93.033112；原始实验85毫米直径浮冰旋转与平移、融水负浮力羽流/伴随涡度，作者初拟机理。Schellenberg, Newton & Hunt, Environmental Fluid Mechanics 23:465–488 (2023), https://link.springer.com/article/10.1007/s10652-023-09912-6 。其Abstract、Highlights、Introduction独立核验：天然淡水河湖既成大圆冰盘旋转一周常需数分钟；实验发现静止、顺/逆转皆可能，弱残余流动为诱因，融水羽流或放大。可支持慢转的已有冰盘以岸线和原表面纹理读出同一实体缓转/可有平移的视觉技法。不是用实验尺度机理虚构自然大涡、固定方向、形成过程或人身险情。

## B149 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1511：相干光照粗面时散斑随相对角度改变：J. W. Goodman, JOSA 66(11):1145–1150 (1976), https://opg.optica.org/josa/abstract.cfm?uri=josa-66-11-1145 ：原始论文摘要证实相干单色光的散斑统计与对比度随空间、频率、时间及偏振多样性变化；Nicholas George, JOSA 66(11):1182–1194 (1976), https://opg.optica.org/josa/abstract.cfm?uri=josa-66-11-1182 ：摘要明确不同观察点和物面相对状态的相关性；D. Léger 等，Applied Optics 14(4):872–877 (1975), https://opg.optica.org/ao/abstract.cfm?uri=ao-14-4-872 与同组后续研究 https://opg.optica.org/josa/abstract.cfm?uri=josa-66-11-1210 ：同一粗面不同照明角的散斑相关性。Exploratorium https://www.exploratorium.edu/snacks/laser-speckle 补证随机干涉与人眼视点相关视觉，仅作物理现象参考，不把人眼特定移动规律套摄影机，不复用具体设备或测量技术。本条只描绘已在原情境中确认的数字光效，固定照明、物面、视点时相对稳定，常规背景光叠加可降低对比，未规定固定方向、闪频、尺度。原来源书目信息复核无误。
- fx-1512：光致变色玻璃依原受照历史渐暗再渐透：Haoxiang Yang 等，Ceramics International 49(13):21645–21651 (2023)，https://www.sciencedirect.com/science/article/abs/pii/S0272884223009008 ：原研究摘要实测该系列玻璃受日照/紫外从透明到黑或深灰，离照逐渐复原。R. J. Araujo, Applied Optics 7(5):781–786 (1968), https://opg.optica.org/ao/abstract.cfm?uri=ao-7-5-781 ：摘要确认去激发源后褪色，并可受可见光影响，褪色依曾经暗化的条件，不只在黑暗中恢复。Benjamin Justice 与 F. B. Leibold Jr., Information Display 2(6):23–28 (1965), https://sid.onlinelibrary.wiley.com/doi/full/10.1002/j.2637-496X.1965.tb05175.x ：已实核全文 Storage、Fig.7 浅深程度变化和恢复速率不同，Fig.10–11 局部光致图样证明光照分布可产生局部吸收差异。Corning 产品 https://www.corning.com/worldwide/en/products/advanced-optics/product-materials/specialty-glass-and-glass-ceramics/ophthalmic-glass/photochromism.html 支持实物透明与暗化可逆并因成分影响颜色、速度，不将塑料材质响应混用。只迁移已确定材料的视觉过程，不发布制造配方、固定时长或具体照射步骤。边界充分，原来源页码及现稿来源SHA核实。

## B150 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1513：盘状法域的同型弧格越近外缘越密：Maurice Margenstern，The finite tiling problem is undecidable in the hyperbolic plane (2007)，https://arxiv.org/pdf/cs/0703147 §2.1 与 Fig.1 独立核到正七边形内角 2π/3、沿边反射递铺以及庞加莱圆盘图。David E. Joyce 自著 https://mathcs.clarku.edu/~djoyce/poincare/poincare.html 独立核对顶点邻接数不变、双曲直线在圆盘中成为圆弧及中央看起来更大。Cornell 数学系课程 https://pi.math.cornell.edu/~mec/Winter2009/Victor/part4.htm 确认边缘同尺度形状投影缩小和圆心直径线例外。仅迁移可见布局规律；七边格、三个共点、由中向外显示为数字原创视觉范例，并未抄图或主张实际能力。边界外不新生图案，已有剧情的结果和起止优先。
- fx-1514：多位双态法印的相邻状态只换一位：Bette Bultena、Frank Ruskey 作者学术页 https://webhome.cs.uvic.ca/~ruskey/Publications/TransGray/TransGray.html ，Electronic Journal of Combinatorics 3:R11 (1996)，直接确认相邻顶点只改变一个维度。另独立核对原始研究 Monotone Gray Codes and the Middle Levels Problem 原始技术报告 https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/1993/93-05.html 及对应期刊 https://www.sciencedirect.com/science/article/pii/0097316595900918 检索摘要，皆证实相邻二值串仅一个位置改变。实际计算原创三位 000→001→011→010→110 四次各只改一位、五态不重复；未宣称列完完整码。范例只控制纯虚构符片明暗及相邻连续性，不提供电路、密码或现实装置设计。原文不具备此类设定不套用。

## B151 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1515：低空长筒滚轴云前缘凝生而后缘散薄：Roger K. Smith（1979年联合实地考察参与者）LMU研究页 https://www.meteo.physik.uni-muenchen.de/~roger/AustralianProjects/TheMorningGlory/TheMorningGlory.html，History 段核得1978年延时电影实拍前缘上升、后缘下降，Structure and origin 及 Fig.4 核得空气前缘上升冷却凝生、后缘下沉升温蒸发，外观像滚动而非同一云团刚性旋转；入较干空气可云散而波仍在。Clarke、Smith、Reid 1981 原论文摘要由 AMS 检索与原期刊 PDF 首页确认 https://journals.ametsoc.org/view/journals/mwre/109/8/1520-0493_1981_109_1726_tmgotg_2_0_co_2.pdf#page=1，确为低空波动滚云野外实验。本卡不推广特定地区云速或天气灾害。云带、地标、光与原时序联动的写法是场景原创可拍范例，不冒称影视实拍。适用反面即垂直漏斗、一般晨云及刚性旋云。
- fx-1516：湿冷裸坡针冰托起薄土粒后随融化落回：Víctor Soto 2026 Theoretical and Applied Climatology 157:320 https://link.springer.com/article/10.1007/s00704-026-06238-3（原站检索正文原文；直开网页受限，不冒称看过图）。§1.2明确浅表湿土冻融抬散粒，针冰很细、受日照融化后粒回落；实测摘要和Fig.5、6文字真实记录针状冰、长度及密度，Fig.7文字说明岩周松散材料被抬起。仅为具体场景，不把个案5–7cm推广。Ponti/Cannone/Guglielmin 2018 CATENA 原作者机构原研究摘要 https://uninsubria.unifind.cineca.it/individual?uri=http%3A%2F%2Firises.uninsubria.it%2Fresource%2Fitem%2F90053，实地四样区摄影测量，融化时冰针倒伏及颗粒可能滑移，冻胀和净坡移非简单显著统计关系。卡以原湿冷裸坡、薄颗粒底部针束承托和有原时程才融化为条件，不设固定运动方向、不新加滑坡，复用文本条件和可拍对照完整。

## B152 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1517：不透明圆遮挡的投影阴影中央保留衍射亮点：独立实读 University of Colorado Boulder Physics Undergraduate Labs https://physicslabs.colorado.edu/demos/optics/diffraction/diffraction-around-objects/diffraction-around-opaque-disk/ Purpose、Fig.2–4 文字说明，核实近圆实心遮挡后投影的暗影中心出现亮点，细环和清晰度可随原观察条件改变；UNSW Physclips https://www.animations.physics.unsw.edu.au/jw/light/Poisson-Arago-dot.html 实验原文明确相干光条件、圆形边界至影心相长及接收面实拍；UCSB 84.12 https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/84.12.html 原作者说明圆形物体影心亮点，进一步区分亮点属于投影而非实体发光。候选为安全数字画面表达，不搬用实际布置参数，空间锚明确，非实心漏光；横移动和收光段是条件性的CG连续性演绎，并非另声称完成实际实验。无需修改。
- fx-1518：纹影观测中手部微弱热羽流由定向明暗梯度显现：独立实读 Prisăcariu、Roșu、Drăgan 2025 Fluids 10(9)243 https://www.mdpi.com/2311-5521/10/9/243 §2.2 Fig.9 与 Fig.11 说明。Fig.11 确实为手向空气散热所呈现的平缓上升羽流，不同手部动作有可见变化；Fig.9 对方向性灰阶观察的说明与普通彩色观察有别。另一原研究作者 Martinez-Gonzalez / Moreno Hernandez 2022 Opt. Lett. 47(14)3596–3599，doi:10.1364/OL.467453，https://www.wip.osapublishing.org/ol/abstract.cfm?uri=ol-47-14-3596 期刊公开摘要独立确认横纵方向敏感的纹影观察区别于影子图，研究确有非手部热对流样本。候选只将已设定观察模式的手部温差表现为局部灰阶差；不将灰阶视作绝对温度，不给设备设计或现实参数，不改普通视角，无烟、超能力或新增热源，原手移位后原空气流纹继续散去是条件性的CG连续性表达。无需修改。

## B153 新增专项资料依据

仅为来源核证及原创专项技法，不代表实拍或模型选用。

- fx-1519：单闭三叶光结的上下跨越：独立实读 Kauffman, Knot Theory 作者公开稿 https://homepages.math.uic.edu/~kauffman/Knots.pdf Fig.2和Fig.3附近文字，明确一条闭曲线的三叶结可不自交、不断路连续变形成等价形。另实读 Lee Stemkoski, Parameterized Knots https://home.adelphi.edu/~stemkoski/knotgallery/ Introduction Fig.1–3，作者明确空间中曲线不自交而投影可有“双点”，以管形阴影区分穿跨的前后，三叶结的最低图示交叉数为三但具体投影不必固定三处。候选在既有带形、原设厚度与柔性的条件下，用亮暗、连续轮廓、遮挡及空间高差呈现，边界明确仅在既定接触下可变形，具体受推和石台回照是原创数字效果写法并非数学证明；不改变术式身份、不误把投影接点当碰撞、不提供实际结索操作，证据与转译相符。
- fx-1520：坠转法盘低倾角急点地收势：独立实读 Caps等 2004 Phys Rev E 69 056610 作者完整论文 https://orbi.uliege.be/bitstream/2268/18081/1/2004_caps_PRE.pdf ，§II(C) 直接以盘面两标记记录角位运动，§III(B–D)及Fig.8,9,10区分倾角、进动频率及角速度随时间变化，§V归纳前二实测量倾角与自身转动速率趋降、进动至终段加快。另实读 Collins 2023 Bristol 原作者论文 https://research-information.bris.ac.uk/ws/portalfiles/portal/358699773/PGR_submission_collins_ben.pdf 摘要与§3.1、§3.3及结论，顶面标记与侧向倾角跟踪发现落平后可能短暂续转，具体材料和承面不同；候选明确先低边实接触、低边扫动与盘纹转动区分、余转有条件、不写无限速度与无因新损伤。局部光色/接地音为原创已定法效数字转译而非实验声光结论，未提供设备制作与参数。无须修改。

## B154 新增专项资料依据

公开来源仅用于知识核证和原创影视技法迁移，不代表模型已使用或实拍。

- fx-1521：漫画冲击线汇于真实接触点：https://www.disneyanimation.com/process/effects-animation/
- fx-1522：实体系统面板边缘展开：https://learn.microsoft.com/en-us/windows/mixed-reality/discover/hologram；https://dev.epicgames.com/documentation/en-us/unreal-engine/widget-components-in-unreal-engine
- fx-1523：宿主主观界面随视点显隐：https://learn.microsoft.com/en-us/windows/mixed-reality/discover/hologram；https://developer.apple.com/design/human-interface-guidelines/motion.md
- fx-1524：观众信息层跨镜稳定：https://dev.epicgames.com/documentation/en-us/unreal-engine/widget-components-in-unreal-engine；https://developer.apple.com/design/human-interface-guidelines/motion.md
- fx-1525：原设面板折叠与状态续开：https://developer.apple.com/design/human-interface-guidelines/motion.md；https://developer.apple.com/design/human-interface-guidelines/feedback.md
- fx-1526：固定状态槽局部更新：https://developer.apple.com/design/human-interface-guidelines/feedback.md；https://developer.apple.com/design/human-interface-guidelines/progress-indicators.md
- fx-1527：已到账实物奖励由虚到实：https://www.disneyanimation.com/process/animation/；https://developer.apple.com/design/human-interface-guidelines/feedback.md
- fx-1528：升级阈值与实体余效分层：https://developer.apple.com/design/human-interface-guidelines/feedback.md；https://www.disneyanimation.com/process/effects-animation/
- fx-1529：未知进度的持续反馈转完成：https://developer.apple.com/design/human-interface-guidelines/progress-indicators.md；https://developer.apple.com/design/human-interface-guidelines/feedback.md
- fx-1530：群锋化为单一巨刃：独立来源、可迁移点与边界：[SideFX Point/Curve Attract](https://www.sidefx.com/docs/houdini/shelf/dynamics_popattract.html)支持离散粒子向既定点/曲线聚拢为可视运动；[Blender Geometry to Instance Node](https://docs.blender.org/manual/en/5.0/modeling/geometry_nodes/geometry/geometry_to_instance.html)区分多实例与连接后较大几何体。由此独立编写真实来源与最终一体形态区分，不教实际制造武器。
- fx-1531：多重阵环各自闭合后形成同轴立体阵场：独立来源、可迁移点与边界：[Blender Instance on Points](https://docs.blender.org/manual/en/5.0/modeling/geometry_nodes/instances/instance_on_points.html)体现不同点的独立实例、旋转和位置；[Epic Niagara Events and Event Handlers](https://dev.epicgames.com/documentation/en-us/unreal-engine/events-and-event-handlers-in-niagara-effects-for-unreal-engine)支持效果按既定事件关系发生。编写独立层、对轴、实际完成后效果三个可拍条件，不预设特定宗教图腾、层数或全体同时点亮。
- fx-1532：阵眼能量沿实体纹脊驱动同源法相：独立来源、可迁移点与边界：[Epic Niagara Events and Event Handlers](https://dev.epicgames.com/documentation/en-us/unreal-engine/events-and-event-handlers-in-niagara-effects-for-unreal-engine)提供不同发射效果按上游事件依次响应的公开原理；[Epic Niagara Ribbon Effect](https://dev.epicgames.com/documentation/en-us/unreal-engine/how-to-create-a-ribbon-effect-in-niagara-for-unreal-engine)说明连续光带可沿实际轨迹生成。只借可见源—传递—响应的图形表达，不能从光路发明剧情弱点。
- fx-1533：浮空符字沿原结构织合成有透隙的护面：独立来源、可迁移点与边界：[Blender String to Curves](https://docs.blender.org/manual/en/3.6/modeling/geometry_nodes/utilities/text/string_to_curves.html)将每个字符转换为独立几何曲线实例；[Blender Fill Curve](https://docs.blender.org/manual/en/4.0/modeling/geometry_nodes/curve/operations/fill_curve.html)说明曲线边界构成面。仅支持字符轮廓与连面表现的区分，源稿既定防护才使字符承力，不生成任何额外原文、经文或字幕。
- fx-1534：云雾下视的反日彩环围绕观察者投影：WMO International Cloud Atlas, Glory §3.2.3.4: https://cloudatlas.wmo.int/en/glory.html；WMO Photometeors associated with Clouds §2.5.1.6: https://cloudatlas.wmo.int/photometeors-associated-with-clouds.html
- fx-1535：背日天空的反曙暮光束向反日点收拢：WMO International Cloud Atlas, Crepuscular rays §3.2.3.11.4: https://cloudatlas.wmo.int/crepuscular-rays.html；WMO 1973图册例证（云影实际上平行而观察呈放射）：https://cloudatlas.wmo.int/docs/wmo_407_en-v2.pdf#page=204
- fx-1536：背日地平的地影和玫紫曙暮光弧：WMO International Cloud Atlas, Twilight arch §3.2.3.11.2: https://cloudatlas.wmo.int/zh-hans/twilight-arch.html；NASA Science, What's Up: April 2021: https://science.nasa.gov/resource/whats-up-april-2021-video/；NASA APOD实地影像，Earth Shadow over Damavand: https://science.nasa.gov/image-article/apod-2017-april-14-earth-shadow-over-damavand/

## B156 新增专项资料依据

公开来源仅用于事实核证与原创数字视觉技法迁移，不表示新作品已经选用或实拍。

- fx-1537：同一二向色片分别显出反射色与透射色：一手来源：Edmund Optics 自有光学器件产品族技术说明 45° Reflective Dichroic Color Filters，https://www.edmundoptics.com/f/45-reflective-dichroic-color-filters/12836/ 。读取标题下技术说明 L48–54、Coating Curves 入口 L58/76；具体红波段反射产品 https://www.edmundoptics.com/p/25mm-diameter-45deg-red-dichroic-filter/7286/ （光学性质与指定反射带、透射其他可见波段说明）。关联一手产品总说明 https://www.edmundoptics.com/c/dichroic-filters/1344/ 。实际制造商为特定斜入射条件的器件规定反射一个波段、透过其余波段，从入射、反射、透射的不同光路产生可分辨的色分离。其给出的高透/反比例属于特定产品设计，不推广。绝非要求制作或调试光学仪器，不使用功率、安装角度操作、制造参数；从现象转化为纯视觉送拍。
- fx-1538：主观暗适应时红与蓝绿材质相对明度改变：一手来源 1：Stuart Anstis, The Purkinje rod-cone shift as a function of luminance and retinal eccentricity, Vision Research 42 (2002) 2485–2491, DOI 10.1016/S0042-6989(02)00267-5。原作者实验室所存论文全文 https://quote.ucsd.edu/anstislab/files/2012/12/2002-The-Purkinje-rod-cone-shift.pdf ，本地读回PDF SHA a3944c2b4d6a8e7e78a630aab0b9ec654fc796fe59e4224c2abc29e4d5a2e597；全文§1.1（p2486–2487）明确比较不同适应亮度、视网膜偏心下蓝/红相对光效率而不研究适应随时间改变；§2/3、图3（p2488–2489），3名受试者已适应相应亮度后以运动零点比较相对亮度，蓝对红的相对敏感度随偏心、低照适应条件改变。PubMed https://pubmed.ncbi.nlm.nih.gov/12445842/ L43–46 可独立核验。小样本与实验条件，不把函数或具体阈值套到视频。；一手来源 2：Uta Wolfe & Nasim Ali, Dark Adaptation and Purkinje Shift: A Laboratory Exercise in Perceptual Neuroscience, Journal of Undergraduate Neuroscience Education 13(2), 2015, A59–63。原期刊全文 https://www.funjournal.org/wp-content/uploads/2015/09/june-13-59.pdf ，公开网页回读第1页（暗适应时间受既往照度、时长、视网膜位置等影响；阈值适应曲线与视杆视锥转换）、第2页（红/蓝相对明度与全暗视觉丧失色觉）、第3–4页（课堂实测暗适应灰阶阈值随时间、红蓝色片适应前后比较，个体差异）；索引 https://pubmed.ncbi.nlm.nih.gov/25838803/ ，全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC4380301/ 的材料方法可对照。论文有时间过程证据但不是逐秒色彩曲线，不能把Anstis实验说成时间曲线或强行给出完整适应所需秒数；不同材质和照明未必逆转亮度排序。

## B157 新增专项资料依据

公开来源仅用于事实核证与原创数字视觉技法迁移，不表示新作品已经选用或实拍。

- fx-1539：偏食时树冠叶隙投下同向弯月光斑：一手来源：NASA Scientific Visualization Studio, Eclipse Safety B-roll, 2023，https://science.nasa.gov/svs/eclipse-safety-b-roll-2023/ ，真实影像片段与字幕 L335–362（Albuquerque实际偏食阶段，树叶之间小孔形成太阳偏食的多个投影；影像由NASA/Jim Spann和Jefferson Beck提供），L271安全说明。影像用于证实实际光形，并非转载片段或指导实际日食观测。；一手来源：Harvard University Arnold Arboretum，Ned Friedman本人实地观测和摄影记录（2017-08-21偏食），https://arboretum.harvard.edu/stories/aristotle-a-solar-eclipse-and-the-tortuosa-european-beech/ ，L27–41：小叶隙将部分遮蔽的同一日面成像到地面及树干。NASA公开原理说明 https://science.nasa.gov/feature/solar-eclipse-guide/ 可交叉核对。自然小孔投影不是叶轮廓，也不是每个叶隙均形成清晰光斑；承接面角度、遮挡和叶隙几何影响像形。
- fx-1540：风浪汇聚将表层漂浮泡沫排成不规则风列：一手来源：H. Chang 等真实海上小尺度散布观测研究 Small-Scale Dispersion in the Presence of Langmuir Circulation, Journal of Physical Oceanography (2019)，DOI 10.1175/JPO-D-19-0107.1，https://journals.ametsoc.org/view/journals/phoc/49/12/jpo-d-19-0107.1.xml 。出版氏原摘要检索已读，但全文页面此次未能正常打开；因此现场观测细节以同作者实际大学实验室公开全文摘要为准：https://apl.washington.edu/people/profile.php?first_name=Ramsey&last_name=Harcourt ，L78–83；海面漂浮标记光学追踪约2小时，在持续风中原本分散的标记聚成大致顺风的若干条带，随观测进程变窄、汇聚，个别相邻条带合并。独立复审另回读共同作者Özgökmen公开原文 https://www.tamayozgokmen.org/ftp-pub/jpo2019b.pdf#page=1 （L16–32、L121–129），直接补证持续风中板片形成风列、相邻带合并及沿风与跨风运动分量。实验具体分钟与尺度只用于认识实测时间不是瞬间，不移作固定影视参数。；一手来源：Malarkey与Thorpe 2016整理既往实际海面影像和声学观测并作建模分析，Journal of Physical Oceanography 46(7)，https://journals.ametsoc.org/view/journals/phoc/46/7/jpo-d-16-0006.1.xml ，作者所属大学提供论文全文 https://pure.bangor.ac.uk/ws/portalfiles/portal/15974791/malarkey_jpo2016.pdf#page=3 ：§2，L94–164整理既往天然泡沫/有机物风列与声学观测，呈现不规则分支和形态变化；L119–123明确有的现存风列可能是早期汇聚遗留，并不证明当前正在收敛。不能推导每片水域都具该特征或既存条带必然仍在汇聚。NOAA官方资料 https://response.restoration.noaa.gov/sites/default/files/OWJA_2016.pdf#page=33 对泡沫、海藻及原自然漂浮有机物的汇聚带现象有直接图文说明；只借视觉机制，不提取海事操作方法或污染处理内容。共同支持原有风浪漂浮物进入大致顺风的表层汇聚带，条带形貌不规则。
- fx-1541：水下峡谷已定双层浊流贴坡分层推进：一手来源：E. J. Sumner 与 C. K. Paull, Swept away by a turbidity current in Mendocino submarine canyon, California, Geophysical Research Letters (2014)，DOI 10.1002/2014GL061863，https://agupubs.onlinelibrary.wiley.com/doi/10.1002/2014GL061863 。出版论文公开摘要实际直接观察到较密、较快的下层及较厚、低密较慢的上层。独立复审另回读作者大学正式论文存档 https://eprints.soton.ac.uk/371819/1/grl52248.pdf#page=1 。这是一宗具体自然事件而非所有浊流的固定模型。；一手来源：MBARI参与研究团队真实ROV观察、海底影像及科学解说，https://www.mbari.org/news/swept-away-deep-sea-robot-caught-in-underwater-avalanche-yields-new-scientific-insights/ ，L133/138–142和L148–154：事发流体有可辨不同阶段与层厚，悬浮沉积颗粒影响视野，比较淡薄的上层仍为运动水体；脉冲存在变化，最快处未必在前缘。这些物理依据用于描述既有事件中的观察效果，不移用设备回收、流速数字、实地操作，不能仅由颜色推断速度/密度。

## B158 新增专项资料依据

公开来源仅用于事实核证与原创数字视觉技法迁移，不表示新作品已经选用或实拍。

- fx-1542：水袖式术势让袖根光绫展开与回收形成独立余韵：一手来源：Emily Wilcox, Revolutionary Bodies: Chinese Dance and the Socialist Legacy (University of California Press, 2019)，导言 Locating Chinese Dance: Bodies in Place, History, and Genre，p.1–2；作者参与北京舞蹈学院Shao Weiqiu老师课堂的实地观察记录，https://scholarworks.wm.edu/bitstreams/d72baeef-fdf0-44b7-9427-0e8997f4c59d/download#page=1 ，本次网页直接回读PDF L3–26与L29–43。原示范是实际袖体相对于身体动作有自身舒展和归拢节奏、柔形展开到短暂停留再返回的观察。独立复审交叉读回出版社完整开放原本 https://webfiles.ucpress.edu/oa/9780520971905_WEB.pdf#page=20 ，L309–313及L323–329。书籍书目 https://doi.org/10.1515/9780520971905-003 。提取可迁移的柔形运动与表演关系，不摘抄实际演练动作序列、计拍及文字，也不声称中国古典舞的现代编创完全等同于历史舞台程式。；一手来源：Bucknell大学自己的Art of Chinese Water Sleeve艺术课堂纪实、教授Er-Dong Hu，https://www.bucknell.edu/news/cool-classes-art-chinese-water-sleeve ，L76–93有本校课堂实景、本人学员的水袖表演与教师课程描述，以实际衣袖端的长绸随人体形成流动造型。
- fx-1543：既有高温表面薄汽层托住水珠造成短滑与缓缩：一手来源：Tuan Tran, H. J. J. Staat, A. Prosperetti, C. Sun, D. Lohse, Drop Impact on Superheated Surfaces, Physical Review Letters 108, 036101 (2012), DOI 10.1103/PhysRevLett.108.036101，大学原作者论文存档 https://ris.utwente.nl/ws/portalfiles/portal/6665220/drop.pdf#page=1 ，本次直接回读论文L10–17，图2与L37–49，图5和L77–82。同步影像实测三种液面入射结果：接触沸腾、无接触薄汽层缓和回弹、无接触同时发生小滴喷溅；实际汽层非常薄，不能画成半尺厚的肉眼云层，也不能根据“热”一概断定温和模式。该项只迁移原确认条件下的保液形短弹，不复述实验设置、热参数或如何产生效果。；一手来源：Yim等，Leidenfrost flows: instabilities and symmetry breakings, Flow (2022), DOI 10.1017/flo.2022.5，https://www.cambridge.org/core/journals/flow/article/leidenfrost-flows-instabilities-and-symmetry-breakings/A1184E13E976A1762557C7E473163113 ，作者实测悬滴论文L526–531、§2.1 L560–576、图1，真实液滴在薄汽层上保持可移动、不润湿的液形，缓慢蒸发缩小；该实验使用限制移动的曲面承面，并没有要求固定跳跃轨迹。只取液形、汽膜隔离、相对时间尺度与既有相貌，不把某个实验温度、内流和秒数套作影视参数。原著同样说明长时液滴变化可以复杂，不能许诺每滴按相同方式最终消失。；一手来源：Leidenfrost wheels, Nature Physics (2018), https://www.nature.com/articles/s41567-018-0275-9 ，原作者公开摘要支持在无额外外场的适当情形下，汽层支承液滴的高移动性可伴随翻滚；并非每滴都自行同方向滚行。独立复审另核作者大学记录 https://www.research.ed.ac.uk/en/publications/an-experimental-study-of-bouncing-leidenfrost-drops-comparison-be/ 对碰至热面后真实回弹的条件性证据。
- fx-1544：既有火山灰柱近源短闪在真实羽流内部及边缘显枝：一手来源：C. Cimarelli等2016 Multiparametric observation of volcanic lightning: Sakurajima Volcano, Japan，Geophysical Research Letters，DOI 10.1002/2015GL067445，https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2015GL067445 。原出版摘要和检索摘录已读，全文网页未能直接打开。本次直接回读研究者VOLTA官方项目记录 https://volta-erc.com/portfolio-item/multiparametric-observation-of-volcanic-lightning-sakurajima-volcano-japan/ L7–19，研究本人在真实喷发中同步记录常速与高速影像，明确观察到近火山口灰羽发育中的放电，图像亦示相关空间关系。独立复审另实读研究者公开PDF https://volta-erc.com/wp-content/uploads/2022/05/2016_Cimarelli_et_al_GRL_Multiparametric-volcanic-lightning.pdf#page=3 L129–135、L218–220：实测枝形通道主要在灰柱中及边缘，有时向外伸出；L244–248温和泄灰中未记录可见闪电。研究图的彩色通道是时间分析编码，不当作自然雷电光色；无需套用某次现场尺度或速度。；一手来源：Martin Rietze在2013年樱岛实际拍摄灰柱雷光照片，由USGS官网收录 https://www.usgs.gov/media/images/sakurajima-volcano-ash-and-plume-lightning-february-2013 ，L4–17注明该摄影者和版权来源，不宣称为USGS自己的现场拍摄；照片只作为真实对应环境的证据，不下载、复制或发布图像。；一手来源（独立复审核对）：USGS作者真实观察研究 https://pubs.usgs.gov/publication/70283581 ，区分近源放电与闪电，作为条件性证据。

## B159 新增专项资料依据

公开来源仅用于事实核证与原创数字视觉技法迁移，不表示新作品已经选用或实拍。

- fx-1545：网纱幕前后照明交接让原幕后空间渐显：一手来源：Rose Brand制造商自有网纱说明 https://www.rosebrand.com/products/fabric/scenic-fabrics/scrim ，L511–520：疏孔网纱在合适前照、后景暗时可看似实景幕面；真实后景渐亮、纱幕前光降低后则能透见后景，仅可见性变换。Rose Brand自身图例与说明 https://www.rosebrand.com/blog/post/how-to-light-a-sharkstooth-scrim-part-2?postId=5436 ，L252–267图2、图3直接呈现渐透过程中后景开始显现而前幕尚受照，因此保部分幕面叠形；光源不合而溢到前幕时，幕面纹理仍然可见。只提取视觉关系及实际纱面前后画形，不转载图像、不抄灯具布置说明。；一手来源：Blackout专业幕布供应制作方的自有Sharkstooth Gauze实际成品与效果照片/说明 https://www.blackout.co.uk/portfolio/sharkstooth-gauze/ ，L57–64：在原受控的明暗和纱幕条件中前面被照看似实、后景亮渐可见、前光熄后几乎不可见，前后共同照亮仍可以形成两层空间视觉。照明条件并不是材料自行透明，更非所有普通织物都可做到。本条只迁移具体视觉演出。
- fx-1546：原有受振液面的驻波峰谷组成活态方格纹：一手来源：W. S. Edwards & S. Fauve, Patterns and quasi-patterns in the Faraday experiment, Journal of Fluid Mechanics 278 (1994), 123–148，DOI 10.1017/S0022112094003642，https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/patterns-and-quasipatterns-in-the-faraday-experiment/8FF2B22DE046BC52D144128237B9C194 ，L21–24原研究摘要（独审另一网页布局回读对应L456–458）明确周期激发液面产生稳定驻波、不同条件下条纹/方格/六角等形态，真实模式不由题材或美术任意指定，部分实验稳定图样与承器形状并非一一对应。；一手来源：C. Wagner、H. W. Müller、K. Knorr，Crossover from a square to a hexagonal pattern in Faraday surface waves（1999作者原稿），https://arxiv.org/pdf/patt-sol/9911001#page=1 ，L8及L22–35、L65–79（独审另一PDF文本提取布局L68–75、L102–126对应真实图形与反照）：真实视频图样能反映水面起伏；实验比较初始方格、随条件变化经过有缺陷/变形的暂态后达到六角稳定态，而变化并非瞬间。论文光学图样依赖表面形状及观测光路，不把计算色谱直接当真实发光，不复制实验频率、幅度、深度、装置等实做参数。；一手来源：M.-T. Westra、D. J. Binks、W. van de Water，Patterns of Faraday waves, Journal of Fluid Mechanics 496 (2003), 1–32，DOI 10.1017/S0022112003005895，https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/patterns-of-faraday-waves/629328BCD1F78F974DF0FE2E02832FC1 ，原研究摘要L461–464测量不同旋转对称模式及波场相位，包含阻尼机制。结合实际介质，原案已确认激发退减到不能维持现有驻波而进入衰减时，可表现逐步衰退而非新波源；单是略微减振不证明衰减或模式切换；无具体工况就不确定衰减时间或规则峰谷相位。
- fx-1547：水中反气泡的暗轮廓沿气膜开口退缩并留下残气：一手来源：S. Dorbolo, H. Caps, N. Vandewalle, Fluid instabilities in the birth and death of antibubbles, New Journal of Physics 5 (2003) 161, https://orbi.uliege.be/bitstream/2268/22574/1/2003_dorbolo_NJP.pdf#page=1 。实际大学原作者论文全文已读L7–13、L48–67（定义）、L100–115（暗缘全反射）、L126–150、图3、L170–179（示踪液短时保形及后续混合）；独审另一PDF提取布局对应暗缘L85–97、示踪液L152–171。直接高速观察确认液芯外是非常薄的气壳而非液膜里的气核；气液界面全反射能使照片中显深色边，某些情况下可出现干涉纹但不固定。壳膜出现破口后退缩前沿很快扩展，残气成实际气泡；作者也记录已有淡色示踪芯在接触外液时短暂保形、受实际流动影响后渐散。原论文不同静置/下沉条件有不同破膜过程，不从条件推演具体方向、速度或可见时长，不复述制备与破膜操作。；一手来源：Jun Zou等2013 Collapse of an antibubble, Physical Review E 87:061002, DOI 10.1103/PhysRevE.87.061002，作者原始摘要由PubMed公开 https://pubmed.ncbi.nlm.nih.gov/23848619/ L233–235：高速相机实测退缩气膜边产生多个小气泡，多数实测情形最终一个较大的残泡含主要气膜气体积；具体速度随条件变化。正文仅选已定有此终态的一个原创视觉案例，其他原稿可以只出现多小泡或其他残气形态。

## B160 新增专项资料依据

公开来源仅用于事实核证与原创数字视觉技法迁移，不表示新作品已经选用或实拍。

- fx-1548：拉长石内部层片定向晕彩与表面常规高光分离：一手来源：Emilia Götz、Hans-Joachim Kleebe、Ute Kolb，The hierarchical internal structure of labradorite, European Journal of Mineralogy 34, 393–410 (2022)，DOI 10.5194/ejm-34-393-2022，https://ejm.copernicus.org/articles/34/393/2022/ 。已回读L179–181、L208–217、L401–407：实测晶样内部交替成分层片与晕彩关联，层片不同取向可在不同掠角呈现效果，实际颜色和层片结构有对应。真实晶样观察见独审核对L266–268；L402–404作者测该晶样颜色与预计反射颜色可比。具体结构尺寸及角度没有挪作视频参数。；一手来源：Andrea Weidlich 与 Alexander Wilkie 的原数字渲染研究 Rendering the Effect of Labradorescence (2009)，作者大学PDF https://cgg.mff.cuni.cz/wp-content/uploads/2021/05/weidlich_2009_REL-.pdf#page=1 ，已回读P0 L7–27、L35–62以及P1 L103–122：通常灰基材在特定相对方向出现鲜明宽幅晶内色泽，微层片的反射、折射与干涉/衍射造成高度方向性；普通抛光面镜反射与晶内产生的色反射分别处理。区别于普通单层薄膜交替明暗带；恰好适用于原创数字视觉模型表达，不复制原渲染方案、公式、实物图或论文用例。；一手来源：GIA自身宝石资料与实物摄影 Optical Effects of Phenomenal Cabochons，https://www.gia.edu/gia-news-research/optical-effects-phenomenal-cabochons ，L8–10及L45–60，原图说明中真实拉长石呈宽幅蓝绿/其他颜色闪泽，来自内部结构；GIA自身摄影注明实际石样和图像版权，本文仅提取现象、不转载照片。晶域层片结构、方向与材料决定各自色泽，不保证任意石呈蓝绿或全部色谱。
- fx-1549：六射星光宝石的同源交叉光带沿原弧面迁移：一手来源：Masumi Saito 与 Yusuke Katsurada，Combination of Phenomena in Star and Cat’s-Eye Color-Change Sapphire (GIA 2022 Lab Notes)，https://www.gia.edu/gems-gemology/summer-2022-lab-notes-combination-phenomena-star-cats-eye-sapphire ，L14–23/30–42：GIA东京实验室实际观察双弧面星石，A面三组定向包体交叉及六射星形；另一面不同密度分布可有猫眼主带。这是一宗特殊实例，用以区分具体三组光带结构与普通泛光，不假定每颗石都有第二面星或变色。；一手来源：Karl Schmetzer等2015 Dual-Color Double Stars in Ruby, Sapphire, and Quartz: Cause and Historical Account，https://www.gia.edu/gems-gemology/summer-2015-dual-color-double-stars-ruby-sapphire-quartz ，L204–208、L324–341作者实际测样及机制：普通星形由弧面内定向细小针状包体散射/反射形成，另有双星的特定材料与包体层分布；本例只选原已确立的常见单颗六射星，不外推稀少双星。GIA官方实际摄影及宝石学说明 https://my.gia.edu/sapphire-quality-factor L45–61：星由交叉亮带形成，石相对光源倾转时同一星跨弧面连续移动；不是额外发光技能。；一手来源：Britni LeCroy，Glass Imitation of Star Sapphire (GIA 2021实际样品实验) https://www.gia.edu/gems-gemology/fall-2021-glass-imitation-star-sapphire L17–20及L30–36：作者检查到固定模塑六射玻璃仿纹，与真实随光或石转动迁移的光学星不同。Karl Schmetzer与Martin P. Steinbach 2022对真星光石英实物的连续观角照片和说明 https://www.gia.edu/gems-gemology/summer-2022-gemnews-three-rayed-asterism-quartz L13–23、L25–31，三射多星石英是特殊机制，不把其星数、形貌或新星出现套入一般单六射，只用于核实交叉光带随光/石/视向沿真实弧面移动、边界处可以透视变形。这些皆是原研究或机构实际实物资料，不作消费鉴定、不复制图像。
- fx-1550：弹性力致发光织段随衣料实际伸缩形成局部运动光：一手来源：Jing Zhang等复旦研究团队，Flexible and stretchable mechanoluminescent fiber and fabric, Journal of Materials Chemistry C, 5, 8027–8032 (2017), DOI 10.1039/c7tc02428b，作者实验室原论文全文 https://penglab.fudan.edu.cn/Assets/userfiles/sys_eb538c1c-65ff-4e82-8e6a-a1ef01127fed/files/2017/188.pdf#page=1 ，L14–27、L75–94、L115–128、L147–154、L196–208，以及图4 L283–286/L318–322实际织带和纤维在伸缩中的照片。作者建立可在拉伸、释放中出光的弹性纤维，响应受形变/材料及机械历史影响；所展示绸/织物是特殊具该属性材料，不等同普通衣料。原研究不同颜色由既定成分及结构支配，不能把某款绿光随力自动转全谱。只提取实际出光与织物形变共同发生的视觉关系，不使用配比、制造法、参数、测试方法或原图。；一手来源：Hong In Jeong等2025 Super elastic and negative triboelectric polymer matrix for high performance mechanoluminescent platforms, Nature Communications 16:854, DOI 10.1038/s41467-025-56007-5，论文全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC11747495/ ，L333–348及Fig.5：实际纤维织物人体运动视觉研究用于坐起时膝部等已有动作造成织段变形，具体材料光学信号随形变发生变化；多个材料表现有差异，某些超出弹性范围便失效；不是只在外部手掌或压力点起亮，也不证明任意服装已有此属性。独审核原PDF https://pmc.ncbi.nlm.nih.gov/articles/PMC11747495/pdf/#page=1 图3 L424–438/L449–453及L571–574、L639–645、L738–742：伸展、释放回缩、弯曲均可能有发光，只按原材料及动作，不规定固定应力/亮度关系。独立补充Jeong等2017本人大学资料 https://scholar.dgist.ac.kr/handle/20.500.11750/6523 L72–75有原人类动作驱动的专用纤维与编织织物实验摘要。

## B162 新增专项资料依据

公开来源仅用于事实核证与原创数字视觉技法迁移，不表示新作品已经选用或实拍。

- fx-1551：远雷暴上空短暂横展的薄层红辉环：一手来源：U. S. Inan、C. Barrington-Leigh、S. Hansen、V. S. Glukhov、T. F. Bell、R. Rairden (1997), Rapid Lateral Expansion of Optical Luminosity in Lightning-Induced Ionospheric Flashes Referred to as 'Elves', Geophysical Research Letters 24(5), 583–586，论文作者保存镜像 https://wellbeing.research.mcgill.ca/vlf/optical/fly/lateralExpansion.html 。直接回读L8–14、L19、L24及L30–33、L49–51、L60–62，确为首次短时间直接量测横向扩张，两例与模型一致，极薄高空光层独异于红色精灵；观测图像因时间积分有时只呈弥散微辉，真环中心可能因别的实际现象遮住。没有要求普通摄影或肉眼一定见到完整环，未引用真实测量的设备、场强或具体传播速度及其模拟参数，不作放电技术、武器或实际观测指导。；一手来源：R. T. Newsome、U. S. Inan (2010), Free-running ground-based photometric array imaging of transient luminous events, JGR Space Physics 115 A7, DOI 10.1029/2009JA014834，期刊原文 https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2009JA014834 。已回读L69–70、L96–113，确有2008地面观测，记录中ELVES比红精灵多见但极短，呈高层迅速扩张光环；红色精灵呈可分辨放电丝，辉环与其不可互换；L125–133指出普通视频检测远低于高时间分辨率观测，不能将其实际时程固定为数秒。；一手来源：ESA ASIM科学团队2021实际报告 https://www.esa.int/articles/about-us/directorates/human-and-robotic-exploration/genesis-of-blue-lightning-into-the-stratosphere-detected-from-the-international-space-station L233–234、L255–258，团队测到云顶瞬闪伴随高空扩张辉环。Neubert、Chanrion等2021同论文作者机构原摘要 https://orbit.dtu.dk/en/publications/observation-of-the-onset-of-a-blue-jet-into-the-stratosphere/ L39–43，ASIM记录含ELVES。该次观测还包含蓝喷流，但本例不要求或新增喷流，若原云闪不在视域也不额外生出。2018 ASIM早期记录 https://www.esa.int/articles/first-light-for-the-storm-hunter L218–226当次事件科学家仅推断是ELVE；不用作单独的确证，确证由前述直接观测论文及2021机构原始结果支撑。；一手来源：NASA APOD 2025-12-23 https://science.nasa.gov/image-article/apod-2025-december-23-red-sprites-and-circular-elves-lightning-over-italy/ L243–249，Valter Binotto真实视频帧摄影署名，公开图片资料说明宽环和红精灵通常各自出现且难共同捕捉；此图只是罕见同现的实物影像参考，不复制原图、地景、色值或额外红精灵；真实色相随观测光谱、环境及相机显色，原例暗红/红橙是原创表述而非硬规则。
- fx-1552：近全食时浅色承面上的细弱游动影带：一手来源：Laurence A. Marschall、Rita Mahon、Richard C. Henry (1984) Observations of Shadow Bands at the Total Solar Eclipse of 16 February 1980，Applied Optics 23(23):4390–4393 DOI 10.1364/AO.23.004390，作者所在学院正式开放作者摘要与出版信息 https://cupola.gettysburg.edu/physfac/80/ L25–56，直接回读L44–46：实测全食紧邻前后短时光量变化，频谱符合与大气闪烁相似的变化，空间分散检测提示扰动的短暂性。依据支持大气相关性，但不外推精确固定条带速度、频率、色彩或出现次数，不复制受版权保护的论文全文、实验数据与操作方案；PubMed着陆页本轮直接入口遇验证，不依赖该页。；一手来源：Quann、Daly (1972), The shadow band phenomenon, Journal of Atmospheric and Terrestrial Physics 34, DOI 10.1016/0021-9169(72)90144-4，NASA Goddard作者研究记录 https://ntrs.nasa.gov/search.jsp?R=19720043476 L14–16、L33–51。NASA NTRS现存原论文摘要记载1970全食实际测量影带亮度与运动，实验解释支持空气密度扰动在窄日面照明下显现，不将这项研究结论泛化成每次日食机制已完全确定。；一手来源：NASA GSFC 2017 Total Solar Eclipse 项目资料 https://science.gsfc.nasa.gov/attic/eclipse2017.gsfc.nasa.gov/exploring-shadow-bands.html L10、L13–20，公开实际照片（原摄影师 Franz Kerschbaum，2006埃及全食）与影片说明：浅素表面在全食附近可能呈移动的细弱、近乎平行、不完全均匀的明暗波纹，且每次、每地的强度、方向、速度不能事先保证。L17–20明确归因仍研究中，不把实际相位看作单独充分条件。相同机构2024官方 https://science.nasa.gov/eclipses/future-eclipses/eclipse-2024/what-to-expect/ L272–274、L287–300区别全食附近影带、日面边缘亮点/钻石环、日冕以及环境整体照度，影带可见于地面/建筑外墙且较弱，无需角色直视日面。
- fx-1553：火山浮石筏在海面由疏密颗粒形成漂移边界：一手来源：Martin Jutzeler、Robert Marsh、Erik van Sebille等2020, Ongoing Dispersal of the 7 August 2019 Pumice Raft From the Tonga Arc in the Southwestern Pacific Ocean, Geophysical Research Letters 47(5), DOI 10.1029/2019GL086768，原期刊全文 https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2019GL086768 L266–275、L279–280、L290–299，及大学机构原全文 https://eprints.soton.ac.uk/439276/1/2019GL086768.pdf#page=2 P1/印刷2页L94–112、P2/印刷3页L164–179、P3/印刷4页L184–195。直接观测有船员照片、采集样块、卫星逐日记录。图1实样灰到浅棕、多孔，颗粒尺度有差异，近现场见紧密区域与松散条片；大且厚密筏区水面起伏比相邻开水面弱，不能说所有区域浪幅一样缩小。后续分散包含数日至数周形态变化，不用具体速度缩成几秒；原研究还讨论细碎屑变色、漂移模拟和实际航行风险，本条不新增此等未设事件或做航行实操。；一手来源：NASA Earth Observatory 2019-08-23, A Raft of Rock，https://science.nasa.gov/earth/earth-observatory/a-raft-of-rock-145490/ L267–275、L283–289。直接Landsat8天然色影像，追踪该面积庞大的海面固体颗粒覆盖区及随后移位、分散。NASA卫星照片显示地理尺度；不将卫星顶视中亮部搬作每块近景岩粒发光，不复刻真实地点或原影像。；一手来源：Kristen E. Fauria、Michael Manga、Zihan Wei 2017, Trapped bubbles keep pumice afloat and gas diffusion makes pumice sink, Earth and Planetary Science Letters 460, DOI 10.1016/j.epsl.2016.11.055，原作者科研库全文 https://escholarship.org/content/qt5032h14q/qt5032h14q.pdf#page=2 ，实读L42–54、L134–137、L430–440、L523–530。真实岩样X射线显示部分孔隙可保留气体，足量滞气方能使岩体浮于水面，气体逐渐扩散流失、孔隙进水可以使部分岩体沉没；不将所有颗粒永远浮在水面，不推算精确浮力、吸水或沉没时长，不增这场原本没有的下沉事件。

## B164 新增专项资料依据

公开来源仅用于事实核证与原创数字视觉技法迁移，不表示新作品已经选用或实拍。

- fx-1554：薄层双液界面径向指进长出异长扇枝：一手来源：Jing-Den Chen (1989), Growth of radial viscous fingers in a Hele-Shaw cell, Journal of Fluid Mechanics 201:223–242，原论文大学科研镜像 https://web.njit.edu/~kondic/capstone/2015/chen_jfm_89.pdf#page=1 。直接回读摘要、引言L9–19、L30–39及实验两种液体关系L85–87，确认受限平面内较稀液体驱替较黏液体可产生界面失稳、被驱相在枝隙保留；§3.1 L129–143说明不互溶实验的原边界波动、指端外伸成扇枝、部分增长端分裂、较大枝遮蔽较小枝的竞争现象，并有时间序列实拍。Fig. 1与后文区别互溶和不互溶实例；本条主要依据不互溶分支，不推广材料配制、时间定量或范围。该论文为受限体系内界面研究，不是要求在任意开放水面、自由气液界面或预刻台面上具有同样形态。；一手来源：Sada Nand、Vandita Sharma、Santanu Kumar Das、Srikant Sekhar Padhee、Manoranjan Mishra (2022), Effect of Hele–Shaw cell gap on radial viscous fingering, Scientific Reports 12:18967，DOI 10.1038/s41598-022-22769-x，原开放论文 https://pmc.ncbi.nlm.nih.gov/articles/PMC9643496/ ，可检索期刊原PDF Fig.1、2 https://www.nature.com/articles/s41598-022-22769-x.pdf#page=3 。直接回读原Fig.1两排时序照片：实例一有枝端分岔、枝并合及短枝竞争；改变间隙后，比较组发展为较圆的起伏周界，在相同其他条件下不呈同样长枝。Fig.2对比间隙与黏度反差。此次PMC网页复读遇验证页，但已取原期刊PDF图及原文内容；2022研究讨论互溶流动，作为受限几何和参数不充分、并非一律多级分枝的条件反例，不用于证明不互溶界面具体厚度或动态定量。本卡主要不互溶机制由Chen原实拍支持。
- fx-1555：悬浮反光微片随流体取向显出游移暗亮绸纹：一手来源：S. Goto、S. Kida、S. Fujiwara (2011), Flow visualization using reflective flakes, Journal of Fluid Mechanics 683:417–429，DOI 10.1017/jfm.2011.299，期刊作者摘要 https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/flow-visualization-using-reflective-flakes/F0B9D0C9FCBE716EEECBF1C955F35CA5 。直接回读期刊摘要及同步实拍补充描述，明确取向影响亮暗而不能仅由亮度逆推流场。作者原实验报告 NIFS https://www.nifs.ac.jp/report/annrep11/pdf/374.pdf#page=1 L36–64，Fig.1对照同一球体流的实拍与模拟图样；L39–45均匀空间内反照非均匀可由微片取向不均引致；L48–60三道在该实例各方向持续较亮的环来自各向同性取向区，其他区亮度又依光线入射和观察方向而不同。同一次观察不能读出唯一的取向或流场，避免亮纹=粒子聚集、单一速度、剪切的错误。；一手来源：Daniel Borrero-Echeverry、Christopher J. Crowley、Tyler P. Riddick (2018), Rheoscopic fluids in a post-Kalliroscope world, Physics of Fluids 30:087103, DOI 10.1063/1.5045053，原作者全文 https://people.willamette.edu/~dborrero/Library/Borrero2018.pdf#page=2 。L8–10、L28–38明确微反光片非各向同性、定向散射实现定性不同流域；一般流动并不可等同简单剪切流，粒子运动较复杂。原Fig.1展示明暗纹带、Fig.4连续漩动及尾迹影像；当前数字写法只提炼整体柔亮细纹、卷弧、材料透反光关系，不外推实际纹色、数值、速度、时间，亦不复制论文材料配方及仪器做法。；一手来源：Florian Hecht、Peter J. Mucha、Greg Turk (2010), Virtual Rheoscopic Fluids, IEEE Transactions on Visualization and Computer Graphics，DOI 10.1109/TVCG.2009.46，作者原全文 https://sites.cc.gatech.edu/people/home/turk/my_papers/rheoscopic_fluids.pdf#page=1 。摘要、引言及取向场讨论直接回读，区分真实实验的反光微片与依流体运动、入射光及视角的虚拟视觉呈现。不是已证明某模型可精准复现，不以图案反求定量流动。
- fx-1556：双轴晶体透光在观测面形成夹暗隙的同心双环：一手来源：M. V. Berry、M. R. Jeffrey、J. G. Lunney (2006), Conical diffraction: observations and theory, Proceedings of the Royal Society A 462:1629–1642, DOI 10.1098/rspa.2006.1680，作者原论文存档 https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry387.pdf#page=1 ，§2原实验结果 https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry387.pdf#page=3 。直接回读摘要L7–18及§2 L83–90、L109–115、L125–138，Fig.2在未对齐时两点与月牙形过渡至适用条件同心亮环；Fig.3实际在不同取样平面投影出的窄双环夹暗环、远离焦平面时外环变宽变弱、内缘出现次级细环，更远时外环退去，内环收成中心亮斑并伴细弱圆纹。论文是实际光学平面观测记录，不证明清空气能自行显露实体光锥或光环向外扩张；不复制具体光学装置布置、晶体类型、技术参数、实测图像或真实操作。；一手来源：A. Turpin、Yu. Loiko、T. K. Kalkandjiev、H. Tomizawa、J. Mompart (2015), On the dual-cone nature of the conical refraction phenomenon, 作者原创研究全文 https://arxiv.org/pdf/1505.04933#page=1 。直接回读摘要L11–19、引言L22–38、两环干涉条件L172–184及Fig.1、Fig.2，说明双环暗隙要求特定光束、双轴晶体光轴相符及足够显微结构可分辨等条件；不同入射偏振可只显单环，偏振也会影响图纹。原稿§3提供实测，本候选只取视觉反例，不以实验装置、偏振器件制作方法或公式进入生成提示词。

## B166 新增专项资料依据

公开来源仅用于事实核证与原创数字视觉技法迁移，不表示新作品已经选用或实拍。

- fx-1557：薄柔平片随同一润湿液滴渐缩向内弯成封套：一手来源：Charlotte Py、Paul Reverdy、Lionel Doppler、José Bico、Benoît Roman、Charles N. Baroud（2007），Capillary Origami: Spontaneous Wrapping of a Droplet with an Elastic Sheet，Physical Review Letters 98, 156103，DOI 10.1103/PhysRevLett.98.156103，期刊原摘要 https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.98.156103 ，机构保存已发表原论文 https://yakari.polytechnique.fr/Django-pub/documents/py2007rp-1pp.pdf#page=1 。直接回读摘要、L46–55、L56–85和L86–111：液滴预先润湿柔片至各角，随后逐渐蒸发，柔片被表面力持续向较小滴体包覆；三角片的三角点向内、可形成四面体近似封套，片侧接近平而弯折集中于边，继续蒸发可见屈曲。方片可由四角内收切换成近圆柱形体，说明实际最终形制取决于原平片几何；较厚或尺寸不足的片材不能完成封合而又打开。原论文描述实际小尺度系统，不等于大尺度普通粗硬纸片、落一滴即瞬间三维折叠或凭空新增结构的可行性证明。；一手来源：同作者原预印版本 https://arxiv.org/pdf/cond-mat/0611682#page=1 ，L47–89、Fig.1(a)(b)实拍时间序列直接查阅，方与三角原片受真实滴液缩小逐渐弯成截然不同的立体形态，每组图的完整实验时间约半小时。该证据限制正常短镜只取原时程内发生的一段弯折；已设延时叙事方可展示完整长时变化，不增设蒸发加速能力或指定秒数，也不要求任何材质同时呈同样速度或闭合结果。原研究器材、配方参数与实验影像未纳入提示词。
- fx-1558：向日薄云缘内细弱条彩与不规则珠母斑随云区显隐：一手来源：Joseph A. Shaw、Paul J. Neiman（2003），Coronas and iridescence in mountain wave clouds，Applied Optics 42, 476–485，DOI 10.1364/AO.42.000476，作者研究机构原论文 https://www.montana.edu/jshaw/documents/Coronas_ShawNeiman_AO2003.pdf#page=1 。直接回读引言 L13–41 与 §3C L558–596、§4 L597–609，实读 Fig.1、Fig.8(a)(b)原始观测照片 https://www.montana.edu/jshaw/documents/Coronas_ShawNeiman_AO2003.pdf#page=6 。薄透云内小粒子向前散射；不同云区的局部粒径分布可显较散乱的云纹色斑，云光学厚度影响色泽可见性。照片同时有平滑浅彩带与斑驳云丝浅彩；研究分别推断液滴和冰粒条件，并不支持仅液态或仅冰态才出现。仅取局部色带与真实云层贴合，不套论文推定粒径/时间数值。；一手来源：Philip Laven（2017），Iridescent clouds and distorted coronas，Applied Optics 56, G20–G25，DOI 10.1364/AO.56.000G20，作者原论文 https://www.philiplaven.com/Publications/AO-56-19-G20a.pdf#page=2 。直接查看 §2–4、Fig.2（两实物照片间隔约4分钟，颜色形态发生变化）和 Fig.6–10 https://www.philiplaven.com/Publications/AO-56-19-G20a.pdf#page=3 ：云缘窄带或较宽的色斑多种形态，部分综合色域位于云内，一些情况云华彩环表现与云虹彩之间并非绝对分界；近前向散射中的粒径与角度关系，可作为局部色带随实际云区和视角条件变化的依据。此处不将某次变化压缩为正常数秒，也不以该研究的干涉解释作为全部云虹彩的唯一模型。；一手来源：Philip Laven、Len Hall（2026），Iridescent colored bands on clouds，Applied Optics 65(9), C1–C6，DOI 10.1364/AO.580006，原摘要 https://pubmed.ncbi.nlm.nih.gov/41842222/ 及作者原全文 https://www.philiplaven.com/Publications/AO_65-09-C1a.pdf#page=3 。实读摘要及 §3 L124–147，研究借影向估计日向、结合既有云缘局部不同滴径解释窄彩带，明确不是仅凭颜色即可判定物理参数；§1 Fig.1(a)(b)正文还指出有弱色摄影经饱和度增强才显清楚的条带样本（不把增强后的色彩饱和程度冒称原相机记录的强度）。与前两篇原观测及实际可视形态互证。本候选用柔色条带和珠母彩斑的原创美术表达，不拷贝任何研究照片、光路测量过程、角度值或数字模拟参数。

## B168 新增专项资料依据

公开来源仅用于事实核证与原创数字视觉技法迁移，不表示新作品已经选用或实拍。

- fx-1559：失稳漂冰侧翻换面并使波列向外传播：一手来源：J. C. Burton、J. M. Amundson 等，2012，Laboratory investigations of iceberg capsize dynamics, energy dissipation and tsunamigenesis，JGR Earth Surface 117 F01007，DOI 10.1029/2011JF002055，期刊全文 https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2011JF002055 、作者原论文 https://www.jcburtonlab.com/uploads/4/8/5/9/48592089/laboratory_investigations_of_iceberg_capsize_-_2012.pdf#page=1 。直接核读§1 L218附近、§2.2 L248–291（简化的独立浮体，非贴底冰块；尺度相似性的限制）、§3.2 和 §4.1 L363–394（不同几何浮稳，非任意冰块必翻；存在稳定斜角及需克服势垒情形）、§4.2 L395–421 Fig5（侧翻伴随横移、上下浮动和减衰余摇）、§4.3 L422–435 Fig8（翻覆发生之后直接测得波峰与波谷在远于冰体中心处出现，非瞬间万里同高）、§6 L457–459（实验均匀水槽；场域实际湍混作用不可随意精确量化）。原实测为塑料方体模拟漂冰，不把实验转角、容器尺寸或波高比例套自然冰山；论文能量多数在水体耗散、波列份额相对小，明确不将整个翻覆能量写成夸张的高浪。；一手来源：V. Heller、F. Chen 等，2019，Large-scale experiments into the tsunamigenic potential of different iceberg calving mechanisms，Scientific Reports 9:861，DOI 10.1038/s41598-018-36634-3，公布全文 https://www.nature.com/articles/s41598-018-36634-3.pdf#page=1 和机构版本 https://repository.tudelft.nl/record/uuid%3A5ba8c128-10a4-4791-917f-6b75a8865f53 直接核读论文摘要：已浮漂体倾覆与重力主导高处坠落等机制具有不同波幅；浮体倾覆不能按高处物质坠落的波幅写。此处只保留有尺度依据的画面与相对到达，拒绝把试验量化结果直接作为任意海岸浪高。NYU现场摄制者资料 https://nyuad.nyu.edu/en/news/latest-news/science-and-technology/2018/july/scientists-capture-breaking-of-glacier-in-greenland.html L127–148 记录多种翻覆及2018年实景影像将约30分钟浓缩为90秒，进一步区分实际时间与影像延时。
- fx-1560：流星退场后化学发光余迹随高空气流弯绺扩散：一手来源：L. E. Cordonnier、K. S. Obenberger、J. M. Holmes、G. B. Taylor、D. Vida（2024），Not So Fast: A New Catalog of Meteor Persistent Trains，JGR Space Physics，DOI 10.1029/2024JA032643，期刊全文 https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JA032643 ，作者原预印稿 https://arxiv.org/pdf/2407.18344#page=3 。直接核读摘要L195–198、§1 L199–207、§1.1 L208–241：母流星离开后的持久光迹自身化学发光，有别于阳光散射的烟迹；高空不同高度的风场导致可见轨迹的局部位移不同，带来相对拉伸、弯绺和亮点，扩散影响光迹的形态和发光维持但具体光化学贡献仍未完全确定；新样本也包括慢、暗母流星产生的长寿光迹，不以肉眼亮度为必然条件或阈值。直接截图阅读预印本第3页Fig1六幅原相机时序图（0秒、6秒、30秒、1、2、3分钟；同一轨迹先留细弧再出现偏折并逐步弱散；该个案仍存至少22分钟后移出相机视域，不等同最终消失）。图注明示所有余迹图使用同一颜色映射，母流星图的上限另调；彩色可视化不代表人眼实际色与强度，不复制图色，也不将22分钟缩写成固定3秒。原建议弱银白仅为原创夜景美术可读表达。；一手来源：Y. H. Kim、J.-K. Chung、Y.-I. Won（2004），Observation of a persistent Leonid meteor train with an all-sky camera，Journal of Atmospheric and Solar-Terrestrial Physics，DOI 10.1016/j.jastp.2004.03.007，原刊摘要与结论 https://www.sciencedirect.com/science/article/pii/S1364682604000811 。直接核读：Mt. Bohyun 原始全空相机记录的2001年11月17日光迹初现为近东地平弧，随后向天顶方向伸展，从19:18至19:41 UTC仍有图像可辨；作者以方向随高度变化的风剖面解释该弧形，并进行轨迹拟合。此个案验证大范围夜空形态随实测时程可改变，非所有流星形态都是同一弧，也不靠观测单图确定风速，和Cordonnier的多样本分析相互支撑。

## B169 专项原位纠错

保留原稳定编号、名称、分类及历史版本。根据可复查的自然光物理证据、已有适用范围及原创影视教学例，纠正同一方法的错误说法。
- fx-408：把谷壁照明的可见先后与普通帧尺度不成立的光程延时区分。
- fx-962：普通反射不是发光储能；余亮须有仍存在的入射光、实际材质发光或明确的视觉表现依据。
- fx-870：全场环境镜只在真实摄影目的适用时选择。
- fx-1109：接地前已存在的光可以照地，新增接触回光依实际触发。
- fx-1349：接触环是局部接面效果，不限定全部招式和场域尺度。
- fx-1521：有真实接触及兼容造型时，三维国漫亦可采用短暂图形冲击帧并恢复主画风。

## B170 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-674：同一方法原位修订，保留名称、分类及历史。
- fx-1561：水下片状空穴间歇脱成白泡团并在压力恢复处消散。- Ahn, Jeong, Park & Kim实验原文：*An Experimental Investigation of Coherent Structures and Induced Noise Characteristics of the Partial Cavitating Flow on a Two-Dimensional Hydrofoil*, Fluids 2020 5(4), 198，https://www.mdpi.com/2311-5521/5/4/198 。可访问正文 §3.3 图9为片状空穴周期生长、脱离后卷入下游与新片状生长；§3.2 图7–8为低压泡体发展和压力恢复后缩小、崩塌的高速实测。其图示速度很快且不同流态并非都一样，故只在原有高速记录/慢放时展现单次细节，普通镜表现宏观闪动。 - Hutli, Nedeljkovic & Bonyár, *Dynamic behaviour of cavitation clouds: visualization and statistical analysis*, J. Braz. Soc. Mech. Sci. Eng. 41:281 (2019), https://link.springer.com/article/10.1007/s40430-019-1777-9 。实际高速影像中泡团的崩塌和退散随局部工作条件改变，轨迹中可出现不同阶段；不普推新的破坏或统一固定时窗。 - 可迁移方法为数字视觉创作，非设备操作：现有水下装置同一构件、贴面相变区、脱落泡团随流下游消散。原设条件不符时改用其他水泡/凝雾的原有方法。 - 全语义查重：B169 A/B/C/D/F 4202条全文查关键词“空化、穴蚀、气蚀、片状空穴、汽泡云、压力恢复、低压区”无同义命中；逐读 fx-394/722/799/1209/1215/1350/1442/1475/1543/1290，与气泡在原泥沟撑破、气腔穿槽/液滴冲击、加热沸腾、发光浮泡、凝胶已有气腔变形、水下圆口排气的泡环、冰中封存气泡、热面蒸汽膜及湿空气凝雾锥均有机制差异。这里不是已有气体注入或气腔受外力变形，而是明确的既有流态相变与脱落泡云；无重复。 - 主动研究时另核实滚动快门文献 Basler https://docs.baslerweb.com/electronic-shutter-types 及 Oxford Instruments https://andor.oxinst.com/learning/view/article/focus-on-cb1 ，但跨库已有 D s106-rolling-shutter-recording-not-world-deformation、s148-light-flicker-banding-recorded-frame-not-room-light 等两条详尽专业技巧，因此不造同义 F 新项。

## B171 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-946：同一方法原位修订，保留名称、分类及历史。
- fx-1562：日照雷云云冠附近的冠闪亮羽短促摆移。- Graves、Gall、Vonnegut 1971，《Meteorological Phenomenon called Crown Flash》，Nature 231,258，https://www.nature.com/articles/231258a0 ，作者公开摘要（全文需订阅）记载活动积雨云顶部邻域发生突然增亮，与云团中的一次闪电同步开始并迅速向上、向外变化。这证明该次云冠事件的现场报告，不能推论每一场雷闪都会引发冠闪，也不据此延长常规时窗。此前Gall、Graves 1971原始现场记录 DOI https://doi.org/10.1038/229184b0 ，本次只核正式书目与检索存留摘要，全文未读，不作为额外独立定律。 - Tufaile等2020《Jumping Sundogs, Cat’s Eye and Ferrofluids》原文 https://www.mdpi.com/2410-3896/5/3/45 ，§1及Fig.1(c)展示记录者2015视频中三幅不同状态的云冠附近亮羽及其位置、角度变化。实看图 https://mdpi-res.com/condensedmatter/condensedmatter-05-00045/article_deploy/html/images/condensedmatter-05-00045-g001-550.jpg ，现场图在左下(c)，从倾斜细亮羽到较弱亮斑再到另一倾斜位置，暗积云和大体日照背景仍可辨；(b)/(d)为类比实验，不可当大气真实成片。该文把阳光与变化电场中的云冠冰晶相互作用表述为可能解释，不能据声画唯一判定电场或认定特定闪电因果。 - Foster、Hallett 2002《The alignment of ice crystals in changing electric fields》原论文公开摘要及引言 https://www.sciencedirect.com/science/article/pii/S016980950200008X ，实际实验验证冰晶取向对变化电场的响应，并论及与散射和反射观测的关系；该实验不是证明单次冠闪成因。仅迁移视觉因果，不复制试验或放电操作，不输出参数。 - 场景应用是大远景天幕异常光，不替人物增加能力或实际地面作用。亮羽、入射日光、云峰的尺度与相对位置对应参考现象；光纹变化和真实云体运动分离，既有云闪可同时演示但不要把雷闪当普遍触发。颜色及形态因现场与成像不同，原观察时间按真实状态表现。 - 全B170 A/B/C/D/F 共4206条初筛：冠闪、冠闪光、跳动或跃动幻日、电场/冰晶共现、云顶亮羽或摆移及日光雷闪组合等零明确同义。扩大光柱、光晕、幻日、高空云与雷暴等词91条，二、三字符TF-IDF全文前24结合内容核查。fx-423雷云凹边背光扩环依云遮；fx-1305同高幻日围绕太阳、fx-1447冷夜灯源竖光柱；fx-1334云隙光依云遮、fx-1558薄云虹彩来自颗粒散射；fx-1468/1551高层红色精灵或ELVES自发光、fx-1142雷云内透光；fx-401云雾冰晶随真实风路旋流、fx-1555器皿内反光微片随流态取向均不同。新增是原有日照条件下天象冠闪的快速方向性光纹变化和云体相对缓变的同场景观感，不是再造术式、局部手光或水下空化。 - 同时筛查效果卡边界中的远景/全景约束和场域规模。fx-119、167、352、382、414等原局部真实作用域限制关系有效，不是镜头尺度禁令；保留。实际H3单次画面不足以归因知识卡；本轮只原位纠错有明确科学证据的fx-946，不删除其他条目。

## B172 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1563：预润玻璃杯内壁的酒泪前沿上移与回滴。- Dukler、Ji、Falcon、Bertozzi，2020，《Theory for undercompressive shocks in tears of wine》，Physical Review Fluids 5,034002，原论文书目信息及作者摘要：https://journals.aps.org/prfluids/abstract/10.1103/PhysRevFluids.5.034002 ；已实读作者2020年修订公开全文 https://arxiv.org/pdf/1909.09898 （第VI节和图10、图11，第VII节）。图10为实测相继四幅俯视，图11同一现象俯视/侧面及辅助投影，能辨同一杯内液面、从弯月液缘向上缘外移的弧形前沿，局部滴舌在弧形边界变得不稳后穿过其后薄层向主体液体下行；左半图像用反射增强可见性，不代表成像中的新物理光源。正文说明预先润湿的杯壁上，前沿经过后膜层较薄，局部扰动使滴珠沿相反方向回流。作者指出反向欠压缩波模型能说明该实验，但对普通玻璃杯曲率、滴间距、完整长期动力学仍有边界。本方法只迁移有证据的可见行为和方向对照，不将实验的杯型、参数、形状、复现时长写进通用提示词。 - Nikolov、Wasan、Lee，2018，《Tears of wine: The dance of the droplets》，Adv Colloid Interface Sci 256:94–100，DOI 10.1016/j.cis.2018.05.001，已核作者公开摘要 https://pubmed.ncbi.nlm.nih.gov/29776585/ 。其报告自身实验所得的液缘不稳导致滴珠沿润湿固体下滑并形成一列滴珠；还观察到一段时间内循环或上下摆动，后因润湿性质逐步改变而停止。两项研究的实体实验支持酒泪并非简单倾倒、单由蒸发或所有液体挂壁现象，具体形成、间距、次数、消退时间不泛化；不以挂杯推断质量、成分、酒精度。本条不复制实验程序或参数，仅做原创数字视觉指令。 - B171 全4211条（A732 B650 C646 D621 F1562）全文与线索扫描：酒泪、酒腿、酒脚、挂杯、表面张力梯度、Marangoni各种译名、杯壁、弯月面等直接机制字面在正式记录中无命中；扩大至液膜、薄膜、酒液、湿壁、润湿、挂滴、液脊、沿壁、回滴、挥发、爬升、液滴、毛细等词命中59条，按完整正文的二、三字符TF-IDF检索前25条并结合扩大筛查。最近的fx-1546为受振液面驻波方格，fx-1291磁流体尖峰响应，fx-1215发光浮泡破裂返滴，fx-1052为液膜破口拉丝，fx-1554是受驱双液界面径向指进，fx-047为容器连续水幕和飞沫，fx-714微细刻槽的毛细分流，fx-1543热表面汽垫托珠短滑，均不涉及预润器皿蒸发相关前沿沿壁上移与相反方向回滴的同时表现；C glass-keeps-splash-away-from-actor 是玻璃隔挡水溅，B prop-translucent-contents-different-fill-states与opaque-label-does-not-change-bottle-fill记录静态液位结构，D s141-waterdrop-entrained-bubble-brief-plink关注水滴入水时气泡对应滴响，不能替代该动态视觉方法。本条不是同色/换道具新名；是明确的薄膜前沿与滴珠方向相反的局部真实效应，适用于原有场景资产与叙事许可，模型可自主选用、调整或舍弃。 - 本轮未发现需凭上述新证据强行改动其他稳定ID的同类条目，F同ID纠错暂为零；不从关键词将艺术夸张、话语限制或单次成片失败误判为知识卡错误。

## B173 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1564：含羞草受触后成对小叶沿羽轴相继合拢。- Hagihara、Mano、Miura等，2022，《Calcium-mediated rapid movements defend against herbivorous insects in Mimosa pudica》，Nature Communications 13:6412，DOI 10.1038/s41467-022-34106-x，论文 https://pmc.ncbi.nlm.nih.gov/articles/PMC9663552/ 与出版者PDF https://www.nature.com/articles/s41467-022-34106-x.pdf 。Introduction、Results首节及Fig.1a/b、Supplementary Movies 1/2记录相邻小叶沿羽轴依次动作，叶枕组织体积变化引起折叶；另有叶柄下垂的情况。论文以荧光标记辅助观察生理信号；真实电影自然画面不应将实验荧光当成植物本身可见的外部能量波。不是附加法力或新植物，视觉迁移可用已设响应构造、前后相邻小叶的不同状态及真实透光改变表达。 - Tran、Petitjean、Chebli、Geitmann、Sharif-Naeini，2021，《Mechanosensitive ion channels contribute to mechanically evoked rapid leaflet movement in Mimosa pudica》，Plant Physiology 187(3):1704–1712，DOI 10.1093/plphys/kiab333，实验论文 https://pmc.ncbi.nlm.nih.gov/articles/PMC8566232/ 或 https://academic.oup.com/plphys/article/187/3/1704/6347591 。Results首节及Fig.1显示刺激部位和强度不同，反应幅度可从不闭合到完全折合；小叶基部叶枕尤其敏感。可将无响应、微合、完全折合分别作为叙事所需的状态，而非规定一碰必闭。 - Naglich等，2024，《Plant Movement Response to Environmental Mechanical Stimulation Toward Understanding Predator Defense》，Advanced Science，DOI 10.1002/advs.202404578，全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC11516152/ 或 https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404578 。已核2.2、2.3、Fig.4/5及Discussion：机械触刺激可先出现局部小叶动作，在部分实验随后出现连续传播；传播方向随触发位置及样本不同。空气脉冲试验观察到独立局部响应而无连续波列。这是明确反例，不能由一次普通风吹或轻触默认全株，亦不固定传播方向、触发次数或时长。本文只迁移有证据的可见状态，不复制实验装置、参数或操作。 - B172 全4216条（A733 B651 C647 D622 F1563）正文、标题、线索检查：含羞草、捕蝇、叶枕、触敏、感震、植物应激、合叶、收叶、闭叶、羽状、小叶、叶轴等词检索；又用二/三字符加权重叠对全文检索前20条并检查。最接近fx-765是受外部风压的联排绒羽同轴合叶；fx-656是机械百叶遮光；fx-711是叶缘薄厚透光；fx-1491是林冠缝随风微合；fx-1053为光翼收合；fx-1539为偏食下树叶隙孔投影；B plant-growth-source-nodes-tip 是生长节点的新叶展开；C contact-before-visible-spread 是通用时序原则。均未给出生物叶枕局部响应、成对真实小叶相继折合及响应范围随接触情境改变的可迁移机制。与上一篇液体薄膜类别不同。本条将动作与叶孔光影对应以保留观众的可辨形态，不规定固定镜头、密度与秒数。 - 候选排除：水下超疏水薄气层消退与既有fx-1321入水衣料薄气膜反光、缩泡、恢复湿布纹相近，本轮不另立近似条。咖啡滴蒸发环形沉积已有候选可查，但与本轮植物类别无关且与近期液体薄膜、fx-1381湿印和fx-1364干边析晶需进一步论证差异，本轮不凑数。F未发现需有新证据同ID纠错的条目，零纠错。

## B174 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1291：同一方法原位修订，保留名称、分类及历史。
- fx-1565：反扣弹性半球壳触面换位后突翻复形。- Oxford Mathematical Institute，Michael Gomez等研究团队对日常弹跳玩具的研究介绍与演示（2019），https://www.maths.ox.ac.uk/node/32503 ，正文第1–7行明确：弹性曲壳可以在约束解除后经历缓慢恢复，再突然翻回自然形状；某些玩具可起跳，迟滞程度与动作历史有关并且不稳定，不是每次一放便跳。借用可见的姿态、延迟和突变节奏，而非教学实验参数。 - Abe、Hashiguchi、Nakahara、Kobayashi、Tarumi、Takahashi、Ishigami、Sano 2025，原始论文《Snap and Jump: How Elastic Shells Pop Out》，Advanced Robotics Research，DOI 10.1002/adrr.202500041，https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/adrr.202500041 。图1及§2.2（正文218–237行）记录反曲壳原来是边缘环状触地，恢复原弧的过程中边缘接触收缩、中心抵及承面，接触由环状换至中部面接触、骤然恢复及离地；§2.5（267–271行）直接对照“起跳／翻弹不离地／不能翻弹”三种实验结果。原实验是约束竖直运动的实验壳体，视觉例只把这一类接触过程用于同类已设小玩具或等效数字曲壳，不推导所有玩具固定这一过程或可跳距离，不复制设备构造、尺寸、压力、数值、实验程序。 - B173全4221条（A734 B652 C648 D623 F1564）标题及正文查重：弹跳玩具、反扣弹跳壳、翻弹、翻扣、内外翻转、曲率变号、盘形接触、环形接触、挠曲突跳、弹性球壳、双稳态、屈曲、橡胶半球、snap-through等同义词；再用二/三字符加权重叠对全文比对前25条。最接近fx-1557是润湿薄片被液滴卷成封套，非弹性壳面反扣后失稳复形；fx-1064是巨型亮壳整体内塌，非同一弹性曲面接触换位恢复外凸；hollow-ring-edge-only-contact为空心环缘作用区域，非连续半球壳的触面转换；fx-1051为外膜受内脉冲显波凸；s65-cut-inherits-partial-deformation是换视角继承形变阶段的通用剪辑；fx-1520是法盘倾斜急点地，非弹性形态突变；s141-sheet-buckling-discrete-crackle-in-continuous-motion是薄片揉压声的离散脆响，非可见弹跳壳接地形变。另检fx-716、fx-799、fx-810空间或液体/焰层翻转，均非相同材料、接触和结果机制。无同机制条目。可迁移例只在原场确具响应材质、接地状态且确认为成功离地时呈现，不把弹性壳都赋予新能力。 - 同轮磁响应液面调查命中旧fx-1291，不再另立相似新条。原位纠错保留其同一名称、类型、别名及连液尖峰与实际撤场恢复倒影的原动作，修正场移动和减弱必然同步收峰的暗示；三份来源及实际 before/after 在 F-corrections.json，静态峰列、滞后及分域转变均为独立原始实验结果。

## B175 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1566：成熟马勃雨击后由顶孔吐出短促孢云。- Gregory, P. H.（1949）原始高速纹影摄影研究《The operation of the puff-ball mechanism of Lycoperdon perlatum by raindrops shown by ultra-high-speed Schlieren cinematography》, Transactions of the British Mycological Society 32(1), 11–15，DOI 10.1016/S0007-1536(49)80030-1，https://www.sciencedirect.com/science/article/pii/S0007153649800301 。出版社公开检索摘要确认落滴撞到成熟马勃纸质上部后，孢子由菌体顶部原孔快速向外释放；全文未能通过网络工具打开，因此不援引全文中的未核实细节、不复制实际测量参数。 - Australian National Botanic Gardens 澳大利亚国家植物园与 Australian National Herbarium（2013）真菌科普“Passive spore release”段，https://www.cpbr.gov.au/fungi/dispersal.html 。可公开读回，说明此类成熟菌体为柔性、顶部开孔，接触所致瞬时空气压缩使孢尘先离开顶部孔，之后由空气输运，其他真菌可用不同机制。用于核实结构及两阶段因果，不以此提供实际操作建议。 - Imre Potyó 的现场摄影及 Natural History Museum, Wildlife Photographer of the Year 2022 作品展资料，https://www.nhm.ac.uk/wpy/gallery/2022-the-spore-spell 。展签报告实拍成熟普通马勃，背光显影其孢尘在空气中形成短暂变化的轨迹，并明确成熟菌顶原孔和雨后释放关系。此摄影作品是不同接触条件的视觉记录，不能替代前述雨滴研究，不复制照片构图或画像；只将背光出层、局部物质显形与散失的专业观察融入独立虚构苔地案例。暗绿、暖色侧逆光和壳上留湿痕是此原创数字视觉例的可选美术描述，不是全部真实马勃的固定颜色，不宣称实拍。 - B174 全4225条（A735 B653 C648 D624 F1565）逐条标题及正文同义词查重：马勃、孢子、真菌、菌盖、菌伞、菌丝、菌囊、地星、雨击、雨滴、菌体顶孔、喷粉、粒云、尘云、小孔、孔口等，并对全部文本二/三字符加权重叠比前25条。最接近 fx-341 林隙落帜是菌冠整体松屑的高处垂落孢帘，因果、来源、方向和时间结构不同；fx-354 为虚构菌褶沿纹传光而非物质释放；s64-mist-bell-shell-vs-emission-volume 是陶质铃状资产的孔位与暂时外溢雾帘分开表达，不是柔性成熟菌体雨击后由既有顶孔瞬态释放并交由空气扩散；相邻命中 fx-1486（液态熔岩局部伸出枕叶）、fx-1547（水中气膜开口退缩）、fx-1412（衣边雨水脱落），媒介及机制均非本条。fx-341的适用是既设幻想整体落幕，并非对马勃真菌事实作普适判断，故不错误地纠正或覆写其ID。无同机制记录，不把同一种孢云换场景当新增。

## B176 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1567：游动栉水母的栉板错相摆动令彩亮沿体表栉列流转。- Welch, V., Vigneron, J. P., Lousse, V., Parker, A.（2006）《Optical properties of the iridescent organ of the comb-jellyfish Beroë cucumis (Ctenophora)》, Physical Review E 73, 041916, DOI 10.1103/PhysRevE.73.041916，https://pubmed.ncbi.nlm.nih.gov/16711845/ 。已实际打开作者原始研究公开摘要（233–235行），其电子显微、解析及数值工作说明拟描述的栉列在摆动时，由于纤毛规则排列构成微弱折射率反差，形成选择性窄带反射；受光方向变化可改反射颜色。这是体表结构对外光的光学响应，不意味着生物发光；仅依据已打开摘要，不外推微尺度数值、绝对颜色顺序或其他种类相同性。 - Lionetti, S., Lou, Z., Herrera-Amaya, A., Byron, M.L., Li, C.（2023）《A new propulsion enhancement mechanism in metachronal rowing at intermediate Reynolds numbers》, Journal of Fluid Mechanics 974, A45, DOI 10.1017/jfm.2023.739，https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/new-propulsion-enhancement-mechanism-in-metachronal-rowing-at-intermediate-reynolds-numbers/BB99234ED1393696F93020B849FAF99D 。已打开开放全文 §1 与 §2.1–2.2、图3（520–524、546–577行）。实录游动栉水母、逐片栉板形变和错相行进波重建支持同一栉列的相邻板先后活动，板片保持自身体壁位置，而非一组实体沿生物纵向平移。不以该实验的数值、选取的一条泳姿或流体推力分析泛化全部栉水母。 - Monterey Bay Aquarium（公开在展动物资料及照片）https://www.montereybayaquarium.org/animals-the-ocean/animals-a-to-z/comb-jelly ，已打开360–383行，确认游动栉列、透明胶质体及外光显彩的可观察外观。University of Washington 栉水母研究者 Claudia E. Mills 公开笔记 https://faculty.washington.edu/cemills/Ctenophores.html （27–29行）独立辨明彩虹状栉列光学色变与部分栉水母自发光不同。两项作为实际观察与边界的交叉依据，不复制照片构图或逐字转述。候选原创斜视深水、现有宽谱灯光、暗水背景、蓝绿或金红窄亮节和胶质体透视均为专业数字视觉示例选择，非所有栉水母的固定色序或实拍证明。 - B175 实际全库4229条（A736/B654/C648/D625/F1566）标题和正文同义词检索：栉水母、栉板、栉毛、栉鳞、栉状、梳状纤毛、梳板、八排、纤毛与彩光组合、ctenophore、comb jelly、透明水母、相位差、体表行进色、衍射及取向；全部二/三字符加权重叠前25亦检查。最高 fx-1441 为稳定实体细密衍射纹随观察视角改变的谱带，非活体栉板自身错相摆动并选择外光产生的附体行进彩节。fx-1555 为悬浮反光微片随流体取向、位置独立漂移，非固定基点成排活体栉板；fx-1477 为色素暗纹沿皮肤分区生理变化，非外照方向选择性结构色；fx-1166 为已有自光伞状水母群绕沉桅而分层脉亮，非栉水母和反光机制。fx-1448 是不同周期独立悬摆的行波错觉，fx-1537、fx-1488、fx-1548均是静态光学材料的特征，不能替代运动生物体局部光学表现。现无同机制完整案例，以上旧条本意可独立成立，未改写旧ID。

## B177 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1568：超疏水翅膜的相邻凝露合并后自跃并带离细尘。- Wisdom, K. M.; Watson, J. A.; Qu, X.; Liu, F.; Watson, G. S.; Chen, C.-H. (2013), *Self-cleaning of superhydrophobic surfaces by self-propelled jumping condensate*, PNAS 110(20): 7992–7997, DOI 10.1073/pnas.1210770110；https://pmc.ncbi.nlm.nih.gov/articles/PMC3657783/ 。已读公开研究全文摘要、Particle Removal Processes 的 Floating removal §（81–106行、图2）、一般边界（127–133行）、自洁部分（168–190行，图5、图6）。实验在超疏水蝉翅上观察凝滴与尘粒相互作用，其一是较亲水的粒子先从翅面脱开、进入滴中，之后相邻滴合并，一个低扁与拉长的液态合滴离面并带走该粒子；相邻不等大滴的合并并不保证跳起，粒子可能回到水平翅面。本文候选使用这一特定浮入型过程，不混入同论文另外两种不相同的移除途径（先跃滴再提起颗粒、多个颗粒自身聚集后跳离）。选枝上停歇的蝉、斜侧微观视野、暖色环境光、未参与凝滴仍在翅膜和焦面转移，均属原创数字镜头设计，不是论文实验构图或全部蝉种的统一表现。实验跃滴阶段通常极短，不把放慢镜头冒充真实的缓速跃滴或常态肉眼可读，不擅定微秒及具体比例。 - Chen, X.; Patel, R. S.; Weibel, J. A.; Garimella, S. V. (2016), *Coalescence-Induced Jumping of Multiple Condensate Droplets on Hierarchical Superhydrophobic Surfaces*, Scientific Reports 6:18649, DOI 10.1038/srep18649；https://pmc.ncbi.nlm.nih.gov/articles/PMC4698694/ 。已打开实验全文图3、图4、图5及 Discussion（118–166、223–229行），实际高速显微序列证实邻滴合为一体后离面、移出焦面而像变模糊；测得多滴并合的跃滴可偏离法向，滴数增加不保证更快更强，需材料、凝滴尺寸及黏附等条件。作为另一团队对一般物理现象和边界的独立证据，不将合成材料实验的数值直接等同蝉翅观察。 - B176 实际全库4233条（A737/B655/C648/D626/F1567）标题及正文检索：蝉翼/蝉翅、拒水/拒露/疏水/憎水、荷叶效应、露珠/露水/凝露/凝结水滴/微滴、并滴/合滴/聚并/并合与自跃/离面、细尘与液滴、coalescence/jumping droplets/cicada；检查同名索引以及实际二/三字逆文档频率加权相似性前20。近似 fx-787 是窗框雨滴附着及折射，fx-1248 是凝结描出粒子轨迹，fx-1199 是玻璃凝珠擦除露出视窗，fx-1566 是雨击实体菌体排出孢云，fx-1543 是蒸汽膜分隔水珠短弹或滑行，fx-1352 是沿表面滑落的滴内倒像，fx-1557 是毛细包覆使柔片随蒸发渐弯，fx-1565 是实体弹性半球壳越过失稳点而跳起，均非低黏附凝滴合并释放表面能并自跃。补查 fx-725 为露珠沿原砖脊滚动粘带干尘并驻缝，fx-490 为冷凝滴沿管面聚成大滴受重力下坠，fx-1412 为湿绸甩动使原雨滴从布缘离开，B蒸汽/玻璃凝结区分和B蜡棉拒水为素材特性，不是相邻凝滴主动离面的清洁机制。现无同机制完整案例。另曾考察风生雪卷及针冰顶起土粒，两者分别已由fx-1376、fx-1516覆盖，故未新增。

## B178 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-034：同一方法原位修订，保留名称、分类及历史。
- fx-055：同一方法原位修订，保留名称、分类及历史。
- fx-264：同一方法原位修订，保留名称、分类及历史。
- fx-350：同一方法原位修订，保留名称、分类及历史。
- fx-361：同一方法原位修订，保留名称、分类及历史。
- fx-381：同一方法原位修订，保留名称、分类及历史。
- fx-382：同一方法原位修订，保留名称、分类及历史。
- fx-467：同一方法原位修订，保留名称、分类及历史。
- fx-486：同一方法原位修订，保留名称、分类及历史。
- fx-513：同一方法原位修订，保留名称、分类及历史。
- fx-576：同一方法原位修订，保留名称、分类及历史。
- fx-930：同一方法原位修订，保留名称、分类及历史。
- fx-1063：同一方法原位修订，保留名称、分类及历史。
- fx-1142：同一方法原位修订，保留名称、分类及历史。
- fx-1548：同一方法原位修订，保留名称、分类及历史。
- fx-1549：同一方法原位修订，保留名称、分类及历史。
- fx-1566：同一方法原位修订，保留名称、分类及历史。

## B179 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1291：同一方法原位修订，保留名称、分类及历史。
- fx-1569：温盐分层交界的盐指以相邻下沉与上升细流交换。- Barry Ruddick、Dave Hebert，Dalhousie University 实验教学档案 *Salt Fingers Lab Demo*，https://www.phys.ocean.dal.ca/programs/doubdiff/demos/Saltfingers.html 。已打开本实验说明全文（第8–13行）：实验使用含荧光素盐的暖水、稳定温度分层，侧面观察并以竖直光切面照明，绿色细指下沉于透明水中；原演示为十倍延时，不能当实际速度。热扩散快于盐等溶质，使下行指流快速失热、密度增加；相邻上行流因得热而继续上行。本文新例以已有暖咸水、透明下层及既有示踪条件构建数字化场景，不照录实验、参数或声称实拍，色彩是原设示踪而非盐自发光。 - Till Moritz，University of Hamburg 海洋学实验 *Creating saltfingers in the Lab*（2025-08-16），https://www.ifm.uni-hamburg.de/en/blog/saltfingers.html 。已打开作者报告（第109–122行）；另一独立教学实验在较暖盐水位于较冷淡水上方时，通过一层染色、光片和摄录观察细指的输运。说明可视化必须依赖这类示踪／观测，不将透明海洋中本来细微的现象当肉眼大尺度彩色柱。 - J. S. Turner (1967), *Salt fingers across a density interface*, Deep Sea Research and Oceanographic Abstracts 14(5):599–611, DOI https://doi.org/10.1016/0011-7471(67)90066-6（出版者检索摘要确认暖咸水覆盖冷淡较重水，实际实验测量温盐通量与界面两侧对流；PDF页面当前无法打开，未引其未见全文细节）。Dadonau, M.; Partridge, J. L.; Linden, P. F. (2020), *The effect of double diffusion on the dynamics of horizontal turbulent thermohaline jets*, https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/effect-of-double-diffusion-on-the-dynamics-of-horizontal-turbulent-thermohaline-jets/FF9D141D5564A670C65E0529E80D1901 。该研究在有湍流的热盐射流中实测指流并出现局部再卷入，故不把每个梯度、剪切或射流场都解释成细长稳定盐指，也不套用整层瞬时翻滚。 - B178 全库4238条（A738/B656/C649/D627/F1568）标题及全部运行正文检索：盐指、salt finger、双扩散／双重扩散、温盐梯度，并以二三字TF-IDF排序前22近邻。fx-1267 是上升气流托悬珠；fx-377 是河灯双沉；fx-1231 是透明流道内荧光墨丝绕流涡卷；fx-1036 是暖冷辉屑被旋涡分流；fx-1503 是内波改变海面粗糙度亮带；fx-1541 是双层浊流贴坡；fx-1465 是上下蓄水物倾注流动；fx-1555 是悬浮片随流取向显亮暗。均非总体静力稳定的温盐分层中两种扩散速率不同，交界处下沉与上升细指相间的机制。没有同机制完整条目。

## B180 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1570：声悬浮扁液滴的径向瓣叶交替伸缩。- W. Ran, S. Fredericks, J. R. Saylor (2013), *Shape oscillation of a levitated drop in an acoustic field*, Clemson University，作者实验报告全文： https://arxiv.org/pdf/1310.2967 （v2，Background、Method，正文7–23及36–42行）。声辐射使悬持液滴展扁，合适的周期扰动可使径向轮廓出现伸出的椭圆瓣；模态与滴的半径、液性和激发条件有关。条目取液体的连续轮廓形变而非新增装备、发光实体或旋转标记；没有照录装置操作参数。 - C. L. Shen, W. J. Xie, B. Wei (2010), *Internal flow of acoustically levitated drops undergoing sectorial oscillations*, Physics Letters A 374:4045–4048，https://doi.org/10.1016/j.physleta.2010.07.071 。已读出版者可见摘要及实验观察段，https://www.sciencedirect.com/science/article/abs/pii/S0375960110009588 （21–23行），底面图显示二、三瓣模态轮缘有交替伸缩，非整个液滴旋转的效果；内部流体在相对伸出与收缩的部分之间交换，不等于六根彼此分离的触手。其同行实验 *Parametrically excited sectorial oscillation of liquid drops floating in ultrasound*, Phys. Rev. E 81, 046305，https://pubmed.ncbi.nlm.nih.gov/20481825/ （34–36行），确认非轴对称模态依赖初始展扁形态及参数激发。 - Z. L. Yan, W. J. Xie, D. L. Geng, B. B. Wei (2011), *The ninth-mode sectorial oscillation of acoustically levitated drops*, Chinese Science Bulletin 56:3284–3288，https://link.springer.com/content/pdf/10.1007/s11434-011-4698-2.pdf#page=3 。已读全文 Fig 1/2（53–89，94–113行）和 Fig 4（137–156行），端面实验与理论轮廓在相反相位交替，短暂趋圆后原凹区形成凸瓣；调制取消但托浮持续时实测扇区振荡的自由衰减。所示三瓣例取前述2010论文形态，衰退规律以此2011论文九瓣实验作机制佐证，不移植该实验具体频率、时长、数值，不声称固定振幅与多瓣数量。染色、光照、可见尺度和是否升格均属原创数字画面方案。 - B179 全库4243条进行字段全文关键字检索（声悬浮、声场悬浮、声学悬浮、超声悬浮、超声波悬浮、声场托、扇区振荡、星形液滴、星形滴、星滴、star-drop、sectorial oscillation、液滴振动/振荡、悬珠等）及二三字TF-IDF 全库排序。另核对近邻 fx-1450「既定驻声场的多个固定高度悬住细小液滴」只写多滴静态悬停高度与原场撤去下落，未教单滴径向形变、相间凹凸互换的周期模态及稳定托浮下的自由衰减；fx-1546「原有受振液面的驻波峰谷组成活态方格纹」为盘中受振的广延液面方格驻波；fx-1543 为热面薄蒸汽层隔离滴珠近面滑动；fx-1557 是柔性片包卷滴珠；fx-1554 是界面径向指进，不是同一自由液滴的恢复性扇区振荡；fx-1291 是磁响应液面成峰，非悬持单滴外缘的相间瓣叶。fx-1267 为上升气流抬高多个悬珠、fx-1216 为连接串珠脉冲传播。与 fx-1450 可共同选读但观察对象、形变机制与可见结果实质不同。已用正式 fantasy_moves.published_video 和 move_index 对 B179 全量接入候选并验证 1570 条结构，无修改正式仓库。

## B181 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1571：黏稠液丝在同液凹面滑转后跃出。- M. Versluis, C. Blom, D. van der Meer, K. van der Weele, D. Lohse (2006), *Leaping shampoo and the stable Kaye effect*, J. Stat. Mech. P07007，DOI https://doi.org/10.1088/1742-5468/2006/07/P07007 ，University of Twente 作者公开全文 https://arxiv.org/pdf/physics/0603183 （第3–5页，Fig. 1/2，正文49–111行）。高速观察显示入流先卷皱形成小液丘；液丝可向侧方滑出，持续转向使承接液面形成匙形凹陷并随凹陷变深而出射角变陡，外出流直径比入流粗、流速较低。第10页（Fig. 5，244–259行）记载斜面上的同液体覆盖层有条件维持定向跃流。仅采用这些实测可见形态和连续性证据；该文早期理论将润滑主要归于剪切变稀、排除弹性贡献，未采作本候选确定机制。 - S. Lee, E. Q. Li, J. O. Marston, A. Bonito, S. T. Thoroddsen (2013), *Leaping shampoo glides on a lubricating air layer*, Physical Review E 87, 061001(R)，DOI https://doi.org/10.1103/PhysRevE.87.061001 ，出版者全文 https://link.aps.org/pdf/10.1103/PhysRevE.87.061001 （Fig. 1/3/4，正文25–33、96–115、224–245行）。作者实测在同液池上落下的细液丝沿凹面连续滑转，离面后流束较粗且反射式跃流降速；受力凹陷加深、出流更陡。微距高速影像直接观察极薄润滑空气层破裂为气丝、微泡；中断补给的出流开始回落变细，持续进入的流束再次卷皱。气层厚度研究给出亚微米量级估计，候选仅规定通常景别不画出可见厚垫，只有微距可见残气线索，未移植尺寸、速度、入流高度、角度等实验数值。 - J. R. C. King, S. J. Lind (2019), *The Kaye effect: New experiments and a mechanistic explanation*, Journal of Non-Newtonian Fluid Mechanics 273, 104165，DOI https://doi.org/10.1016/j.jnnfm.2019.104165 ，Cardiff University 作者研究记录原始摘要 https://orca.cardiff.ac.uk/id/eprint/169433/ （10–13行）。实验证实真空中不出现该效应，支持空气层关键作用；研究模型仍认为粘弹性参与气层维持，剪切变稀性质影响其响应。本候选据此约束适宜流变、流态、同液凹面和空气润滑条件，避免把单一剪切变稀理论写成确定普适因果；不声明所有非牛顿液都能出现跃流。淡琥珀色、非重复镜头组织、反光与工艺情境属于原创数字视觉创作。 - B180 全库4247条全文关键词及二三字TF-IDF排序（凯伊、凯耶、Kaye、洗发水、剪切变稀、剪切稀化、润滑气膜、微气膜、亚微米、液堆、液丝跃起、液束反弹、液流滑转、液柱滑移、液绳盘绕等）；逐项核对近邻 fx-1570 声悬浮扁液滴径向振荡，与持续入流落到液丘转弯分离不同；fx-1547 是单颗反气泡气壳退缩；fx-1452 为稠液落在减速运动承面沉积线与回卷纹，不是液丝沿同液凹面滑转离面；fx-719 为原力压凹液面后倒影曲率恢复，没有来流、出流；fx-1543 是高温蒸汽膜使孤立滴珠贴面滑移，非同液池上持续气层润滑的连续出流；fx-1471 是连续珠链输运越过容器口再下落，硬节链与连续黏稠液丝机制不同；fx-1568 相邻凝露合并后释放表面能自跃指向离散液滴；fx-1561 为低压空化脱落、压力恢复消散，非夹带空气破膜。与现有记录虽可共同选读，受力过程、空间关系及真实可见结果实质不同。实际以正式 fantasy_moves.published_video 和 move_index 执行B180全量接入候选验证1571条字段、ID、检索、索引结构；未修改正式仓/程序。

## B182 专项资料与同义纠错

公开来源用于事实核对和原创数字视觉方法迁移，不代表实拍验证。

- fx-1572：干粉雪崩高速前缘连续喷起团瓣并留下迟滞雪尘尾云。- Perry Bartelt、Yves Bühler、Othmar Buser、Christian Ginzler（2013），*Plume Formation in Powder Snow Avalanches*，ISSW Grenoble–Chamonix-Mont-Blanc，pp.576–582。瑞士WSL/SLF实地摄影测量研究，Montana State University 论文馆藏原始全文 https://arc.lib.montana.edu/snow-science/objects/ISSW13_paper_O1-18.pdf （§2，Fig.1/2；§4.1–4.3，Fig.4/5；§4.3 Segregation and Sedimentation，Fig.6）。对雪尘云表面三维重建并跟踪凸起，观察到雪尘云表面非平滑而有凸瓣与凹缺，前缘持续产生喷团；部分粗颗粒升高后沉降，细尘仍悬浮；已生成团瓣推进速度及侧扩速度显著低于前缘，远尾近乎停滞、缓慢扩散。其中一场在谷道收窄处喷团更高，开放地形前缘后生团较小。论文分析针对粉雪云形成的过渡区且不同地形、流态存在差异；不移植量测速度、体量、喷发频率等具体参数。 - Yoichi Ito、Florence Naaim-Bouvet、Kouichi Nishimura、Hervé Bellot、Emmanuel Thibert、Xavier Ravanat、Firmin Fontaine（2017），*Measurement of snow particle size and velocity in avalanche powder clouds*, Journal of Glaciology 63(238), 249–257，https://doi.org/10.1017/jog.2016.130 ，出版者全文 https://www.cambridge.org/core/journals/journal-of-glaciology/article/measurement-of-snow-particle-size-and-velocity-in-avalanche-powder-clouds/D914824A14C4B8B29E15E776DF463192 。摘要、§1、§3（Fig.9/10）、§4以现场颗粒计数和高速影像支持前缘出现较大的飞溅雪粒，部分不能维持悬浮、很快沉降；主体通过时颗粒较小、更符合悬浮条件。不同测次/位置/粒度不恒定，故仅采用视觉对应的粗粒落回与细尘滞留，不规定粒度或运动阈值。 - Bartelt 摄影测量和 Ito 现场粒度测量是形态依据，斜侧全景、侧逆光条件、深灰云心与黑岩参照为原创数字拍摄写法，不作为现场拍摄指导，不声称实拍。只描述已有雪流，无扩张伤害、剧情结局或新增法术能力。 - B181 全量 F 1571条关键词及近义筛查：雪崩、粉雪、干雪、雪尘、雪粉、雪浪、雪雾、雪柱、雪壁、冰尘。逐项核对 fx-1390 山巅风吹旗形雪烟（静止山脊风驱、非下泄前缘反复生成）；fx-1046 铁路切口吹雪能见度（浅层吹雪、非雪道喷团）；fx-1121 原风雪经过石门的导流换形；fx-430 既有岩门风雪导流；fx-130 介质选择性护界；fx-1028 / fx-1073 既有法术雪材变形、封闭；fx-1484 冷溪细冰晶滞留，非雪尘悬浮。另核对 fx-1442 水下气泡环、fx-1515 滚轴云凝生/消散、fx-1553 浮石筏及 fx-1544 火山灰柱闪电，媒介、输运机制、形态与可见结果均非本项。无同机制新词重复，保留原条目。
