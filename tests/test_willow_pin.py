"""willow_pin's hold on what an add-on reaches: a copy of the pinned files
alone, as a bundle carries, runs only if a sibling an add-on loads by path
is pinned too."""

import willow_pin


def test_no_pinned_add_on_reaches_one_the_pin_doesn_t_name():
    root, doc = willow_pin.source(), willow_pin.load()
    tracked = willow_pin.git(root, "ls-tree", "-r", "--name-only", doc["commit"]).stdout.split()  # fmt: skip
    assert willow_pin.reached(root, doc["commit"], list(doc["files"]), tracked) == []
