from iee_engine.core import derive, blueprint, emit


def test_three_stage_pipeline():
    o = derive("壶", "炼物", ["load", "refine"], ["粗进精出"])["ontology"]
    a = blueprint(o)["architecture"]
    sk = emit(a)["skeleton"]
    assert {s["operator"] for s in sk} >= {"load", "refine"}
    assert all("stub" in s for s in sk)
