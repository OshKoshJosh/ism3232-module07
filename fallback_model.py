# fallback_model.py
# Author: Joshua Reddish


class FallbackModel:
    """Use a backup model when the primary model cannot respond."""

    def __init__(self, primary, backup):
        """Store the primary and backup models."""
        self.primary = primary
        self.backup = backup

    def decide(self, instructions, history, tools):
        """Ask the primary model first, then the backup if needed."""
        decision = self.primary.decide(instructions, history, tools)

        if decision is None:
            return self.backup.decide(instructions, history, tools)

        return decision
