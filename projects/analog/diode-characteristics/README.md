# Diode Characteristics Analysis

## Project Description
Evaluate the Shockley diode equation over a user-provided voltage sweep and print current values.

## Objective
Explore the idealized nonlinear relationship between forward voltage and diode current.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; no third-party packages.

## Working Principle
The model computes `I = Is * (exp(Vd/(n*Vt)) - 1)`. It is valid only as an idealized equation over a reasonable voltage range; series resistance, breakdown, temperature variation, and self-heating are omitted.

## Implementation
`src/diode.py` validates physical parameters and calculates current. The demo sweeps a small voltage range.

## Execution Instructions
Run `python examples/demo.py` in this folder; `python tests/test_diode.py` runs checks.

## Circuit Diagram
Not applicable: this repository evaluates a mathematical component model and contains no physical circuit schematic.

## Results and Output
The demo prints calculated currents for its declared sweep. Values are model outputs, not measured characteristics.

## Applications
Learning how an exponential component model differs from a constant-drop approximation.

## Future Improvements
Add temperature and series-resistance parameters and compare against a clearly sourced device datasheet.
