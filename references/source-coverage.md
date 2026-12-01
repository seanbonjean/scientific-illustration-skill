# 教程覆盖索引

按各讲义的章节与图例定位。同一图表可在多个教程出现，使用同一份 Python 配方。代码中可直接执行的示例使用自建数据，专业图可换入对应的原始图谱、网格或统计结果。各图的可运行文件见 [Python 绘图示例](../examples/index.md)。

## 《Python 数据可视化》

对照带目录课程讲义、各章 Notebook、图例和地理样例。页码使用讲义内页码。

| 章节 | 图表和变体 | 配方 |
| --- | --- | --- |
| 第 1 章，Matplotlib 图表工具图集 | 线、点、柱、茎、阶梯、填充。直方、箱线、误差线、小提琴、事件栅格、二维直方、六边形和饼图 | [数量](amounts.md) · [分布](distributions.md) · [关系](relationships.md) · [误差](uncertainty.md) · [组成](composition.md) |
| 第 1 章，数组与场、非结构坐标 | imshow、pcolormesh、等值线/填色、箭矢、风羽、流线、三角线框、三角着色、三角等值线/填色 | [场](fields.md) |
| 第 1 章，地图与布局 | 底图、色图类别、图层顺序、比例、箭头与多子图 | [地图](maps.md) · [版式](layout.md) |
| 第 2 章 `2.1–2.2 | 基础及分组散点、密度散点、相关性散点、相关热图和 p 值 | [关系](relationships.md) |
| 第 2 章 `2.3–2.5 | 三元散点、色标/标签、三角场与密度、泰勒图及参考线、和弦图及方向/排序 | [领域图](scientific-domains.md) · [流向](composition.md) |
| 第 3 章 `3.1–3.2 | 七类主投影、正射/阿尔伯斯学术图、中国兰伯特、正射多面板、海陆/区域掩膜和双变量栅格 | [地图](maps.md) |
| 第 3 章 `3.3 | 点、文字、注释、类型、分级统计、气泡、符号＋类型、直线/弧线连接、等值线、点密度及空间插值、区位插图、变形图 | [地图](maps.md) |
| 第 4 章 | 基本 3D 网格、结构曲面、DEM、透视地图、叠加等高线 | [三维](fields.md) |
| 第 5 章 | 连续与分级区域图、栅格、点、方格及网格内小图、大小子地图、双变量分级、多地图共色标、混合样式点标记 | [地图](maps.md) · [面积图](composition.md) |

## 《统计图形可视化课程》（Python 和 R）

对照《统计图形课程讲义2》、七章双语言/单语言 Notebook 和配套图例。

| 章节 | 图表和变体 | 配方 |
| --- | --- | --- |
| 第 1 章，图 1-2-1、1-2-2 | 纵柱、横条、类别点、热图、横纵分组与堆积。直方、堆积直方、重叠 KDE、累积分布、Q-Q、箱线、小提琴、条带点、Sina、山峦 | [数量](amounts.md) · [分布](distributions.md) · [热图](relationships.md) |
| 第 1 章，相关性和地图图集 | 散点、气泡、配对散点、斜率图、二维 KDE 等值线、方格/六角分箱、相关气泡矩阵、折线、连接散点、平滑、底图、分级、变形及格子变形地图 | [关系](relationships.md) · [平滑](uncertainty.md) · [地图](maps.md) |
| 第 1 章，图 1-2-5 不确定性图集 | 横误差棒、柱式误差、双向误差、分级误差、密度置信条、眼/半眼、分位数点、置信带/分级带、拟合抽样轨迹 | [不确定性](uncertainty.md) · [统计柱](amounts.md) |
| 第 1 章，工具与其他图名 | Matplotlib 四组图表、残差图、区组图与双标图 | [场](fields.md) · [关系](relationships.md) · [数量](amounts.md) |
| 第 2 章 | 原始值/均值柱、半误差、给定区间、均值/n 标签、纹理、分组、抖动点、显著性、断轴 | [数量](amounts.md) · [不确定性](uncertainty.md) |
| 第 3 章 | 直方/密度叠加、累积 KDE、箱线、小提琴内嵌/分组/统计量、抖动散点＋柱/误差/标注与辅助框 | [分布](distributions.md) · [数量](amounts.md) · [版式](layout.md) |
| 第 4 章 | 各组散点和统计指标、密度散点、普通/增强热图、聚类热图及行列标准化、折线＋误差或置信区域等 | [关系](relationships.md) · [不确定性](uncertainty.md) · [版式](layout.md) |
| 第 5 章 | TIFF 与范围掩膜、地图气泡/小柱/饼图、两国饼图案例、PyGMT 地形与等高线 | [地图](maps.md) · [三维](fields.md) |
| 第 6 章 | 各类误差线、非对称误差、线性/非线性拟合、均值区间与新观测预测区间、LOWESS/LOESS 式局部平滑 | [不确定性](uncertainty.md) |
| 第 7 章 | 线＋点、线＋柱、线＋表格、和弦、泰勒、三元。DABEST 估计图、Bland–Altman、grafify 点/柱/小提琴与配对图、ggdist 半眼 | [版式](layout.md) · [流向](composition.md) · [领域图](scientific-domains.md) · [不确定性](uncertainty.md) |

## 《保姆级 R 可视化教程 V4.0》

以教程正文 1–59 的章号定位，配套代码中的案例编号可与正文不同。图中涉及统计变换时保留统计含义并用 Python 编写。

| 正文章节 | 图表和变体 | 配方 |
| --- | --- | --- |
| 2–14，尤其第 4、6–9、14 章 | 柱/面积、分组/堆积/百分比、散点/计数点/路径/抖动、函数和参考线、二维分箱计数/数值汇总、箱/小提琴、直方/频率线/分布堆点、边缘短线、ECDF/Q-Q/分位回归、交叉条/范围/带、栅格/瓦片/等值/密度图及填色、地图/文本、极坐标/分面、线段/曲线/矩形/多边形/发散线 | [数量](amounts.md) · [分布](distributions.md) · [关系](relationships.md) · [不确定性](uncertainty.md) · [组成](composition.md) · [场](fields.md) · [地图](maps.md) · [版式](layout.md) |
| 15–19 | 数值/星号/ns 显著性，静态/交互散点矩阵，分组聚类热图，上/下三角相关热图，3D 频数热图 | [统计注释](uncertainty.md) · [关系](relationships.md) · [三维](fields.md) |
| 20–21 | 基因结构、GC 与同源轨道、核型与 CNV、人/鼠/细胞解剖图 | [领域图](scientific-domains.md) |
| 22–28 | 三元点/标签/连线，横纵云雨，2D/3D PCA，单组/渐变/分组山峦，分组矩形树图，横纵棒棒糖，玫瑰图与嵌套环 | [领域图](scientific-domains.md) · [分布](distributions.md) · [关系](relationships.md) · [数量](amounts.md) · [组成](composition.md) |
| 29–32 | 分组柱＋误差＋抖动＋p。双 Mantel。环柱与内嵌误差/线/点。发散环柱按文字、图例、组弧或纹理标注 | [统计柱](amounts.md) · [领域图](scientific-domains.md) · [组成](composition.md) · [版式](layout.md) |
| 33–37 | 标准火山、Voronoi 树图及分面、两/多阶段冲积及多面板、横/纵/极坐标多组火山、重点区域/标签和短线轨火山 | [领域图](scientific-domains.md) · [组成](composition.md) |
| 38–41 | 配对抖动＋箱、小提琴或原始点与 p。DK 脑区分面。旋转上/下三角相关热图。密度图中图和山峦 | [版式](layout.md) · [领域图](scientific-domains.md) · [关系](relationships.md) · [分布](distributions.md) |
| 42–45 | 折线、柱或蜂群＋统计标签，抖动箱线＋p，火山与组合图，散点/分面平滑和置信区间 | [版式](layout.md) · [领域图](scientific-domains.md) · [不确定性](uncertainty.md) |
| 46–49 | 环形系统发育树与两层热图、折叠与支系注释、双轴多面板点/线及阴影、发育树＋热图＋注释、上下三角 Mantel 连线 | [领域图](scientific-domains.md) · [版式](layout.md) |
| 50–54 | 有树/无树的表达点图、多分面趋势带和统计标签、分面箱线与 p、小提琴＋抖动点＋箱线、断轴 | [领域图](scientific-domains.md) · [版式](layout.md) · [分布](distributions.md) · [数量](amounts.md) |
| 55–59 | UpSet，三层桑基，组合箱线＋分类区散点，分面花瓣，极坐标堆叠柱 | [组成](composition.md) · [版式](layout.md) |
