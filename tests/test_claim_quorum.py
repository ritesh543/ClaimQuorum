import json

import pytest

from conftest import address


@pytest.fixture
def opened(contract, direct_bob, direct_charlie):
    config = {"witnesses": [address(direct_bob), address(direct_charlie)], "threshold": 1,
              "submit_seconds": 60, "review_seconds": 60}
    assert contract.open_case("archive", "The archive opened on Saturday.", json.dumps(config)) == 0
    return contract


def submit(c, vm, witness, id="a", line="Saturday opening appears in the notice."):
    with vm.prank(witness):
        return c.submit_source(0, id * 64, json.dumps([line]))


def test_competing_sources_produce_disputed_outcome(opened, direct_vm, direct_bob, direct_charlie, warp, model):
    a = submit(opened, direct_vm, direct_bob)
    b = submit(opened, direct_vm, direct_charlie, "b", "The opening notice says Sunday, with no Saturday event.")
    warp(60)
    model("SUPPORT", 0)
    assert opened.classify_source(0, address(direct_bob), a) == "SUPPORT"
    assert direct_vm.run_validator()
    assert not direct_vm.run_validator(leader_result='{"line":0,"verdict":"REFUTE"}')
    with pytest.raises(Exception, match="can still change"):
        opened.finalize_case(0)
    model("REFUTE", 0)
    assert opened.classify_source(0, address(direct_charlie), b) == "REFUTE"
    assert opened.finalize_case(0) == "DISPUTED"


def test_duplicate_source_digest_and_lines_are_rejected(opened, direct_vm, direct_bob, direct_charlie):
    submit(opened, direct_vm, direct_bob)
    with pytest.raises(Exception, match="duplicate source"):
        submit(opened, direct_vm, direct_charlie, "a", "A different line.")
    with pytest.raises(Exception, match="duplicate source"):
        submit(opened, direct_vm, direct_charlie, "b")
    with pytest.raises(Exception, match="has submitted"):
        submit(opened, direct_vm, direct_bob, "c")


def test_window_boundaries_and_unreviewed_counts(opened, direct_vm, direct_bob, warp):
    digest = submit(opened, direct_vm, direct_bob)
    with pytest.raises(Exception, match="review is closed"):
        opened.classify_source(0, address(direct_bob), digest)
    with pytest.raises(Exception, match="cannot finalize"):
        opened.finalize_case(0)
    warp(120)
    assert opened.finalize_case(0) == "INCONCLUSIVE"
    assert json.loads(opened.get_case(0))["unreviewed"] == 1


def test_uninvited_author_cannot_submit(opened):
    with pytest.raises(Exception, match="not invited"):
        opened.submit_source(0, "a" * 64, '["Records in this dossier."]')


def test_finalizes_early_when_result_locked(opened, direct_vm, direct_bob, warp, model):
    digest = submit(opened, direct_vm, direct_bob)
    warp(60)
    model("SUPPORT", 0)
    opened.classify_source(0, address(direct_bob), digest)
    assert opened.finalize_case(0) == "SUPPORTED"
    with pytest.raises(Exception, match="cannot finalize"):
        opened.finalize_case(0)


def test_malformed_citation_leaves_source_unreviewed(opened, direct_vm, direct_bob, warp, model):
    digest = submit(opened, direct_vm, direct_bob)
    warp(60)
    model("SUPPORT", 1)
    with pytest.raises(Exception, match="citation"):
        opened.classify_source(0, address(direct_bob), digest)
    assert json.loads(opened.get_source(0, address(direct_bob)))["review"] is None
