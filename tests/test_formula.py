import pytest
from models.formula import parse, FormulaError
from models.consistency import is_consistent
from models.consequences import entails
from models.default import Default, classify


def test_parse_ok():
    parse("p -> q"); parse("(p & ~q) | r <-> True")

@pytest.mark.parametrize("bad", ["p $ q", "p &", "(p", "p q", "forall", "", "p -"])
def test_parse_errors(bad):
    with pytest.raises(FormulaError):
        parse(bad)

def test_consistency():
    assert is_consistent(["p", "p -> q"])
    assert not is_consistent(["p", "~p"])

def test_entails():
    assert entails(["p", "p -> q"], "q")
    assert not entails(["p"], "q")

def test_classify():
    assert classify(Default("True", ["p"], "p")) == "sans prérequis, normal"
    assert classify(Default("a", ["b & c"], "b")) == "semi-normal"
    assert classify(Default("a", ["b"], "c")) == "général (non semi-normal)"
