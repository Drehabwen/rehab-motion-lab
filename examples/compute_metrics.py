from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from rehab_motion_lab import (  # noqa: E402
    angle_degrees,
    classify_symmetry_risk,
    normalized_symmetry_index,
    squat_depth_ratio,
)


def main() -> None:
    left_hip = (0.2, 0.45)
    left_knee = (0.25, 0.70)
    left_ankle = (0.26, 0.95)
    right_score = 14.0
    left_score = 17.5

    knee_angle = angle_degrees(left_hip, left_knee, left_ankle)
    depth = squat_depth_ratio(hip_y=0.76, knee_y=0.70, ankle_y=0.95)
    symmetry = normalized_symmetry_index(left_score, right_score)

    print(f"knee_angle_degrees={knee_angle:.2f}")
    print(f"squat_depth_ratio={depth:.2f}")
    print(f"symmetry_index={symmetry:.2f}")
    print(f"risk_band={classify_symmetry_risk(symmetry)}")


if __name__ == "__main__":
    main()
