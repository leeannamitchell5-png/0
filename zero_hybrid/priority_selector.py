from target_validator import TargetValidator

class PrioritySelector:
    def __init__(self, fish_memory, shot_tracker):
        self.fish_memory = fish_memory
        self.shot_tracker = shot_tracker
        self.validator = TargetValidator()  # NEW

    def __init__select_targets(self, fishes):
        from target_validator import TargetValidator
        # 🔥 NEW: run validation layer FIRST
        valid_targets = self.validator.update(fishes)

        # existing prioritization logic (UNCHANGED)
        prioritized = sorted(valid_targets, key=lambda f: f.area, reverse=True)

        return prioritized