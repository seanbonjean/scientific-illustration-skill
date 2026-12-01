# 关系、趋势与矩阵

先区分类别点图、独立成对测量、带顺序的路径以及已聚合矩阵。关系图要求同一点的字段来自同一观测单位。显著性与相关强度使用不同编码，观察性数据的关系仍按关联解读。

## 散点图、分组散点图和气泡图

输入为「x、y」数值列，可加类别、第三数值、标签。分组同时用颜色和标记，气泡面积由非负变量线性映射到平方点。点较多时调透明度或使用分箱图。类别有固定顺序时设定图例顺序，比较多个面板使用同一大小换算和大小图例。

[散点图、分组散点图和气泡图](../examples/relationships/scatter_and_bubbles.py)

## 配对散点图、斜率图和前后连接

输入为「ID、前、后」宽表，或长表中每个 `(ID, 条件)` 有一个对应值。两列同单位时以等尺度和 `x=y` 比较一致性。要读变化方向及幅度时连接同一 ID。多次测量按时间顺序连接，显式保留缺期空档。分析保留配对且说明未成对的单位。

[配对散点图、斜率图和前后连接](../examples/relationships/paired_scatter_and_slope.py)

## 重复计数散点、二维直方图与六边形分箱

输入为两列成对数值。坐标离散且重复时将重复次数映射为点面积。连续且密集时用矩形或六边形分箱看空间频数。第三变量需要格内统计时，把格内均值或总和写入色标，并保留空格掩膜和计数下限。

[重复计数散点、二维直方图与六边形分箱](../examples/relationships/count_scatter_and_2d_bins.py)

矩形分箱均值可用 `ax.pcolormesh(rect_means.x_edge, rect_means.y_edge, rect_grid, shading="flat")`。用对数颜色尺度时注明图例是频数的对数映射。

## 密度着色散点、二维密度等值线与填色

输入为两列连续配对值且不共线。密度着色保留位置和局部浓度，排序让高密度点最后绘制。二维 KDE 等值线适合显示团块及轮廓，可用填充表示平滑场。写明核、带宽、坐标变换和等值线对应的联合密度水平。

[密度着色散点、二维密度等值线与填色](../examples/relationships/density_scatter_and_contours.py)

## 相关性散点、拟合线、分组统计与残差图

输入为重复配对的数值 x、y，可加组。按分析目的选择 Pearson 线性相关或秩相关，面板或图例写明每组有效 n、r 和 p。样本有配对、分层或时序结构时使用相应的检验方法。残差图用拟合值和同模型残差检查异方差、非线性或异常点。曲线区间见[拟合与不确定性](uncertainty.md)。

[相关性散点、拟合线、分组统计与残差图](../examples/relationships/correlation_scatter_and_residuals.py)

## 折线图、分组轨迹、路径与连接散点

输入为「顺序或时点、y」并可加组/单位。折线表示有序变化，先按定义排序。连接散点用「时点、x、y」，时点给连接顺序，x 和 y 可回转。记录性路径也照原始顺序连。完整观测才连线，带置信区域和区间见[不确定性](uncertainty.md)。

[折线图、分组轨迹、路径与连接散点](../examples/relationships/lines_and_connected_scatter.py)

长表中的多条实验单位曲线可用 `sns.lineplot(data=long, x="time", y="value", hue="group", units="id", estimator=None, errorbar=None)`。对不规则采集计划先按预期时点补缺，再对每单位按时点用 `ax.plot`，NaN 可保留为间断。

[按组显示实验单位轨迹和缺测空档](../examples/relationships/grouped_trajectories.py)

## 阶梯图、已分箱阶梯与数学函数线

输入分别为「跳变位置与分段值」、「n 个箱值和 n+1 个边界」或「函数与有效 x 域」。阶梯图表示状态保持、分段常数或累计量，`where` 选定跳跃在记录时刻的哪一侧。函数线在定义域取足够密的点，已知不连续处分段画。概率的经验累计阶梯见[ECDF](distributions.md)。

[阶梯图、已分箱阶梯与数学函数线](../examples/relationships/steps_stairs_and_functions.py)

## 热力图、数值标注与瓦片图

输入为「行项、列项、值」长表或二维矩阵。透视前核实每个格只有一个值，重复时说明汇总方式。染色表达强度或类别，可标数字、分隔线、行列标签和区域框。栅格与格点坐标见[场与网格](fields.md)。

[热力图、数值标注与瓦片图](../examples/relationships/annotated_heatmap.py)

## 相关性矩阵、三角热图、气泡矩阵与显著性

输入是「观测 × 数值变量」的表，或带一致行列变量名的相关矩阵与匹配的 p 矩阵。颜色用共同的 `[-1, 1]` 范围。圆的面积可从绝对值映射、有符号值用发散色。上/下三角用于减少重复，也可半边展示颜色、半边展示数值。展示 p 时写明检验、配对缺失规则和校正。有效配对很少或有常量的变量对单独标为不可估计，多重校正使用预先定义的有效比较集。

[相关性矩阵、三角热图、气泡矩阵与显著性](../examples/relationships/correlation_heatmaps.py)

用 `np.tril(..., k=-1)` 隐藏下三角时保留对角，若要隐藏对角使用 `k=0`。若要显示精确 q，可将标注字符串改为两行数值。

## 旋转三角相关热图

输入是带行列标签的相关矩阵。先按聚类或科学顺序重排变量，将上或下三角的格点旋转 45°。变换格角、格中文字和对角标签使用同一公式。改变格布局不改变系数。

[旋转三角相关热图](../examples/relationships/rotated_correlation_heatmap.py)

## 聚类热图、树状图、标准化与分组注释

输入为数值矩阵，可加按相同 ID 对齐的行/列类别。使用距离度量和链接方法决定排序，先固定标准化方向。行 z-score 强调某行在不同样本间的相对变化，列 z-score 类似。聚类需处理缺失、全常量行和异常。筛除或填补有分析依据时报告。可以保留类别条，或在每一组内分别聚类再拼接。

[聚类热图、树状图、标准化与分组注释](../examples/relationships/cluster_heatmap_and_dendrogram.py)

列标准化时用相同公式在列内减均值、除标准差，再计算要用于聚类的距离。简洁版可用 `sns.clustermap(matrix, z_score=1)`。如果类别必须分块，按组依各自树的叶序重排后用 `sns.heatmap` 画矩阵，并在组边界画线。离散色条需有分类图例。

[各组内独立排序的分块聚类热图](../examples/relationships/grouped_cluster_heatmap.py)

## 散点矩阵、混合变量矩阵与交互矩阵

输入为一行一个观测，若干变量列和可选分组。多数值列用散点矩阵看成对关系与边缘分布，较少变量适合一页。混合列用数值对的散点、类别对的列联热图和数值与类别的箱线。交互可以查看每个点与筛选维，外部依赖 Plotly。

[散点矩阵、混合变量矩阵与交互矩阵](../examples/relationships/scatter_matrix.py)

[交互式散点矩阵](../examples/relationships/scatter_matrix_interactive.py)（依赖 Plotly）

## PCA 二维、三维得分和双标图

输入为「样本 × 数值特征」矩阵，可加分组和样本 ID。确定是否标准化（异单位通常需要），处理缺失与常量列后在同一数据上拟合。二维/三维轴标解释方差，图例记录组。双标图同时画样本和变量箭头，以下用对称 SVD 标度。若仅画得分，使用 `U × S`。

[PCA 二维、三维得分和双标图](../examples/relationships/pca_scores_and_biplot.py)

[Seaborn 聚类热图](https://seaborn.pydata.org/generated/seaborn.clustermap.html) · [SciPy FDR 调整](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.false_discovery_control.html)
