"""CLI entrypoint for OpenDrug."""

import argparse

from opendrug.compounds import Compound, CompoundFilter
from opendrug.docking import DockingEngine
from opendrug.publisher import ResultsPublisher
from opendrug.targets import TargetLibrary


def screen(target_id: str, n_compounds: int) -> None:
    """Screen compounds against a target."""
    library = TargetLibrary()
    matches = [t for t in library.get_all() if t.target_id == target_id]
    if not matches:
        print(f"Target '{target_id}' not found. Available targets:")
        for t in library.get_all():
            print(f"  {t.target_id} — {t.name} ({t.disease})")
        return
    target = matches[0]
    print(f"Screening against: {target.name} ({target.disease})")

    engine = DockingEngine()
    publisher = ResultsPublisher()

    compounds = [
        Compound(
            smiles=f"C{'C' * (i % 10)}N",
            compound_id=f"CPD{i:04d}",
            source="synthetic",
            mw=100.0 + i * 3.0,
            logp=0.5 + (i % 10) * 0.3,
        )
        for i in range(n_compounds)
    ]

    filtered = [c for c in compounds if CompoundFilter.lipinski_ro5(c)]
    print(f"Compounds passing Ro5: {len(filtered)}/{len(compounds)}")

    results = engine.dock_batch([c.smiles for c in filtered], target)
    for r in results:
        publisher.save(r)

    top = publisher.get_top_n(target.target_id, n=10)
    print(f"\nTop 10 hits for {target.name}:")
    for r in top:
        print(f"  Rank {r.rank:3d} | Score {r.predicted_score:7.3f} | {r.smiles[:30]}")


def main() -> None:
    parser = argparse.ArgumentParser(description="OpenDrug: AI drug discovery for neglected diseases")
    subparsers = parser.add_subparsers(dest="command", required=True)

    screen_p = subparsers.add_parser("screen", help="Screen compounds against a target")
    screen_p.add_argument("--target", required=True, help="Target ID")
    screen_p.add_argument("--n-compounds", type=int, default=100, help="Number of compounds to generate")

    args = parser.parse_args()
    if args.command == "screen":
        screen(args.target, args.n_compounds)


if __name__ == "__main__":
    main()
