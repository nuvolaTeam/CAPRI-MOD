"""The supply code's hash in the cached market supply Hessian's key (capri_mod/coupling/hessian.py): the code's syntax
tree, so comments and docstrings do not change it and a change of the code does (the project lead, 12 December 2026)."""
from capri_mod.coupling.hessian import _code_without_docstrings


def test_comments_and_docstrings_leave_the_code_hash_unchanged_and_code_changes_it():
    documented = 'def f(x):\n    """What f does."""\n    # a comment\n    return x + 1\n'
    reworded = 'def f(x):\n    """f, said otherwise."""\n    return x + 1  # another comment\n'
    changed = 'def f(x):\n    return x + 2\n'
    assert _code_without_docstrings(documented) == _code_without_docstrings(reworded)
    assert _code_without_docstrings(documented) != _code_without_docstrings(changed)


def test_a_body_of_only_a_docstring_stays_a_valid_tree():
    assert "Pass()" in _code_without_docstrings('class C:\n    """Only a docstring."""\n')
