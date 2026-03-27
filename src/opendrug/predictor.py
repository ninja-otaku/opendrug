"""Property predictor — synthetic stub, real version uses AttentiveFP GNN."""

import hashlib


class PropertyPredictor:
    """Predicts pIC50 values for compound-target pairs.

    NOTE: This is a synthetic predictor using a hash-based deterministic function.
    The production version uses AttentiveFP (Attentive FP graph neural network)
    trained on ChEMBL bioactivity data for neglected disease targets.
    """

    @staticmethod
    def predict_pic50(smiles: str, target_id: str) -> float:
        """Return a deterministic synthetic pIC50 in range [4.0, 9.0].

        Args:
            smiles: SMILES string of the compound.
            target_id: Identifier of the protein target.

        Returns:
            Predicted pIC50 value (float, range 4–9).
        """
        key = f"{smiles}::{target_id}"
        digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
        # Use first 8 hex chars -> integer in [0, 16^8) -> scale to [4, 9]
        value = int(digest[:8], 16)
        return 4.0 + (value / 0xFFFFFFFF) * 5.0
