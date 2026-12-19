"""Small command-line demonstration for OpenPharma Analytics."""

from openpharma.validation import percent_recovery, precision_summary
from openpharma.calibration import fit_calibration, estimate_lod_loq


def main() -> None:
    print("OpenPharma Analytics - demonstration")

    recovery = percent_recovery(measured=9.8, expected=10.0)
    print(f"\nExample percentage recovery: {recovery:.2f}%")

    precision = precision_summary([10.1, 9.9, 10.0, 10.2, 9.8])
    print(
        "Example precision: "
        f"mean={precision['mean']:.4f}, "
        f"SD={precision['sample_sd']:.4f}, "
        f"%RSD={precision['rsd_percent']:.2f}%"
    )

    model = fit_calibration(
        concentrations=[1, 2, 5, 10, 20],
        responses=[102, 198, 503, 1001, 1998],
    )
    print(
        "\nExample calibration: "
        f"response = {model.intercept:.4f} + "
        f"{model.slope:.4f} × concentration"
    )
    print(f"R-squared: {model.r_squared:.6f}")
    print(f"Residuals: {model.residuals}")

    # Illustrative sigma only; select and justify sigma for real studies.
    lod, loq = estimate_lod_loq(sigma=2.5, slope=model.slope)
    print(f"Illustrative estimated LOD: {lod:.4g}")
    print(f"Illustrative estimated LOQ: {loq:.4g}")


if __name__ == "__main__":
    main()
