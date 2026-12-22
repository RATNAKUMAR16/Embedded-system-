# Transistor Characteristics Analysis

## Project Description
Generate idealized collector-current curves for a simple common-emitter BJT model over base-current and collector-emitter voltage grids.

## Objective
Visualize current gain and a simple saturation boundary without implying a particular device model.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; no third-party packages.

## Working Principle
The teaching model uses `Ic = min(beta * Ib, Vce/Rc)`. It ignores Early effect, temperature, leakage, nonlinear regions, and transistor-specific limits.

## Implementation
`src/bjt.py` returns tabular `(Ib, Vce, Ic)` rows after validating the parameters.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_bjt.py` for checks.

## Circuit Diagram
Conceptual common-emitter test: base current `Ib` is the input, collector load `Rc` connects to a supply, and `Vce` is swept. This is a model description, not a physical test procedure.

## Results and Output
The demo prints values calculated from its stated beta and load resistance; no transistor was measured.

## Applications
Introductory transistor-region and load-line exercises.

## Future Improvements
Add a documented piecewise model and compare to real measurements only when the device, setup, and uncertainty are recorded.
