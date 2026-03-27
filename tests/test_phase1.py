"""Phase 1 tests for OpenDrug."""

from opendrug.compounds import Compound, CompoundFilter
from opendrug.docking import DockingEngine, DockingResult
from opendrug.predictor import PropertyPredictor
from opendrug.publisher import ResultsPublisher
from opendrug.targets import Target, TargetLibrary


# ---------------------------------------------------------------------------
# Target library tests
# ---------------------------------------------------------------------------

def test_target_library_get_all():
    targets = TargetLibrary.get_all()
    assert len(targets) == 10
    assert all(isinstance(t, Target) for t in targets)


def test_target_library_get_by_disease():
    results = TargetLibrary.get_by_disease("malaria")
    assert len(results) >= 1
    assert any("Malaria" in t.disease for t in results)


def test_target_library_trypanosoma_exists():
    targets = TargetLibrary.get_all()
    ids = [t.target_id for t in targets]
    assert "trypanosoma_rel1" in ids


# ---------------------------------------------------------------------------
# Compound filter tests
# ---------------------------------------------------------------------------

def test_lipinski_ro5_pass():
    c = Compound(smiles="CC(=O)Oc1ccccc1C(=O)O", compound_id="aspirin", source="test", mw=180.2, logp=1.2)
    assert CompoundFilter.lipinski_ro5(c) is True


def test_lipinski_ro5_fail_mw():
    c = Compound(smiles="C", compound_id="heavy", source="test", mw=600.0, logp=2.0)
    assert CompoundFilter.lipinski_ro5(c) is False


def test_lipinski_ro5_fail_logp():
    c = Compound(smiles="C", compound_id="lipophilic", source="test", mw=300.0, logp=6.0)
    assert CompoundFilter.lipinski_ro5(c) is False


# ---------------------------------------------------------------------------
# Predictor tests
# ---------------------------------------------------------------------------

def test_predictor_determinism():
    smiles = "CC(=O)Oc1ccccc1C(=O)O"
    target_id = "trypanosoma_rel1"
    p1 = PropertyPredictor.predict_pic50(smiles, target_id)
    p2 = PropertyPredictor.predict_pic50(smiles, target_id)
    assert p1 == p2


def test_predictor_range():
    pic50 = PropertyPredictor.predict_pic50("CCN", "malaria_target")
    assert 4.0 <= pic50 <= 9.0


def test_predictor_different_inputs():
    p1 = PropertyPredictor.predict_pic50("CC", "T1")
    p2 = PropertyPredictor.predict_pic50("CC", "T2")
    # Different targets should give different scores
    assert p1 != p2


# ---------------------------------------------------------------------------
# Publisher CRUD tests
# ---------------------------------------------------------------------------

def _make_result(smiles="CC", target_id="trypanosoma_rel1", score=-8.5, rank=1):
    return DockingResult(smiles=smiles, target_id=target_id, predicted_score=score, rank=rank)


def test_publisher_save_and_retrieve():
    pub = ResultsPublisher()  # in-memory
    r = _make_result()
    pub.save(r)
    top = pub.get_top_n("trypanosoma_rel1", n=5)
    assert len(top) == 1
    assert top[0].smiles == "CC"


def test_publisher_get_top_n_ordering():
    pub = ResultsPublisher()
    pub.save(_make_result(smiles="A", score=-5.0, rank=3))
    pub.save(_make_result(smiles="B", score=-10.0, rank=1))
    pub.save(_make_result(smiles="C", score=-8.0, rank=2))
    top = pub.get_top_n("trypanosoma_rel1", n=2)
    assert top[0].predicted_score <= top[1].predicted_score  # ascending (best binding first)


def test_publisher_export_csv(tmp_path):
    pub = ResultsPublisher()
    pub.save(_make_result())
    out = str(tmp_path / "results.csv")
    pub.export_csv(out)
    import csv
    with open(out) as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 1
    assert rows[0]["smiles"] == "CC"


def test_publisher_empty_target():
    pub = ResultsPublisher()
    pub.save(_make_result(target_id="T1"))
    top = pub.get_top_n("nonexistent_target")
    assert top == []


# ---------------------------------------------------------------------------
# Docking engine tests
# ---------------------------------------------------------------------------

def test_docking_engine_returns_result():
    engine = DockingEngine()
    targets = TargetLibrary.get_all()
    result = engine.dock("CCN", targets[0])
    assert isinstance(result, DockingResult)
    assert result.target_id == targets[0].target_id
    assert -12.0 <= result.predicted_score <= -3.0


def test_docking_batch_ranking():
    engine = DockingEngine()
    target = TargetLibrary.get_all()[0]
    smiles_list = ["CC", "CCN", "CCC", "CCCC"]
    results = engine.dock_batch(smiles_list, target)
    assert len(results) == 4
    ranks = [r.rank for r in results]
    assert sorted(ranks) == list(range(1, 5))
