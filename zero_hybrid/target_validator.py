import numpy as np
from collections import deque

class TargetValidator:
    def __init__(self):
        self.targets = {}

    def update(self, fishes):
        validated = []

        for fish in fishes:
            fid = fish.id

            if fid not in self.targets:
                self.targets[fid] = {
                    "confidence": 0.0,
                    "history": deque(maxlen=5),
                    "stable_count": 0
                }

            data = self.targets[fid]

            # --- HISTORY ---
            data["history"].append((fish.x, fish.y, fish.area))

            # --- PERSISTENCE ---
            age = fish.age
            speed = fish.speed
            required_age = max(2, int(6 - speed))

            persistence_score = min(1.0, age / max(required_age, 1))

            # --- MOTION CONSISTENCY ---
            if len(data["history"]) >= 3:
                dx1 = data["history"][-1][0] - data["history"][-2][0]
                dx2 = data["history"][-2][0] - data["history"][-3][0]
                motion_consistency = 1.0 if abs(dx1 - dx2) < 10 else 0.5
            else:
                motion_consistency = 0.5

            # --- STABILITY ---
            areas = [h[2] for h in data["history"]]
            if len(areas) > 1:
                variance = np.std(areas)
                stability = 1.0 / (1.0 + variance / 50.0)
            else:
                stability = 0.5

            # --- SCORE ---
            score = (
                persistence_score * 0.3 +
                motion_consistency * 0.3 +
                stability * 0.4
            )

            # --- CONFIDENCE ---
            if score > 0.6:
                data["confidence"] += 0.1
                data["stable_count"] += 1
            else:
                data["confidence"] *= 0.9

            # --- FINAL VALIDATION ---
            if (
                age >= required_age and
                data["confidence"] > 0.6 and
                data["stable_count"] >= 2
            ):
                validated.append(fish)

        return validated