"""Results publisher — DuckDB-backed store for docking results."""

import csv
from pathlib import Path

import duckdb

from opendrug.docking import DockingResult


class ResultsPublisher:
    """Persist and query docking results using DuckDB."""

    CREATE_TABLE_SQL = """
        CREATE TABLE IF NOT EXISTS docking_results (
            smiles TEXT,
            target_id TEXT,
            predicted_score DOUBLE,
            rank INTEGER
        )
    """

    def __init__(self, db_path: str = ":memory:") -> None:
        """Initialize publisher with a DuckDB connection.

        Args:
            db_path: Path to DuckDB file, or ':memory:' for in-memory DB.
        """
        self.con = duckdb.connect(db_path)
        self.con.execute(self.CREATE_TABLE_SQL)

    def save(self, result: DockingResult) -> None:
        """Persist a single DockingResult."""
        self.con.execute(
            "INSERT INTO docking_results VALUES (?, ?, ?, ?)",
            (result.smiles, result.target_id, result.predicted_score, result.rank),
        )

    def get_top_n(self, target_id: str, n: int = 10) -> list[DockingResult]:
        """Return top N results for a target ordered by predicted_score (ascending)."""
        rows = self.con.execute(
            "SELECT smiles, target_id, predicted_score, rank "
            "FROM docking_results WHERE target_id = ? "
            "ORDER BY predicted_score ASC LIMIT ?",
            (target_id, n),
        ).fetchall()
        return [DockingResult(*row) for row in rows]

    def export_csv(self, path: str) -> None:
        """Export all results to a CSV file."""
        rows = self.con.execute(
            "SELECT smiles, target_id, predicted_score, rank FROM docking_results"
        ).fetchall()
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["smiles", "target_id", "predicted_score", "rank"])
            writer.writerows(rows)
