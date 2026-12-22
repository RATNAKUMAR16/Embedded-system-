# ECE Simulation and Design Projects

Software models and design documentation for analog electronics, signals, communications, Arduino/IoT, Verilog, and PCB fundamentals. Simulations are not hardware measurements.

## Analog Electronics
- [Basic Amplifier Simulation](projects/analog/basic-amplifier/README.md)
- [Diode Characteristics Analysis](projects/analog/diode-characteristics/README.md)
- [Transistor Characteristics Analysis](projects/analog/transistor-characteristics/README.md)

## Signals and Systems
- [Signal Generation and Visualization Data](projects/signals/signal-generation/README.md)
- [Convolution Demonstration](projects/signals/convolution/README.md)
- [Fourier Transform Demonstration](projects/signals/fourier-transform/README.md)
- [Sampling Theorem Simulation](projects/signals/sampling-theorem/README.md)

## Arduino and IoT
- [Arduino Sensor Reading Sketch](projects/arduino-iot/arduino-sensor/README.md)
- [Smart Home Monitoring Logic](projects/arduino-iot/smart-home/README.md)
- [IoT Environmental Data Record](projects/arduino-iot/environmental-monitor/README.md)

## VLSI and Digital Design
- [Verilog Logic Gates](projects/vlsi/verilog-logic-gates/README.md)
- [Verilog Counter](projects/vlsi/verilog-counter/README.md)
- [Verilog Full Adder](projects/vlsi/verilog-full-adder/README.md)

## PCB and Circuit Documentation
- [PCB Design Fundamentals](projects/pcb/pcb-fundamentals/README.md)
- [Electronic Circuit Documentation](projects/pcb/circuit-documentation/README.md)

## Checks
Python projects use Python 3.10+ and the standard library. Run their tests with `find projects -name 'test_*.py' -print0 | xargs -0 -n1 python`. Verilog examples include testbenches; install Icarus Verilog to run them as described in each README.
