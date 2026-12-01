# 场、网格与三维

先确认值位于格点、格单元、三角网顶点或散点。网格坐标长度、方向和有效边界由数据决定。需要比较数值时优先提供平面图和色标，三维视图用于观察形状、地形和网格结构。

## 图像栅格、规则热图和不等距网格着色

输入为等间距二维像素/采样矩阵时用 `imshow`。已知物理坐标时设置像素边界与原点方向。输入为「一维或二维格边坐标、Z」时用 `pcolormesh`，格宽可不等。空网格着缺失色，等面积像素用等比例显示。有格点中心而没有格边时可用 `shading="nearest"`，前提是中心描述足够。

[图像栅格、规则热图和不等距网格着色](../examples/fields/raster_and_gridded_field.py)

## 等值线与填色等值线

输入为格点 x、y、标量 Z，并有可解释的阈值。线画相同值，填色显示固定级间。适用于高程、温度、压力或计算表面。保留掩膜与边界，明确插值、单位和等级。同一值的多个面板共用 `levels`。

[等值线与填色等值线](../examples/fields/contour_and_filled_contour.py)

## 向量箭矢、风羽与流线

输入位置网格及同形的向量分量 u、v。箭矢图可读方向与相对幅度，风羽适合已注明节或其他风速单位的风场。流线要求单调均匀的正交网格，以瞬时速度场的积分线描述方向。比较不同地点/时点使用一致的箭长映射、颜色单位和密度。

[向量箭矢、风羽与流线](../examples/fields/quiver_barbs_and_streamlines.py)

## 不规则三角网、三角着色和三角等值线

输入为散点 x、y 和可选顶点标量 z，已有三角连接最好直接提供。`triplot` 检查网格结构，`tripcolor` 给三角单元或插值表面着色，`tricontour` 与 `tricontourf` 显示等值边界和填色。用边界、空洞和不可信长边判定三角掩膜。遇到非平坦的折叠曲面用面片拓扑。

[不规则三角网、三角着色和三角等值线](../examples/fields/triangulation_and_contours.py)

用现有三角面时传 `mtri.Triangulation(sample_x, sample_y, triangles=face_indices)`。若要用已测量的格单元值传 `tripcolor(triangles, facecolors=cell_values, shading="flat")`。

## 三维线框、结构曲面和三角曲面

输入为同形的 x、y、z 网格，或顶点、z 和三角连接。线框展示网格变形与方向，曲面用高度和/或颜色表达属性。若着色变量与高度不同，配各自的单位和图例，避免遮挡低值。视角和纵向放大应记录。

[三维线框、结构曲面和三角曲面](../examples/fields/wireframe_and_surfaces.py)

有交互、曲面着其他标量或数据本身是 VTK 网格时用 PyVista。源字段可独立上色，示例 z 为起伏高度。

[PyVista 结构网格与独立着色变量](../examples/fields/pyvista_structured_grid.py)（依赖 PyVista、可用 VTK 渲染环境）

## 3D 热图与三维频数热图

输入为「行类、列类、非负格值」，或「样本 × 数值」矩阵，后者按共有箱边把各列转换为频数。3D 柱高和色标映射实际格值。教程的三维频数热图以分箱为 y、样本为 x、高度和颜色为每箱频数。斜视面出现遮挡时，同时给出平面热图或采用平面版。

[3D 热图与三维频数热图](../examples/fields/frequency_heatmap_3d.py)

[Tutorial 函数的频数定义](https://jokergoo.github.io/ComplexHeatmap-reference/book/other-high-level-plots.html#density-heatmap)

## DEM 地形、透视地图、地面投影与加注等高线

输入为有水平坐标、海拔、缺失标记及单位的 DEM（GeoTIFF 或网格）。地形图用高度表达海拔，颜色可表达高程或同网格覆盖数据。用米制投影或清楚标明角度与高度。较细 DEM 按目标分辨率取样并保留缺失掩膜。地面投影、面上等高线及光照注明其含义。

[三维 DEM 地形与底面等高线](../examples/fields/dem_surface_and_contours.py)

PyGMT 适合需要地图投影、透视与面上等高线的地形，需安装兼容的 GMT 和 PyGMT。使用具名经纬维度、升序坐标、明确高程单位。`contour_pen` 需要曲面或网格模式。`drape_grid` 可另给颜色网格。

[PyGMT 透视地形与面上等高线](../examples/fields/pygmt_terrain.py)（依赖 PyGMT、xarray、GMT）

[Matplotlib 图表库](https://matplotlib.org/stable/plot_types/index.html) · [PyVista 结构网格](https://docs.pyvista.org/api/core/_autosummary/pyvista.structuredgrid) · [PyGMT 透视地形与等高线](https://www.pygmt.org/latest/api/generated/pygmt.Figure.grdview.html)
