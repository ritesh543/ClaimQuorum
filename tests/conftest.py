from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys

import pytest


START = 1_800_000_000

sdk_cache = os.environ.get("GENLAYER_TEST_SDK_CACHE")
if sdk_cache:
    from gltest.direct import sdk_loader
    sdk_loader.CACHE_DIR = Path(sdk_cache)


def address(value):
    return "0x" + value.hex() if isinstance(value, bytes) else value.as_hex.lower()


@pytest.fixture
def warp(direct_vm):
    def move(seconds):
        direct_vm.warp(datetime.fromtimestamp(START + seconds, timezone.utc).isoformat())
    move(0)
    return move


@pytest.fixture
def contract(direct_deploy, direct_vm, warp):
    direct_vm.check_pickling = True
    # Direct Mode reuses the Python process for fresh simulated deployments.
    runtime = sys.modules.get("genlayer.gl.genvm_contracts")
    if runtime is not None:
        runtime.__known_contract__ = None
    return direct_deploy("contracts/claim_quorum.py", sdk_version="v0.2.16")


@pytest.fixture
def model(direct_vm):
    def mock(verdict, line=-1):
        direct_vm.clear_mocks()
        direct_vm.mock_llm(r"(?s).*_REVIEW.*", json.dumps({"verdict": verdict, "line": line}))
    return mock
