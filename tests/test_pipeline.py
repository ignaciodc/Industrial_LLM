"""Offline tests (no LLM, no embedding model): python -m pytest -q   or   python tests/test_pipeline.py"""
import contextlib
import json
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analytics.specs import DB_PATH  # noqa: E402
from experiments.machine_eval import score  # noqa: E402


def _sample(qtype, expected):
    return {"qtype": qtype, "expected": expected}


def test_scoring_numbers():
    s = _sample("temperature_mean", {"type": "number", "value": 76.94, "tolerance": 0.011})
    assert score(s, "The mean temperature of M12 is 76.94 °C.") == "correct"
    assert score(s, "The mean temperature of M12 is 70 °C.") == "wrong"
    assert score(s, "Information unavailable") == "abstain"


def test_scoring_yesno():
    s = _sample("trend", {"type": "yesno", "value": False})
    assert score(s, "No, the cycle time is stable.") == "correct"
    assert score(s, "Yes, it is increasing.") == "wrong"
    assert score(s, "The cycle time looks fine.") == "unparsed"


def test_scoring_set_and_nodata():
    s = _sample("diagnosis", {"type": "set", "value": ["temperature", "torque"]})
    assert score(s, "Temperature and torque are outside their range.") == "correct"
    assert score(s, "Only temperature.") == "wrong"
    n = _sample("no_data", {"type": "no_data"})
    assert score(n, "No data available for this machine.") == "correct"
    assert score(n, "The mean temperature of M99 is 70.1 °C.") == "wrong"


def test_database_is_deterministic():
    subprocess.run([sys.executable, str(ROOT / "database" / "create_machine_db.py")], check=True, capture_output=True)
    with contextlib.closing(sqlite3.connect(DB_PATH)) as c:
        a = c.execute("SELECT SUM(cycle_time), SUM(temperature) FROM machine_data WHERE machine_id='M1'").fetchone()
    subprocess.run([sys.executable, str(ROOT / "database" / "create_machine_db.py")], check=True, capture_output=True)
    with contextlib.closing(sqlite3.connect(DB_PATH)) as c:
        b = c.execute("SELECT SUM(cycle_time), SUM(temperature) FROM machine_data WHERE machine_id='M1'").fetchone()
    assert a == b


def test_tool_matches_independent_ground_truth():
    from experiments.pipeline import PipelineMode, run_pipeline
    data = json.loads((ROOT / "experiments" / "datasets" / "machine_benchmark.json").read_text())
    for s in data:
        r = run_pipeline(s["question"], PipelineMode.TOOL)
        assert score(s, r["answer"]) == "correct", (s["id"], s["question"])


def test_proposed_prompt_without_evidence_does_not_claim_normal(monkeypatch=None):
    import agent.llm_interface as li
    prompts = []
    li.call_llm = lambda p: prompts.append(p) or "Information unavailable"
    li.generate_answer(li.ExecutionMode.PROPOSED, "What is the mean temperature of M99?",
                       evidence={}, context_chunks=["x"], hypothesis=None)
    assert "operating normally" not in prompts[0]
    assert "No machine evidence is available" in prompts[0]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)


def test_ablation_modes_use_the_expected_components(monkeypatch):
    """DATA / NO_VALIDATOR / NO_HANDBOOK differ from PROPOSED only in the removed component."""
    subprocess.run([sys.executable, str(ROOT / "database" / "create_machine_db.py")], check=True, capture_output=True)
    import experiments.pipeline as pl

    seen = {}

    def fake_generate(mode, question, evidence=None, context_chunks=None, hypothesis=None):
        seen.update(mode=mode.name, evidence=evidence, chunks=context_chunks, hypothesis=hypothesis)
        return "ok"

    monkeypatch.setattr(pl, "generate_answer", fake_generate)
    monkeypatch.setattr(pl, "retrieve", lambda q, top_k=2: ["handbook"])
    q = "Is the cycle time of machine M9 increasing?"

    expected = {  # mode -> (LLM prompt mode, handbook given, hypothesis given)
        "PROPOSED": ("PROPOSED", True, True),
        "NO_VALIDATOR": ("PROPOSED", True, False),
        "NO_HANDBOOK": ("PROPOSED", False, True),
        "DATA": ("TOOL", False, False),
    }
    for name, (llm_mode, handbook, hypothesis) in expected.items():
        pl.run_pipeline(q, pl.PipelineMode[name])
        assert seen["mode"] == llm_mode, name
        assert seen["evidence"], name  # every variant receives the same evidence record
        assert (seen["chunks"] is not None) == handbook, name
        assert (seen["hypothesis"] is not None) == hypothesis, name


def test_ablation_prompts_share_template_when_expected(monkeypatch):
    """NEITHER uses the PROPOSED template without validator and handbook; DATA uses the TOOL template."""
    import experiments.pipeline as pl
    from agent import llm_interface as li

    prompts = {}

    def fake_call(prompt):
        prompts["last"] = prompt
        return "Yes."

    monkeypatch.setattr(li, "call_llm", fake_call)
    monkeypatch.setattr(pl, "retrieve", lambda q, top_k=2: ["HANDBOOK-CHUNK"])
    q = "Is the temperature of machine M9 outside its nominal range?"

    pl.run_pipeline(q, pl.PipelineMode.NEITHER)
    neither = prompts["last"]
    assert "Machine evidence" in neither and "76.95" in neither
    assert "Hypothesis: " not in neither and "HANDBOOK-CHUNK" not in neither and "Not available" in neither

    pl.run_pipeline(q, pl.PipelineMode.PROPOSED)
    full = prompts["last"]
    assert "Hypothesis: temperature_out_of_range" in full and "HANDBOOK-CHUNK" in full
    # identical template: the only differences are the two optional blocks
    assert full.replace("HANDBOOK-CHUNK", "").count("Industrial handbook") == neither.count("Industrial handbook")

    pl.run_pipeline(q, pl.PipelineMode.DATA)
    assert "You are an industrial monitoring assistant" in prompts["last"] and "Hypothesis validation" not in prompts["last"]


def test_hybrid_scoring_and_rubric_reduction():
    from experiments.build_hybrid_benchmark import reduce_groups
    from experiments.machine_eval import score_parts
    q = "What is the mean cycle time of M1, and which handbook analysis finds the line bottleneck?"
    assert reduce_groups(q, [["bottleneck", "line constraint"], ["cycle time", "ctt"]]) == [["line constraint"], ["ctt"]]
    assert reduce_groups(q, [["bottleneck"], ["ctt"]]) == [["ctt"]]
    s = {"qtype": "cycle_mean", "expected": {
        "type": "hybrid", "data": {"type": "number", "value": 5.0, "tolerance": 0.011},
        "groups": [["oee components"], ["slowest station", "constraint"]]}}
    ok = "The mean cycle time is 5.0 s; use the OEE components analysis to find the slowest station."
    assert score_parts(s, ok) == ("correct", "correct")
    assert score(s, ok) == "correct"
    assert score(s, "The mean cycle time is 4.1 s; use the OEE components analysis, the slowest station.") == "wrong"
    assert score(s, "The mean cycle time is 5.0 s.") == "wrong"
