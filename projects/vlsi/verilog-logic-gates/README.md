# Verilog Logic Gate Implementations

## Project Description
Describe common combinational gates in Verilog and provide a self-checking testbench.

## Objective
Practice module ports, continuous assignments, and exhaustive two-input checks.

## Technologies Used
Verilog-2001; Icarus Verilog (`iverilog`) is an optional simulator.

## Requirements
Install Icarus Verilog to simulate. No FPGA board is required or tested.

## Working Principle
Gate outputs are Boolean functions of the current inputs; no state or timing model is included.

## Implementation
`src/logic_gates.v` contains AND, OR, NOT, XOR, NAND, and NOR; the testbench checks all two-input combinations.

## Execution Instructions
From this directory run `iverilog -g2012 -o /tmp/gates src/logic_gates.v testbench/tb_logic_gates.v && vvp /tmp/gates`.

## Circuit Diagram
The Verilog modules define logical behavior only. Pin assignments, voltage standards, and a physical circuit are outside scope.

## Results and Output
The testbench prints `PASS` on success and calls `$fatal` on a mismatch. This output is expected from the code; no synthesis or FPGA result is claimed.

## Applications
Combinational logic learning and a starting point for synthesis experiments.

## Future Improvements
Add XNOR, parameterized vectors, and synthesis constraints for a named FPGA board.
