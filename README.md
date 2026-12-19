# OpenPharma Analytics

An open-source Python toolkit for basic pharmaceutical analytical method validation calculations.

**Initial release:** educational/research prototype. It is not a substitute for a validated commercial system, an approved analytical procedure, or a complete ICH Q2(R2) validation protocol.

## Features

- Accuracy / percentage recovery
- Precision: mean, sample standard deviation, and %RSD
- Linear calibration regression using ordinary least squares
- Back-calculated concentrations and residuals
- LOD and LOQ estimates using the \(\sigma/S\) approach

## Installation

Requires Python 3.9 or later.

```bash
python -m pip install -r requirements.txt
```

## Quick start

```python
from openpharma.validation import percent_recovery, precision_summary
from openpharma.calibration import fit_calibration, estimate_lod_loq

recovery = percent_recovery(measured=9.8, expected=10.0)
print(f"Recovery: {recovery:.2f}%")

summary = precision_summary([10.1, 9.9, 10.0, 10.2, 9.8])
print(summary)

# Example calibration data
concentrations = [1, 2, 5, 10, 20]
responses = [102, 198, 503, 1001, 1998]
model = fit_calibration(concentrations, responses)
print(model)

# Illustrative estimate only: provide a justified response standard deviation.
lod, loq = estimate_lod_loq(sigma=2.5, slope=model.slope)
print(f"Estimated LOD: {lod:.4g}; LOQ: {loq:.4g}")
```

## Formulae used

- Percentage recovery = (measured amount / expected amount) × 100
- Sample standard deviation = square root of [sum of squared deviations / (n − 1)]
- %RSD = (sample standard deviation / mean) × 100
- Linear model: response = intercept + slope × concentration
- LOD estimate = 3.3 × σ / S
- LOQ estimate = 10 × σ / S

Here, σ is an appropriately justified standard deviation of the response (for example, from blank responses or the residual standard deviation, where scientifically justified), and S is the calibration slope. Selection and justification of σ must follow the applicable protocol and current regulatory guidance.

## Run tests

```bash
python -m pytest
```

## Scope and limitations

This project currently provides calculation utilities, not a complete method-validation decision system. It does not automatically determine whether a method passes acceptance criteria. Acceptance limits must be predefined and justified for the intended analytical purpose, analyte, matrix, concentration range, and regulatory context.

The calibration routine uses unweighted ordinary least squares. If heteroscedasticity is present, a weighted regression model may be more appropriate. Do not assume linearity from a high R-squared value alone; inspect residuals, range, model assumptions, and the applicable validation protocol.

For regulated work, independently verify calculations, document software version and inputs, perform suitable verification/validation, and review the current ICH Q2(R2), ICH Q14, pharmacopoeial, and applicable regional requirements.

## Contributing

Contributions are welcome. Please open an issue before substantial changes, add tests for new calculations, and document assumptions and units. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT. See [LICENSE](LICENSE).
