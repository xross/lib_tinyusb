# Copyright 2026 XMOS LIMITED.
# This Software is subject to the terms of the XMOS Public Licence: Version 1.

import pytest
from pathlib import Path
from shutil import which

# Pyxsim relies on XTC tools.
pytestmark = pytest.mark.skipif(
    which("xcc") is None,
    reason="Test requires XTC tools",
)

def test_template_pass(level, capfd):
    import Pyxsim
    from Pyxsim import testers

    # Might want to pytest.skip if level == "smoke"

    binary = Path(__file__).parent / "test_template_pass" / "bin" / "test_template_pass.xe"

    expect_file = Path(__file__).parent / "test_template_pass" / "pass.expect"

    tester = testers.ComparisonTester(open(expect_file), regexp=True)

    max_cycles = 15000000

    simargs = [
        "--max-cycles",
        str(max_cycles),
    ]

    result = Pyxsim.run_on_simulator(
        binary,
        cmake=True,
        simargs=simargs,
        tester=tester,
        capfd=capfd,
        clean_before_build=False)
