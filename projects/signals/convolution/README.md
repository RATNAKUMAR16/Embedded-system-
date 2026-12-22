# Convolution Demonstration

## Project Description
Compute full linear convolution for two finite real-valued sequences using the direct definition.

## Objective
Understand output length, overlap, and index alignment in discrete-time LTI systems.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; no third-party packages.

## Working Principle
For input sequences `x` and `h`, `y[n] = sum_k x[k] h[n-k]`; the full output has `len(x)+len(h)-1` samples.

## Implementation
`convolve` handles empty sequences and computes a direct O(NM) result.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_convolution.py` for tests.

## Circuit Diagram
Not applicable: this is a discrete-time mathematical operation.

## Results and Output
The example computes `[1, 2, 1] * [1, 1]` as `[1, 3, 3, 1]`; these are direct finite-sequence calculations.

## Applications
LTI system response, digital filtering lessons, and comparison with FFT convolution.

## Future Improvements
Add complex-valued sequences and input/output index labels.
