# Arduino Sensor Reading Sketch

## Project Description
Read the analog value on `A0` and report the raw ADC code and a voltage estimate over serial.

## Objective
Practice the microcontroller loop and serial output pattern while making board assumptions explicit.

## Technologies Used
Arduino C++ sketch and Arduino IDE/CLI.

## Requirements
An Arduino-compatible board and USB connection are needed only to compile/upload and observe the sketch. ADC reference and resolution must match the selected board.

## Working Principle
The sketch reads `analogRead(A0)` and scales the code using configurable `ADC_MAX` and `ADC_REFERENCE_V` constants. No sensor conversion is assumed.

## Implementation
The sketch prints CSV-like rows: elapsed milliseconds, raw code, estimated input voltage.

## Execution Instructions
Open `src/sensor_reading.ino` in Arduino IDE, select the exact board/port, review the constants, upload, then open Serial Monitor at 9600 baud. Hardware setup is not validated here.

## Circuit Diagram
`Sensor output -> A0`, sensor ground -> board ground, and only a board-safe signal range at A0. Use a datasheet and suitable conditioning; no sensor or resistor values are prescribed.

## Results and Output
The sketch format is documented; no board output is claimed because no hardware was connected or tested.

## Applications
A starting point for sensor acquisition and serial logging.

## Future Improvements
Add a sensor-specific conversion based on its datasheet, calibration, input protection, and recorded tests on a named board.
