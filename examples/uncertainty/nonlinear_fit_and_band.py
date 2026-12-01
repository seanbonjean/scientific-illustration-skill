"""非线性拟合、原始误差线与模型带的 Python 绘图示例。"""

import argparse
from pathlib import Path


def main() -> None:
    """运行绘图示例并导出图形。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("figures"),
                        help="输出目录，默认使用当前工作目录下的 figures")
    parser.add_argument("--format", choices=('png', 'pdf', 'svg'), default="png")
    args = parser.parse_args()

    import matplotlib

    matplotlib.use("Agg")

    import numpy as np
    import matplotlib.pyplot as plt
    from scipy.optimize import curve_fit
    from numpy.typing import NDArray

    rng = np.random.default_rng(39)

    x = np.linspace(0, 8, 40)

    grid = np.linspace(x.min(), x.max(), 180)

    def periodic_curve(inputs: NDArray, amplitude: float, offset: float) -> NDArray:
        """Return offset sine values. inputs are x locations, amplitude is height, offset sets the mean."""
        return offset + amplitude * np.sin(inputs)

    measurement_sd = np.full(len(x), 0.2)
    response = periodic_curve(x, 0.8, 3.1) + rng.normal(0, measurement_sd)
    parameters, covariance = curve_fit(periodic_curve, x, response,
                                       sigma=measurement_sd, absolute_sigma=True)
    fit_values = periodic_curve(grid, *parameters)
    jacobian = np.column_stack([np.sin(grid), np.ones_like(grid)])
    half_width = 1.96 * np.sqrt(np.einsum("ij,jk,ik->i", jacobian, covariance, jacobian))
    fig, ax = plt.subplots(layout="constrained")
    ax.errorbar(x, response, yerr=measurement_sd, fmt=".", alpha=0.5, label="Measurement ± SD")
    ax.plot(grid, fit_values, label="Fitted mean")
    ax.fill_between(grid, fit_values - half_width, fit_values + half_width,
                    alpha=0.28, label="Approx. 95% pointwise CI")
    ax.legend()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    with matplotlib.rc_context({"pdf.fonttype": 42, "svg.fonttype": "none"}):
        output = args.output_dir / f"nonlinear_fit_and_band.{args.format}"
        fig.savefig(output, dpi=170, facecolor="white")
        plt.close(fig)
        print(output.resolve())


if __name__ == "__main__":
    main()
