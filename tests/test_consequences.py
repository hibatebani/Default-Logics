from models.default import Default
from models.extensions import compute_extensions
from models.consequences import skeptical, credulous


def test_nixon():
    D = [Default("True", ["pacifist"], "pacifist"), Default("True", ["~pacifist"], "~pacifist")]
    ext = compute_extensions([], D)
    assert credulous(ext, "pacifist") and credulous(ext, "~pacifist")
    assert not skeptical(ext, "pacifist")
    assert skeptical(ext, "pacifist | ~pacifist")
