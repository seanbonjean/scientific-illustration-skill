# Python 绘图示例

脚本内含绘图步骤和导出入口。常规示例使用固定数据或固定种子的模拟数据。换用实际数据时保留变量单位、分母、实验单位和统计区间定义。

在技能目录执行下列命令即可生成云雨图，方法也适用于其他 Matplotlib 示例。

~~~text
python examples/distributions/raincloud.py --output-dir figures --format png
~~~

也可在任意目录使用脚本的完整路径。默认将输出保存到当前工作目录的 `figures` 子目录。运行脚本时加 `--help` 可查看参数。需要配套几何函数的脚本会从技能的 `scripts` 目录加载。

常规脚本按需加载 NumPy、pandas、Matplotlib、SciPy 和 Seaborn。「专用依赖」列列出对应示例需要的额外环境。脑区图谱脚本需要 `--subjects-dir`，默认使用本地 fsaverage 分区和模拟数值，可传 `--subject` 与 `--measurements` 选用实际数据。

## 数量与比较

[数据条件与选图说明](../references/amounts.md)

| 图表或画法 | 脚本 | 输出 | 专用依赖 |
| --- | --- | --- | --- |
| 柱形图、水平条形图与计数图 | [bars_and_counts.py](amounts/bars_and_counts.py) | PNG / PDF / SVG | — |
| 分组柱、堆积柱与百分比堆积柱 | [grouped_and_stacked_bars.py](amounts/grouped_and_stacked_bars.py) | PNG / PDF / SVG | — |
| 类别点图、棒棒糖图与茎图 | [dot_lollipop_and_stem.py](amounts/dot_lollipop_and_stem.py) | PNG / PDF / SVG | — |
| 均值柱、纹理、误差棒和原始点 | [summary_bars_with_raw_points.py](amounts/summary_bars_with_raw_points.py) | PNG / PDF / SVG | — |
| 不对称和单侧柱状图误差棒 | [asymmetric_bar_errors.py](amounts/asymmetric_bar_errors.py) | PNG / PDF / SVG | — |
| 统计柱和原始点加 Holm 校正显著性 | [bars_with_significance.py](amounts/bars_with_significance.py) | PNG / PDF / SVG | — |
| 区组图 | [block_plot.py](amounts/block_plot.py) | PNG / PDF / SVG | — |
| 截断柱形图与断轴图 | [broken_axis_bars.py](amounts/broken_axis_bars.py) | PNG / PDF / SVG | — |

## 分布与原始观测

[数据条件与选图说明](../references/distributions.md)

| 图表或画法 | 脚本 | 输出 | 专用依赖 |
| --- | --- | --- | --- |
| 直方图、重叠直方图与堆积直方图 | [histograms.py](distributions/histograms.py) | PNG / PDF / SVG | — |
| 频率多边形与分箱堆点图 | [frequency_polygon_and_dotplot.py](distributions/frequency_polygon_and_dotplot.py) | PNG / PDF / SVG | — |
| 核密度、分组密度、累积核密度与直方密度叠加 | [kernel_density.py](distributions/kernel_density.py) | PNG / PDF / SVG | — |
| 经验累积分布图与 Q-Q 图 | [ecdf_and_qq.py](distributions/ecdf_and_qq.py) | PNG / PDF / SVG | — |
| 箱线图、小提琴图、分组与分裂小提琴 | [box_and_violin.py](distributions/box_and_violin.py) | PNG / PDF / SVG | — |
| 条带点图、蜂群图与 Sina 密度抖动图 | [strip_swarm_and_sina.py](distributions/strip_swarm_and_sina.py) | PNG / PDF / SVG | — |
| 云雨图、横版与纵版 | [raincloud.py](distributions/raincloud.py) | PNG / PDF / SVG | — |
| 基础山峦图 | [ridgeline.py](distributions/ridgeline.py) | PNG / PDF / SVG | — |
| 连续渐变填色山峦图 | [gradient_ridgeline.py](distributions/gradient_ridgeline.py) | PNG / PDF / SVG | — |
| 分组山峦图 | [grouped_ridgeline.py](distributions/grouped_ridgeline.py) | PNG / PDF / SVG | — |
| 边缘短线图与事件栅格 | [rug_and_event_raster.py](distributions/rug_and_event_raster.py) | PNG / PDF / SVG | — |

## 关系、趋势与矩阵

[数据条件与选图说明](../references/relationships.md)

| 图表或画法 | 脚本 | 输出 | 专用依赖 |
| --- | --- | --- | --- |
| 散点图、分组散点图和气泡图 | [scatter_and_bubbles.py](relationships/scatter_and_bubbles.py) | PNG / PDF / SVG | — |
| 配对散点图、斜率图和前后连接 | [paired_scatter_and_slope.py](relationships/paired_scatter_and_slope.py) | PNG / PDF / SVG | — |
| 重复计数散点、二维直方图与六边形分箱 | [count_scatter_and_2d_bins.py](relationships/count_scatter_and_2d_bins.py) | PNG / PDF / SVG | — |
| 密度着色散点、二维密度等值线与填色 | [density_scatter_and_contours.py](relationships/density_scatter_and_contours.py) | PNG / PDF / SVG | — |
| 相关性散点、拟合线、分组统计与残差图 | [correlation_scatter_and_residuals.py](relationships/correlation_scatter_and_residuals.py) | PNG / PDF / SVG | — |
| 折线图、分组轨迹、路径与连接散点 | [lines_and_connected_scatter.py](relationships/lines_and_connected_scatter.py) | PNG / PDF / SVG | — |
| 按组显示实验单位轨迹和缺测空档 | [grouped_trajectories.py](relationships/grouped_trajectories.py) | PNG / PDF / SVG | — |
| 阶梯图、已分箱阶梯与数学函数线 | [steps_stairs_and_functions.py](relationships/steps_stairs_and_functions.py) | PNG / PDF / SVG | — |
| 热力图、数值标注与瓦片图 | [annotated_heatmap.py](relationships/annotated_heatmap.py) | PNG / PDF / SVG | — |
| 相关性矩阵、三角热图、气泡矩阵与显著性 | [correlation_heatmaps.py](relationships/correlation_heatmaps.py) | PNG / PDF / SVG | — |
| 旋转三角相关热图 | [rotated_correlation_heatmap.py](relationships/rotated_correlation_heatmap.py) | PNG / PDF / SVG | — |
| 聚类热图、树状图、标准化与分组注释 | [cluster_heatmap_and_dendrogram.py](relationships/cluster_heatmap_and_dendrogram.py) | PNG / PDF / SVG | — |
| 各组内独立排序的分块聚类热图 | [grouped_cluster_heatmap.py](relationships/grouped_cluster_heatmap.py) | PNG / PDF / SVG | — |
| 散点矩阵、混合变量矩阵与交互矩阵 | [scatter_matrix.py](relationships/scatter_matrix.py) | PNG / PDF / SVG | — |
| 交互式散点矩阵 | [scatter_matrix_interactive.py](relationships/scatter_matrix_interactive.py) | HTML | Plotly |
| PCA 二维、三维得分和双标图 | [pca_scores_and_biplot.py](relationships/pca_scores_and_biplot.py) | PNG / PDF / SVG | — |

## 不确定性与统计注释

[数据条件与选图说明](../references/uncertainty.md)

| 图表或画法 | 脚本 | 输出 | 专用依赖 |
| --- | --- | --- | --- |
| 误差棒、点区间、线范围与交叉条 | [error_bars_and_ranges.py](uncertainty/error_bars_and_ranges.py) | PNG / PDF / SVG | — |
| 分级误差棒与嵌套区间 | [graded_intervals.py](uncertainty/graded_intervals.py) | PNG / PDF / SVG | — |
| 置信条、眼形图与半眼图 | [confidence_strips_and_eyes.py](uncertainty/confidence_strips_and_eyes.py) | PNG / PDF / SVG | — |
| 分位数点图 | [quantile_dotplot.py](uncertainty/quantile_dotplot.py) | PNG / PDF / SVG | — |
| 置信带、嵌套置信带与拟合抽样线 | [graded_bands_and_fitted_draws.py](uncertainty/graded_bands_and_fitted_draws.py) | PNG / PDF / SVG | — |
| 线性拟合、均值置信区间与新观测预测区间 | [linear_fit_and_prediction_intervals.py](uncertainty/linear_fit_and_prediction_intervals.py) | PNG / PDF / SVG | — |
| 非线性拟合、原始误差线与模型带 | [nonlinear_fit_and_band.py](uncertainty/nonlinear_fit_and_band.py) | PNG / PDF / SVG | — |
| LOWESS 平滑与分位数回归线 | [lowess_and_quantile_regression.py](uncertainty/lowess_and_quantile_regression.py) | PNG / PDF / SVG | Statsmodels |
| 显著性括号、数值 p、星号与 ns | [significance_brackets.py](uncertainty/significance_brackets.py) | PNG / PDF / SVG | — |
| 配对样本的均值差与自助分布 | [bootstrap_estimation_plot.py](uncertainty/bootstrap_estimation_plot.py) | PNG / PDF / SVG | — |
| 两独立样本的均值差与自助分布 | [bootstrap_estimation_unpaired.py](uncertainty/bootstrap_estimation_unpaired.py) | PNG / PDF / SVG | — |
| Bland–Altman 一致性图 | [bland_altman.py](uncertainty/bland_altman.py) | PNG / PDF / SVG | — |

## 组成、流向与集合

[数据条件与选图说明](../references/composition.md)

| 图表或画法 | 脚本 | 输出 | 专用依赖 |
| --- | --- | --- | --- |
| 面积图与堆叠面积图 | [stacked_area.py](composition/stacked_area.py) | PNG / PDF / SVG | — |
| 饼图、圆环图与嵌套圆环 | [pie_and_donut.py](composition/pie_and_donut.py) | PNG / PDF / SVG | — |
| 带误差棒的分面花瓣图 | [polar_petal_intervals.py](composition/polar_petal_intervals.py) | PNG / PDF / SVG | — |
| 等角分箱的方向玫瑰图 | [directional_rose.py](composition/directional_rose.py) | PNG / PDF / SVG | — |
| 环状柱状图、发散环状柱与极坐标堆叠柱 | [diverging_and_stacked_radial_bars.py](composition/diverging_and_stacked_radial_bars.py) | PNG / PDF / SVG | — |
| 按完整路径绘制三阶段分面冲积图 | [alluvial_paths.py](composition/alluvial_paths.py) | PNG / PDF / SVG | — |
| 交互式桑基图 | [sankey_interactive.py](composition/sankey_interactive.py) | HTML | Plotly |
| 和弦图 | [chord_diagram.py](composition/chord_diagram.py) | PNG / PDF / SVG | — |
| 矩形树图与分组边框 | [rectangular_treemap.py](composition/rectangular_treemap.py) | PNG / PDF / SVG | — |
| 加权 Voronoi 树图与分面 | [voronoi_treemap.py](composition/voronoi_treemap.py) | PNG / PDF / SVG | — |
| UpSet 交集图 | [upset_plot.py](composition/upset_plot.py) | PNG / PDF / SVG | — |

## 场、网格与三维

[数据条件与选图说明](../references/fields.md)

| 图表或画法 | 脚本 | 输出 | 专用依赖 |
| --- | --- | --- | --- |
| 图像栅格、规则热图和不等距网格着色 | [raster_and_gridded_field.py](fields/raster_and_gridded_field.py) | PNG / PDF / SVG | — |
| 等值线与填色等值线 | [contour_and_filled_contour.py](fields/contour_and_filled_contour.py) | PNG / PDF / SVG | — |
| 向量箭矢、风羽与流线 | [quiver_barbs_and_streamlines.py](fields/quiver_barbs_and_streamlines.py) | PNG / PDF / SVG | — |
| 不规则三角网、三角着色和三角等值线 | [triangulation_and_contours.py](fields/triangulation_and_contours.py) | PNG / PDF / SVG | — |
| 三维线框、结构曲面和三角曲面 | [wireframe_and_surfaces.py](fields/wireframe_and_surfaces.py) | PNG / PDF / SVG | — |
| PyVista 结构网格与独立着色变量 | [pyvista_structured_grid.py](fields/pyvista_structured_grid.py) | PNG | PyVista、可用 VTK 渲染环境 |
| 3D 热图与三维频数热图 | [frequency_heatmap_3d.py](fields/frequency_heatmap_3d.py) | PNG / PDF / SVG | — |
| 三维 DEM 地形与底面等高线 | [dem_surface_and_contours.py](fields/dem_surface_and_contours.py) | PNG / PDF / SVG | — |
| PyGMT 透视地形与面上等高线 | [pygmt_terrain.py](fields/pygmt_terrain.py) | PNG / PDF | PyGMT、xarray、GMT |

## 地理与地图

[数据条件与选图说明](../references/maps.md)

| 图表或画法 | 脚本 | 输出 | 专用依赖 |
| --- | --- | --- | --- |
| Cartopy 七种投影对照 | [cartopy_projections.py](maps/cartopy_projections.py) | PNG / PDF / SVG | Cartopy |
| GeoPandas 区域底图与坐标转换 | [geopandas_boundaries.py](maps/geopandas_boundaries.py) | PNG / PDF / SVG | GeoPandas、Shapely |
| 点地图、文字地图与标注地图 | [points_labels_and_annotations.py](maps/points_labels_and_annotations.py) | PNG / PDF / SVG | — |
| 类型地图、分级统计地图与连续面色 | [categorical_and_choropleth_maps.py](maps/categorical_and_choropleth_maps.py) | PNG / PDF / SVG | — |
| 气泡地图、比例符号与多样式点标记 | [bubble_and_symbol_maps.py](maps/bubble_and_symbol_maps.py) | PNG / PDF / SVG | — |
| 连接线地图、弧线、方向和多类别流向 | [flow_lines.py](maps/flow_lines.py) | PNG / PDF / SVG | — |
| 区域内柱形图、饼图和区域叠加比例符号 | [bar_and_pie_glyph_maps.py](maps/bar_and_pie_glyph_maps.py) | PNG / PDF / SVG | — |
| 规则栅格、掩膜与等值线地图 | [raster_and_isopleth_maps.py](maps/raster_and_isopleth_maps.py) | PNG / PDF / SVG | — |
| GeoTIFF 读图、掩膜和区域裁切 | [geotiff_map.py](maps/geotiff_map.py) | PNG / PDF / SVG | Rasterio |
| NetCDF 经纬格网的时间切片和地图投影 | [netcdf_map.py](maps/netcdf_map.py) | PNG / PDF / SVG | xarray、Cartopy、SciPy |
| 点密度地图、插值等值线与插值场 | [point_density_and_interpolation.py](maps/point_density_and_interpolation.py) | PNG / PDF / SVG | — |
| 双变量分级统计地图 | [bivariate_choropleth.py](maps/bivariate_choropleth.py) | PNG / PDF / SVG | — |
| 双变量栅格图 | [bivariate_raster.py](maps/bivariate_raster.py) | PNG / PDF / SVG | — |
| 变形地图与面积比例地图 | [area_cartogram.py](maps/area_cartogram.py) | PNG / PDF / SVG | — |
| 方格变形地图、网格地图和多面板 | [tilemap.py](maps/tilemap.py) | PNG / PDF / SVG | — |
| 网格地图内嵌小型时间序列 | [tilemap_time_series.py](maps/tilemap_time_series.py) | PNG / PDF / SVG | — |
| 区位插图、大小子地图、地图拼接与定位元素 | [inset_map_and_scale_bar.py](maps/inset_map_and_scale_bar.py) | PNG / PDF / SVG | — |

## 领域专用图

[数据条件与选图说明](../references/scientific-domains.md)

| 图表或画法 | 脚本 | 输出 | 专用依赖 |
| --- | --- | --- | --- |
| 三元散点、标注连线、三角梯度与密度图 | [ternary_plots.py](scientific-domains/ternary_plots.py) | PNG / PDF / SVG | — |
| 泰勒图 | [taylor_diagram.py](scientific-domains/taylor_diagram.py) | PNG / PDF / SVG | — |
| 基因结构、GC 曲线和同源区段比较 | [genome_tracks_and_synteny.py](scientific-domains/genome_tracks_and_synteny.py) | PNG / PDF / SVG | — |
| 转录本外显子与内含子结构图 | [transcript_exon_tracks.py](scientific-domains/transcript_exon_tracks.py) | PNG / PDF / SVG | — |
| 染色体核型示意图和 CNV 轨道 | [karyotype_and_cnv.py](scientific-domains/karyotype_and_cnv.py) | PNG / PDF / SVG | — |
| 模拟解剖图谱分区及多组着色 | [anatomical_regions.py](scientific-domains/anatomical_regions.py) | PNG / PDF / SVG | — |
| Desikan–Killiany 脑区图谱与数值色标 | [desikan_killiany_atlas.py](scientific-domains/desikan_killiany_atlas.py) | PNG / PDF / SVG | MNE、三维后端、本地 FreeSurfer 图谱 |
| 树形图、圆形系统发育树与多圈热图 | [phylogenetic_tree_and_rings.py](scientific-domains/phylogenetic_tree_and_rings.py) | PNG / PDF / SVG | — |
| Mantel 检验连线与上、下三角热图 | [mantel_link_heatmap.py](scientific-domains/mantel_link_heatmap.py) | PNG / PDF / SVG | — |
| 标准与分面火山图 | [volcano_facets.py](scientific-domains/volcano_facets.py) | PNG / PDF / SVG | — |
| 带特征短线轨的火山图 | [volcano_with_feature_tracks.py](scientific-domains/volcano_with_feature_tracks.py) | PNG / PDF / SVG | — |
| 横、纵及极坐标多组火山图 | [multi_group_volcano.py](scientific-domains/multi_group_volcano.py) | PNG / PDF / SVG | — |
| 单细胞表达点图加聚类树 | [expression_dotplot_with_tree.py](scientific-domains/expression_dotplot_with_tree.py) | PNG / PDF / SVG | — |
| 固定特征顺序的单细胞表达点图 | [expression_dotplot.py](scientific-domains/expression_dotplot.py) | PNG / PDF / SVG | — |

## 组合、分面与版式

[数据条件与选图说明](../references/layout.md)

| 图表或画法 | 脚本 | 输出 | 专用依赖 |
| --- | --- | --- | --- |
| 单变量、双变量分面和多轴拼图 | [facets_and_subplot_mosaic.py](layout/facets_and_subplot_mosaic.py) | PNG / PDF / SVG | — |
| 折线加散点、误差与统计标签 | [lines_points_and_intervals.py](layout/lines_points_and_intervals.py) | PNG / PDF / SVG | — |
| 箱线、小提琴、抖动点和配对连接 | [paired_box_violin_and_points.py](layout/paired_box_violin_and_points.py) | PNG / PDF / SVG | — |
| 折线加柱形图与图表附数据表 | [line_bar_and_data_table.py](layout/line_bar_and_data_table.py) | PNG / PDF / SVG | — |
| 插图、局部放大和嵌入密度小图 | [inset_and_density_zoom.py](layout/inset_and_density_zoom.py) | PNG / PDF / SVG | — |
| 分面回归趋势、置信带与统计标签 | [faceted_regression.py](layout/faceted_regression.py) | PNG / PDF / SVG | — |
| 分面双轴散点或折线和辅助阴影 | [faceted_dual_axis.py](layout/faceted_dual_axis.py) | PNG / PDF / SVG | — |
| 分类区域散点与对齐的边缘箱线 | [classification_with_marginal_boxes.py](layout/classification_with_marginal_boxes.py) | PNG / PDF / SVG | — |
| 环状柱形与中心统计组合 | [radial_bars_with_inset.py](layout/radial_bars_with_inset.py) | PNG / PDF / SVG | — |
| 注释图层、参考线、发散线、选区、文本和样式 | [annotations_and_reference_layers.py](layout/annotations_and_reference_layers.py) | PNG / PDF / SVG | — |
| 导出设置 | [figure_export.py](layout/figure_export.py) | PNG / PDF / SVG | — |
