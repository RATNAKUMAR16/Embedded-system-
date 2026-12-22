# Fourier Transform Demonstration

## Project Description
Calculate a direct DFT magnitude spectrum for a finite real-valued sequence.

## Objective
Relate frequency-bin indices to a finite sequence's complex sinusoidal projections.

## Technologies Used
Python 3.10+, `cmath`, standard library.

## Requirements
Python 3.10+; no third-party packages.

## Working Principle
The DFT is computed directly in O(N²). Magnitude values are not normalized by default; bins are indexed from 0 to N-1.

## Implementation
`dft` returns complex coefficients; `magnitudes` maps them to absolute values.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_dft.py` for tests.

## Circuit Diagram
Not applicable: this project processes a finite sequence in software.

## Results and Output
For `[1, 0, -1, 0]`, the demo reports a non-zero component at bin 1 and bin 3 (rounding aside); this follows the four-point DFT.

## Applications
Spectrum-analysis fundamentals and reference checks for optimized FFT libraries.

## Future Improvements
Add frequency-axis scaling, window functions, and optional plotting.
