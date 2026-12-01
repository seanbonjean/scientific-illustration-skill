# 不确定性与统计注释

明确区间描述什么。SD 描述观测离散程度，SE 描述估计量的抽样波动，CI 描述估计程序的置信区间，预测区间针对新观测，可信区间基于后验。标明单位、区间概率、单双侧、估计方法和独立单位。

## 误差棒、点区间、线范围与交叉条

输入为「中心、下界、上界」汇总，或同条件的原始重复。Matplotlib 的不对称误差用距中心的非负差值。点区间使用点加误差棒。范围线用于只有端点。交叉条（crossbar）用矩形呈现范围、横线标中心。x、y 不确定性都有时，可画双向误差，相关性较强时考虑误差椭圆或联合分布。

[误差棒、点区间、线范围与交叉条](../examples/uncertainty/error_bars_and_ranges.py)

用 `fmt="o-"` 可画有序点和误差棒，前提是各点可按同一轨迹连接。柱式误差见[统计柱](amounts.md)。

## 分级误差棒与嵌套区间

输入为同一位置的点和多层区间，如 50%/80%/95% 等尾后验区间。窄区间线更粗，以读出精确端点。写明每层概率，检验各层区间的包含关系。

[分级误差棒与嵌套区间](../examples/uncertainty/graded_intervals.py)

## 置信条、眼形图与半眼图

输入为抽样分布、后验样本或已知解析分布。置信条用深浅呈密度，高度固定。眼形、半眼把密度形状和选定区间一起画，便于读取中心、区间与尾部。单组太少或零方差时显示点或离散概率。以下各组用同一 KDE 幅值倍率和密度色标。

[置信条、眼形图与半眼图](../examples/uncertainty/confidence_strips_and_eyes.py)

## 分位数点图

输入为参数抽样值或逆 CDF。取固定概率位置的分位数，各点代表相等概率质量，按箱堆放显示分布。点数和分箱决定分辨率，在图注写明每点概率。原始观测堆点图见[分布图](distributions.md)。

[分位数点图](../examples/uncertainty/quantile_dotplot.py)

## 置信带、嵌套置信带与拟合抽样线

输入为有序 x 和模型中心/区间或一组同网格拟合抽样。按 x 排序，用 `fill_between` 显示上下界。分级带以深浅明确水平，抽样线强调可能的共同轨迹。示例在独立观测的前提下按观测行 bootstrap，区间是逐点区间。配对、集群或时间相关的数据需使用相应重抽样单位。

[置信带、嵌套置信带与拟合抽样线](../examples/uncertainty/graded_bands_and_fitted_draws.py)

## 线性拟合、均值置信区间与新观测预测区间

输入为成对独立数据 x、y，或统计模型给出的预测表。选择模型与推断方案后，在有序网格计算中心、均值 CI 和观察 PI。下例是含截距的一元 OLS，在同方差、独立、近似正态误差的假设下计算逐点 t 区间。预测区间面向单个新观测。多元模型可用 `statsmodels` 的 `get_prediction(...).summary_frame()` 区分 `mean_ci_*` 与 `obs_ci_*`。

[线性拟合、均值置信区间与新观测预测区间](../examples/uncertainty/linear_fit_and_prediction_intervals.py)

## 非线性拟合、原始误差线与模型带

输入为成对 x、y 和有理论/经验意义的函数，可有独立观测标准差。用 `curve_fit` 估计参数，参数协方差可通过雅可比传播到拟合均值。此例周期角频率预先固定，未知幅值和偏移量，使用已知的独立高斯标准差与逐点正态区间。非线性复杂、方差相关或样本较少时，按拟合设计用模拟/自助法求区间。

[非线性拟合、原始误差线与模型带](../examples/uncertainty/nonlinear_fit_and_band.py)

## LOWESS 平滑与分位数回归线

输入为连续 x、y。LOWESS 用于无指定函数时探索局部趋势，说明邻域比例、鲁棒迭代和边缘行为。分位数回归展示条件分布的中位数或尾部分位数。LOWESS 置信带可按观测重抽样并在同一网格预测，示例为独立单位的 95% 逐点带。用 `statsmodels`。

[LOWESS 平滑与分位数回归线](../examples/uncertainty/lowess_and_quantile_regression.py)（依赖 Statsmodels）

## 显著性括号、数值 p、星号与 ns

输入为与图层对应的比较表，包含左右位置、比较设计、p 或调整后 p 和标注高度。课程用到 Welch 或等方差两独立样本检验、Mann–Whitney U 等。有配对则用其配对检验。下面用 Welch 检验和 Holm 调整演示。星号阈值在图注说明，ns 不提供等效性证据。保留用户采用的报告口径。

[显著性括号、数值 p、星号与 ns](../examples/uncertainty/significance_brackets.py)

替换 `label` 为 `"***" if p_value < 0.001 else "**" if p_value < 0.01 else "*" if p_value < 0.05 else "ns"` 可切换标注形式。对误差线、分组柱或分面，用同一算法计算组内比较，并按实际横坐标调用括号。

## 估计图与效应量自助分布

输入为两个独立或配对样本，或多个对照对。原始值一侧绘出，另一侧画预先定义的效应量和 bootstrap 分布/区间。下例为配对均值差，以完整配对 ID 为单位抽样。独立组各自重抽样，多对比较可按预定基准逐对分面，统一效应轴。

[配对样本的均值差与自助分布](../examples/uncertainty/bootstrap_estimation_plot.py)

[两独立样本的均值差与自助分布](../examples/uncertainty/bootstrap_estimation_unpaired.py)

## Bland–Altman 一致性图

输入为同一单位上的两方法测量，单位相同。x 为两测量均值，y 为有方向的差。显示平均差和一致性界限，检查量级依赖和异方差。下例界限为均差 ± 1.96 样本 SD，假设差值近似正态且单位独立。多次测量的单位应用相应的一致性分析模型。

[Bland–Altman 一致性图](../examples/uncertainty/bland_altman.py)

[区间和密度图形的定义](https://cran.r-project.org/web/packages/ggdist/vignettes/slabinterval.html) · [Statsmodels 均值及观测预测](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLSResults.get_prediction.html)
