# Basic Amplifier Simulation

## Project Description
Calculate the ideal closed-loop gain and clipped output of a non-inverting amplifier model.

## Objective
Relate resistor ratio, input amplitude, and supply rails in a simple amplifier calculation.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; no third-party packages.

## Working Principle
The ideal gain is `1 + Rf/Rg`. The output is limited to the configured positive and negative rails; this omits bandwidth, slew rate, loading, offset, and device non-idealities.

## Implementation
The function validates positive resistances and ordered rails, then returns gain and clipped output.

## Execution Instructions
Run `python examples/demo.py` in this directory; run `python tests/test_amplifier.py` for tests.

## Circuit Diagram
Conceptual non-inverting topology: `Vin -> (+) op-amp`; `Vout -> Rf -> (-)`; `(-) -> Rg -> ground`. This text is not a PCB or hardware schematic.

## Results and Output
For `Rf=9 kΩ`, `Rg=1 kΩ`, and `Vin=0.2 V`, ideal gain is 10 and the unclipped output is 2.0 V, provided the rails allow it.

## Applications
First-pass gain calculations and teaching ideal feedback concepts.

## Future Improvements
Add frequency response and a separately documented non-ideal op-amp model.
