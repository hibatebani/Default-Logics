from models.default import Default
from models.extensions import compute_extensions


def test_tweety_one_extension():
    exts = compute_extensions(["bird"], [Default("bird", ["flies"], "flies")])
    assert len(exts) == 1 and "flies" in exts[0]["formulas"]

def test_nixon_diamond_two_extensions():
    D = [Default("True", ["pacifist"], "pacifist"), Default("True", ["~pacifist"], "~pacifist")]
    assert len(compute_extensions([], D)) == 2

def test_no_extension():
    assert compute_extensions([], [Default("True", ["p"], "~p")]) == []

def test_blocked_default():
    D = [Default("bird", ["flies"], "flies")]
    exts = compute_extensions(["bird", "~flies"], D)
    assert len(exts) == 1 and exts[0]["generating"] == []
