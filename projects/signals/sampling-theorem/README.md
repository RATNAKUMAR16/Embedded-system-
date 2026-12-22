# Sampling Theorem Simulation

## Project Description
Sample a sine wave at different rates and classify whether the configured sampling frequency exceeds twice the signal frequency.

## Objective
Demonstrate the Nyquist sampling condition and produce sample points for plotting.

## Technologies Used
Python 3.10+, `math`, standard library.

## Requirements
Python 3.10+; no third-party packages.

## Working Principle
For a single sinusoid of frequency `f`, the ideal Nyquist condition is `fs > 2f`. This classification does not guarantee practical reconstruction in the presence of noise, finite observation windows, or non-ideal filtering.

## Implementation
`sample_sine` returns time/value pairs and the boolean Nyquist classification.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_sampling.py` for tests.

## Circuit Diagram
Not applicable: this is a signal sampling calculation, not an ADC hardware measurement.

## Results and Output
The demo prints sample counts and whether each chosen rate satisfies the stated single-tone condition. No sampled instrument data is used.

## Applications
Studying aliasing, ADC sample-rate selection, and reconstruction assumptions.

## Future Improvements
Add alias-frequency visualization and a documented ideal reconstruction example.
