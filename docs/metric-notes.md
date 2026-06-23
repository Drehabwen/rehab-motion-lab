# Metric Notes

## Landmark Assumptions

The examples use generic 2D or 3D pose landmarks. They are intentionally provider-neutral so the same metric layer can be tested with MediaPipe, TensorFlow.js, or exported motion-capture data.

## Angle Definition

`angle_degrees(a, b, c)` returns the angle at point `b`. For example, knee flexion can be approximated with:

```text
hip -> knee -> ankle
```

## Symmetry Index

The normalized symmetry index is:

```text
abs(left - right) / mean(abs(left), abs(right)) * 100
```

This is a screening signal, not a diagnosis. It should be interpreted with clinical context and protocol quality checks.

## Risk Bands

Default bands are intentionally conservative:

- `<5%`: low
- `5-12%`: watch
- `12-20%`: elevated
- `>=20%`: high

Real deployment should calibrate these thresholds against protocol-specific data.
