import os

import pytest

from app import get_run_options


def test_default_port(monkeypatch):
    monkeypatch.delenv('PORT', raising=False)
    opts = get_run_options()
    assert opts['port'] == 5000


def test_env_port(monkeypatch):
    monkeypatch.setenv('PORT', '12345')
    opts = get_run_options()
    assert opts['port'] == 12345
