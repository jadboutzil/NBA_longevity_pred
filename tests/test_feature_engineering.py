from src import utils


def test_safe_pct_from_made_att():
    assert utils.safe_pct_from_made_att(4, 10) == 40.0
    assert utils.safe_pct_from_made_att(0, 0) == 0.0


def test_reconcile_percentage():
    corrected = utils.reconcile_percentage(50.0, 4, 10)
    assert corrected == 40.0