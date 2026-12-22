# PCB Layout Review Checklist

1. Record the board purpose, interfaces, voltage/current ranges, environment, and mechanical constraints.
2. Select components from current datasheets; confirm package, footprint, pin numbering, and lifecycle.
3. Review the schematic for power pins, return paths, decoupling, connector orientation, and test points.
4. Select layer count and board stack-up based on signal integrity, current, and fabrication requirements.
5. Place connectors and mechanical constraints first; then place power and critical signal components.
6. Route return paths deliberately; avoid assuming a ground pour fixes a poor return path.
7. Set trace widths, clearances, via rules, and copper weights from the fab capability and electrical calculations.
8. Run electrical-rule and design-rule checks; review all warnings instead of suppressing them blindly.
9. Inspect silkscreen, polarity, reference designators, mounting, and assembly access.
10. Export fabrication and assembly files; independently inspect the generated outputs before release.

These are review prompts, not proof of compliance. Use component datasheets, applicable safety standards, and the selected manufacturer's rules for each real design.
