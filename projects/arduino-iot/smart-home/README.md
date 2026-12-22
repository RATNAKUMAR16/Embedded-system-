# Smart Home Monitoring Logic

## Project Description
Evaluate a small set of supplied room readings and produce advisory status labels.

## Objective
Practice rule-based monitoring without controlling real appliances.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; readings must be supplied by the caller.

## Working Principle
Each sensor reading is compared with explicit minimum/maximum bounds. The output is a list of alerts; it does not switch a relay or connect to a network.

## Implementation
The function validates each reading and threshold pair and returns deterministic text labels.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_rules.py`.

## Circuit Diagram
Not applicable: this repository implements policy logic only. Do not connect this software directly to mains equipment.

## Results and Output
The example returns labels for literal inputs included in the demo; these are not real home measurements.

## Applications
Rule-engine exercises and preparation for a simulated home-monitoring dashboard.

## Future Improvements
Add configuration files, event timestamps, safe actuator interfaces, and security review before any hardware integration.
