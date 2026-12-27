"""Loads the module by name, which MergeGuard cannot see. It shows what a missed failure looks like."""

import importlib


def test_shout_keeps_spaces():
    assert importlib.import_module("calc.text").shout("a b") == "A B!"
