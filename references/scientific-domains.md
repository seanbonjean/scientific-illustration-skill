# 领域专用图

先校验领域数据的 ID、单位、参照版本和坐标体系。以下图形使用模拟数据展示接入方式，真实结果使用实际分析表、几何或模型输出。

## 三元散点、标注连线、三角梯度与密度图

输入为三列非负成分，计量单位一致且属于同一总量，每行合计为 1 或 100%。原始三组分含量仅在研究问题要求比较三者相对比例时闭合。单点可以加类别、外部连续量、大小和文本。三角梯度用第四个实测响应或定义函数，三角密度用三成分在单纯形内的二维分布。欧氏 KDE 有边界偏差，极低分量或零值较多时检查方法适用性。

[三元散点、标注连线、三角梯度与密度图](../examples/scientific-domains/ternary_plots.py)

若主问题是相类别，用同一组坐标画边界多边形并标注类别。若画三角域中的填色密度，在 `xy_grid` 上评估同一个 KDE 并换成 `tricontourf`。有 `mpltern` 时可用 `projection="ternary"` 直接画三个成分，顺序遵照顶、左、右轴定义。

## 泰勒图

输入为同一批参考与各模型预测的对齐配对，或「模型、同口径标准差、Pearson r」的汇总表再加参考标准差。图同时比较相关、波动幅度和去均值后的均方根差（cRMSD），均值偏差另行展示。模型间用同一有效掩膜。跨单位共享图时以各自参考标准差归一化，存在负相关时拓展到半圆。

[泰勒图](../examples/scientific-domains/taylor_diagram.py)

[泰勒图原论文](https://doi.org/10.1029/2000JD900719)

## 基因结构、GC 曲线和同源区段比较

输入为参考版本相同或明确对应的「序列/转录本、起点、终点、链方向、功能组」。基因/外显子的方向用箭头，使用有坐标的片段长度。GC 圈定窗口，注明窗口大小、步长和不确定碱基是否从分母剔除。同源连带使用已推断的同源区间，两个基因组的起讫分别对齐，倒位标示方向。统一 0-based 半开区间或 1-based 闭区间的换算再绘。

[基因结构、GC 曲线和同源区段比较](../examples/scientific-domains/genome_tracks_and_synteny.py)

画外显子结构时在同一转录本轨道用 `broken_barh` 表示 exon 或 CDS，空档用细线表示 intron。GC 示例为演示值，实际从用户提供的窗口汇总字段输入，或按指定分母规则统计。若要把 GC 起伏并到每条基因轨道，可在其基线下方设置 `track_y = baseline - 0.28`，调用 `ax.fill_between(window_centers, track_y, track_y + 0.10 * (gc_percent - 35) / 30)`，并在图例中给出高度和 GC 百分比换算。多个轨道共用换算参数，按真实值调整范围。

[转录本外显子与内含子结构图](../examples/scientific-domains/transcript_exon_tracks.py)

## 染色体核型示意图和 CNV 轨道

输入为「物种/参考装配、染色体长度、可选细胞带」及「染色体、区间、变异类别」。所有染色体长度用统一坐标比例，点突变和区间分轨。检查染色体命名、从零/从一计数的换算、端点是否在装配范围内。扩增与缺失用不同轨道和图例。

[染色体核型示意图和 CNV 轨道](../examples/scientific-domains/karyotype_and_cnv.py)

## 人体、小鼠、细胞解剖图与脑区图谱

输入为已授权使用的标准轮廓/表面，以及「图谱版本、物种、视图、组织/脑区 ID、数值」表，必要时有性别、半球和组。组织名先接到图谱稳定 ID，脑图使用配对半球和皮层分区版本（如 Desikan–Killiany）。多组同视图共用色标，未测部位单独着色。面由长表的 `region_id、piece_id、vertex_order、x、y` 组成时按部件排序创建多边形。含洞的组织保留复合 Path 或用 GeoPandas 绘多部件有洞几何。

[模拟解剖图谱分区及多组着色](../examples/scientific-domains/anatomical_regions.py)

以上轮廓为虚构面片。将 `part_vertices` 换成同一图谱划分的组织几何，即可用于人体、小鼠、细胞的定量着色。DK 原生脑表面可用以下模板，依赖 MNE、对应 FreeSurfer 表面与分区文件及可用三维渲染后端。

[Desikan–Killiany 脑区图谱与数值色标](../examples/scientific-domains/desikan_killiany_atlas.py)（依赖 MNE、三维后端、本地 FreeSurfer 图谱）

三维场景导出时按同一个 `Normalize` 用 `mpl.cm.ScalarMappable` 制作带单位的图例。脑区多组比较可以设定相同色标、视角和顺序，再拼接脑表面图。

[解剖图谱对应关系](https://github.com/jespermaag/gganatogram) · [MNE 脑表面与分区叠图](https://mne.tools/stable/generated/mne.viz.Brain.html)

## 树形图、圆形系统发育树与多圈热图

输入为已推断的带根树（Newick 或「父 ID、子 ID、分支长度」），外圈为每个叶 ID 的分类或数值列。分支长度和支持值分别解读。无真实长度时用等阶拓扑并标注。阅读显式边表可用本技能的 `tree_geometry.py`，真实 Newick 可用 Bio.Phylo。两种画法均使用真实叶序对齐特征，图例区分各种尺度。

[树形图、圆形系统发育树与多圈热图](../examples/scientific-domains/phylogenetic_tree_and_rings.py)

使用 Newick 时，`Bio.Phylo.read(path, "newick")` 读取 `Clade.clades` 和 `branch_length`。为每个内部节点分配唯一 ID，保留叶名后生成以上边表。缺支长时统一政策并在轴说明。仅画矩形树可直接 `Phylo.draw(tree, axes=ax, do_show=False)`。环形实现可以给分支和附加圈按元数据映色，给定量外圈绘另一个比例尺。高亮树支前核对相关叶子确实从同一节点派生且在叶序连续。折叠子树时从显示边表移除其节点以下的边，将折叠点作为新末端重排，用菱形和后代数表明折叠。附加圈用针对该点明确定义的聚合统计。聚类树见[聚类热图](relationships.md)。

[Biopython 系统发育树](https://biopython.org/docs/latest/Tutorial/chapter_phylo.html)

## Mantel 检验连线与上、下三角热图

输入为同一批样本 ID 的「物种/特征矩阵」和「环境变量矩阵」，或已计算的距离矩阵及整洁的 Mantel 结果。热图色块为环境变量间相关性，弧线从特征组连到环境变量，宽度对应 Mantel 效应量、颜色对应约定显著性。检验对样本 ID 同时置换距离矩阵的行和列。按问题选择距离、置换约束和多重校正。空间或时间有层次时使用对应的受限置换方案。双 Mantel 版为两个共享图例的面板。

[Mantel 检验连线与上、下三角热图](../examples/scientific-domains/mantel_link_heatmap.py)

连线去重并注明线宽 $|r|$、虚线表示负效应。多个面板若对应不同分析，要按定义明确共同或独立校正的比较集。可用 `skbio.stats.distance.mantel` 配样本 ID 代替基本置换函数。上三角和下三角表示哪些格可见，保持同一套行列标签。

[scikit-bio Mantel 检验及置换定义](https://scikit.bio/docs/latest/generated/skbio.stats.distance.mantel.html)

## 标准火山图、分面及重点标签

输入为每个特征或比较的「效应量、p/调整后 p、ID、分组」。标准火山图 x 是有方向的效应（常用 log2 fold change），y 是 $-\log_{10}(p)$ 或调整后量，阈值与实际字段一致。若检验输出下溢 p 为 0，使用有出处的下限显示为截尾点，并在图例说明。多组可横向或纵向分面，可以同一组零中心划分左右效应。高亮优先来自数据或预定义列表的真实值，按透明阈值和排序标注。

[标准与分面火山图](../examples/scientific-domains/volcano_facets.py)

竖排用 `plt.subplots(3, 1, sharex=True, sharey=True)`。同一 x 轴下方还可用短线轨显示预定义参考集合成员的位置。两个火山图示例使用同一 `targets`，带阴影的两区同时满足效应和校正阈值。差异特征集合若带外部富集得分及检验结果，可在各短线轨末端用 `annotate` 标示。

[带特征短线轨的火山图](../examples/scientific-domains/volcano_with_feature_tracks.py)

## 横、纵及极坐标多组火山图

输入为「群组、带符号差异、p 或调整后 p、特征 ID」。对应教程的多组布局，把群组放分类轴，效应放数值轴，显著性用颜色或符号表达，组带位于效应零附近。横版互换分类轴和效应轴。环版角度代表组，半径在零环内外表示负/正效应。标注组、效应单位和颜色阈值。

[横、纵及极坐标多组火山图](../examples/scientific-domains/multi_group_volcano.py)

实际图中把示例范围改为覆盖所有有效效应，环形零半径至少大于最小效应绝对值。优先标预定义特征，可用 `annotate` 或 `adjustText` 控制遮挡。

## 单细胞表达点图与聚类树

输入是「细胞 × 特征」表达矩阵和每个细胞的组，或「组、特征、表达细胞比例、平均表达」统计表。大小编码按指定阈值表达的细胞比例，颜色编码已注明口径的平均表达（所有细胞或仅表达细胞，用同一层及变换）。可按平均表达轮廓聚类特征。分组和特征的行列名称始终与统计矩阵对应。

[单细胞表达点图加聚类树](../examples/scientific-domains/expression_dotplot_with_tree.py)

无树版保留事先指定的特征顺序，取 `leaf_order = range(len(genes))`，仅画点阵。若颜色按列 z-score，应在色条标明，避免当原始表达量解读。

[固定特征顺序的单细胞表达点图](../examples/scientific-domains/expression_dotplot.py)
