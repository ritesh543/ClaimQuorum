# ClaimQuorum — Multi-Source Evidence Verdicts

A GenLayer Intelligent Contract that independently classifies cited evidence from invited witnesses and records supported, refuted, disputed, or inconclusive claims.

## Test locally

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

The first Direct Mode run downloads the pinned GenVM v0.2.16 SDK. Tests use controlled model outputs to exercise state transitions and validator agreement.

## Deploy to StudioNet

Open GenLayer Studio and select StudioNet. Upload `contracts/claim_quorum.py`, select full consensus and deploy with zero constructor arguments. Confirm the finalized constructor succeeded before using the new address.

[GenLayer Studio](https://studio.genlayer.com/contracts)

[Contract interface](docs/INTERFACE.md) · [Worked example](examples/WALKTHROUGH.md) · [Verification](verification/TEST_REPORT.md)
