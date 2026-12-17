# Race Strategy Reliability Benchmark

A Streamlit portfolio prototype that shows why a race-strategy tool might
withhold a call: the timing signal is stale, or the strategy changes across
plausible traffic assumptions.

The public replay uses synthetic timing values. The separate local research
notebooks used historical Bahrain and Saudi Arabia timing, which is not bundled.
The GPU chart shows measured results from an RTX 4060 Laptop GPU on one million
synthetic scenarios. No GPU is needed to run the app.

## Run locally

    python -m pip install -r requirements.txt
    python -m streamlit run app.py

This is not a live strategy tool. The computer-vision pilot is not included
in this release.