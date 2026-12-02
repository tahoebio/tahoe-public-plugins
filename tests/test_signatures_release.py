"""One panel release across the snapshot, the skill text and the eval cases.

The skill names the validated score source by the panel release:
``validated_v03`` for ``tahoe-signatures/v03``. A release change that reaches
only some of these files would leave the skill, its worked examples and its
eval criteria describing different releases. Nothing else reads these labels,
so this is their only check.
"""

from __future__ import annotations

import re

import pytest

from scripts import common
from scripts import tool_examples as examples

ROOT = common.REPO_ROOT
EVAL_CASES_REL = "evals/tara/signatures.md"
#: The two spellings a panel release takes in shipped text.
RELEASE_ID = re.compile(r"tahoe-signatures/(v\d+)")
SCORE_SOURCE = re.compile(r"validated_(v\d+)")
#: The skill file that says nothing about the panel.
NAMES_NO_RELEASE = frozenset({f"{common.SKILL_DIR_REL}/references/sql-guidance.md"})
CHECKED = (*common.SKILL_FILES, EVAL_CASES_REL)


def _snapshot_version() -> str:
    """The version part of the snapshot's panel release, such as ``v03``."""
    release = common.load_json(ROOT / examples.CONTRACT_REL)["signatures"]["release"]
    match = RELEASE_ID.fullmatch(release)
    if match is None:
        # A broken snapshot is a setup failure, not a failed expectation.
        raise RuntimeError(f"unexpected panel release in the snapshot: {release!r}")
    return match.group(1)


@pytest.mark.parametrize("rel", CHECKED)
def test_text_names_the_snapshot_release_and_no_other(rel):
    text = (ROOT / rel).read_text(encoding="utf-8")
    # Both spellings are required where the panel is described, so a file that
    # stopped naming the release cannot pass on an empty match.
    expected = set() if rel in NAMES_NO_RELEASE else {_snapshot_version()}
    assert set(RELEASE_ID.findall(text)) == expected, rel
    assert set(SCORE_SOURCE.findall(text)) == expected, rel
