# Verilog Full Adder

## Project Description
Implement a one-bit full adder and verify all eight input combinations.

## Objective
Practice combinational arithmetic and self-checking HDL testbenches.

## Technologies Used
Verilog-2001; Icarus Verilog (`iverilog`) optional.

## Requirements
Icarus Verilog for simulation. No FPGA board or physical circuit is supplied.

## Working Principle
`sum = a ^ b ^ cin`; `carry = (a & b) | (b & cin) | (a & cin)`.

## Implementation
A combinational module and a testbench compare its outputs to integer addition.

## Execution Instructions
Run `iverilog -g2012 -o /tmp/adder src/full_adder.v testbench/tb_full_adder.v && vvp /tmp/adder`.

## Circuit Diagram
Logical equations are given above; physical implementation, pinout, and timing are not part of this exercise.

## Results and Output
The testbench prints `PASS` after checking every input combination; this is a simulation expectation, not hardware evidence.

## Applications
Arithmetic logic fundamentals and HDL verification practice.

## Future Improvements
Compose multiple full-adder stages into parameterized ripple-carry addition.
