"""Compound dataclass and Lipinski Rule-of-Five filter."""

from dataclasses import dataclass


@dataclass
class Compound:
    """Represents a chemical compound."""

    smiles: str
    compound_id: str
    source: str
    mw: float
    logp: float


class CompoundFilter:
    """Filter compounds based on drug-likeness criteria."""

    @staticmethod
    def _count_hbd(smiles: str) -> int:
        """Count hydrogen bond donors (N-H and O-H) from SMILES.

        Uses a simple heuristic: count N and O atoms as potential HBD proxies.
        """
        return smiles.count("N") + smiles.count("O")

    @staticmethod
    def _count_hba(smiles: str) -> int:
        """Count hydrogen bond acceptors (N and O atoms) from SMILES using regex."""
        return smiles.count("N") + smiles.count("O") + smiles.count("n") + smiles.count("o")

    @staticmethod
    def lipinski_ro5(compound: Compound) -> bool:
        """Apply Lipinski Rule of Five filter.

        Rules:
        - MW <= 500 Da
        - logP <= 5
        - HBD <= 5 (N + O count as proxy)
        - HBA <= 10 (N + O count as proxy)
        """
        hbd = CompoundFilter._count_hbd(compound.smiles)
        hba = CompoundFilter._count_hba(compound.smiles)
        return (
            compound.mw <= 500
            and compound.logp <= 5
            and hbd <= 5
            and hba <= 10
        )
