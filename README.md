# Rehab Motion Lab

Technical experiments for rehabilitation motion assessment.

This repository extracts the technology layer behind rehabilitation apps: pose landmarks, movement metrics, symmetry indices, risk bands, and reproducible assessment demos.

It is not a clinical device and should not be used as a standalone diagnostic tool.

## Scope

- Joint angle utilities from 2D or 3D landmarks
- Symmetry and posture risk metrics
- FMS / squat / Adams-style assessment primitives
- Small reproducible examples for validating scoring logic
- Documentation for turning raw pose data into interpretable evidence

## Why This Exists

Product repositories show that a screening app can be built. This repository shows the technical basis:

```text
pose landmarks
-> biomechanical features
-> symmetry and quality metrics
-> explainable evidence
-> product-level screening report
```

## Quick Start

```bash
python examples/compute_metrics.py
```

Expected output includes a knee angle, a symmetry index, and a simple risk band.

## Repository Layout

```text
src/rehab_motion_lab/
  metrics.py          # core motion metrics
docs/
  metric-notes.md     # definitions and assumptions
examples/
  compute_metrics.py  # minimal reproducible demo
```

## Related Products

- [SquatLab](https://github.com/Drehabwen/SquatLab)
- [RehabHub](https://github.com/Drehabwen/RehabHub)

## License

MIT
