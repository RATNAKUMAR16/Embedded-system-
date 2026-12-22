# Verilog Counter Design

## Project Description
Implement a parameterized modulo counter with synchronous reset and enable.

## Objective
Practice sequential logic, nonblocking assignments, and parameterized widths.

## Technologies Used
Verilog-2001; Icarus Verilog (`iverilog`) optional.

## Requirements
Install Icarus Verilog for the testbench; no hardware target is required.

## Working Principle
On each rising clock edge, reset has priority; otherwise an enabled count advances and wraps at `MODULUS-1`.

## Implementation
The design uses an integer parameter and a width parameter. The testbench checks reset, enable, and wrap behavior for a small modulus.

## Execution Instructions
Run `iverilog -g2012 -o /tmp/counter src/modulo_counter.v testbench/tb_counter.v && vvp /tmp/counter` from this folder.

## Circuit Diagram
A clock, reset, enable, and count bus are modeled as ports; physical clocking and timing constraints are not supplied.

## Results and Output
The testbench prints `PASS` when its checks succeed; no FPGA synthesis or hardware test is claimed.

## Applications
Sequential design exercises and testbench practice.

## Future Improvements
Add asynchronous reset variants and assertions for parameter corner cases.
