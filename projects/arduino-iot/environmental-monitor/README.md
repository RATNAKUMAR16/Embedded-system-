# IoT Environmental Monitoring Data Record

## Project Description
Validate sensor fields and encode an environmental reading as one JSON record.

## Objective
Practice a clean data boundary between sensor acquisition and downstream transport.

## Technologies Used
Python 3.10+, `json`, standard library.

## Requirements
Python 3.10+; caller supplies sensor values and timestamp.

## Working Principle
The record contains a timestamp, temperature, and relative humidity; values are range-checked before serialization.

## Implementation
`make_record` returns a JSON string and rejects invalid timestamps or sensor ranges.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_record.py`.

## Circuit Diagram
Not applicable: this code serializes provided data and does not read sensors or publish to a broker.

## Results and Output
The demo prints JSON built from declared example inputs. It does not represent live environmental data.

## Applications
Payload-format exercises for local logs or later IoT integration.

## Future Improvements
Add a transport adapter, authentication, retry policy, and privacy/security review before sending data remotely.
