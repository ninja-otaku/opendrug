"""Docking engine — synthetic scoring stub."""

import hashlib
from dataclasses import dataclass

from opendrug.targets import Target


@dataclass
class DockingResult:
    """Result of a docking simulation."""

    smiles: str
    target_id: str
    predicted_score: float
    rank: int


class DockingEngine:
    """Docking engine using synthetic scoring.

    NOTE: Production version integrates with AutoDock-GPU or Glide via
    a subprocess wrapper. Scores are in kcal/mol (lower = better).
    """

    @staticmethod
    def dock(smiles: str, target: Target) -> DockingResult:
        """Dock a compound against a target and return a synthetic DockingResult.

        Args:
            smiles: SMILES string of the compound.
            target: Target object to dock against.

        Returns:
            DockingResult with synthetic predicted_score.
        """
        key = f"{smiles}::{target.target_id}"
        digest = hashlib.md5(key.encode("utf-8")).hexdigest()
        raw = int(digest[:6], 16)
        # Score in range [-12.0, -3.0] kcal/mol (lower = better binding)
        score = -3.0 - (raw / 0xFFFFFF) * 9.0
        # Rank placeholder (set externally when batch docking)
        return DockingResult(
            smiles=smiles,
            target_id=target.target_id,
            predicted_score=score,
            rank=0,
        )

    def dock_batch(self, smiles_list: list[str], target: Target) -> list[DockingResult]:
        """Dock multiple compounds and return ranked results."""
        results = [self.dock(smi, target) for smi in smiles_list]
        results.sort(key=lambda r: r.predicted_score)
        for i, r in enumerate(results):
            r.rank = i + 1
        return results
