from models.default import Default
from models.extensions import compute_extensions
from storage import file_manager


def test_library_extensions_are_consistent():
    theories = file_manager.list_theories()
    assert theories
    for t in theories:
        D = [Default.from_dict(d) for d in t["D"]]
        assert len(compute_extensions(t["W"], D)) == len(t["extensions"]), t["id"]
