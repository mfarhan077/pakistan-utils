"""Exercise the installed module entry point with the README's example values."""

import json
import subprocess
import sys

import pytest


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "pakistan_utils", *args],
        capture_output=True,
        text=True,
    )


@pytest.mark.parametrize(
    "command, value, field, expected",
    [
        ("cnic", "3520212345671", "formatted", "35202-1234567-1"),
        ("mobile", "+92 300 1234567", "local", "0300-1234567"),
        ("iban", "PK36 SCBL 0000 0011 2345 6702", "bank_code", "SCBL"),
    ],
)
def test_valid_input(command, value, field, expected):
    result = run_cli(command, value)
    assert result.returncode == 0, result.stderr
    assert result.stderr == ""
    data = json.loads(result.stdout)
    assert data["valid"] is True
    assert data[field] == expected


@pytest.mark.parametrize("command", ["cnic", "mobile", "iban"])
def test_invalid_input_is_not_echoed(command):
    result = run_cli(command, "not-a-valid-value")
    assert result.returncode == 1
    assert result.stderr == ""
    assert json.loads(result.stdout) == {"valid": False}


def test_missing_value_is_a_usage_error():
    result = run_cli("cnic")
    assert result.returncode == 2
    assert "usage:" in result.stderr
