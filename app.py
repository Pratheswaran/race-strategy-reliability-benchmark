import json
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title='Race Strategy Reliability Benchmark', layout='wide')
st.title('Race Strategy Reliability Benchmark')
st.caption('Independent portfolio prototype · Synthetic race replay')
st.write('Would you still make the pit call if the timing feed were late?')

replay, scenarios, performance = st.tabs(['Replay', 'Strategy assumptions', 'Measured GPU benchmark'])

with replay:
    delay = st.radio('Simulated feed delay (seconds)', [0, 15], horizontal=True)
    gap_s, age_s = (32.4, 2.0) if delay == 0 else (32.9, 17.0)
    fresh = age_s <= 10
    a, b, c = st.columns(3)
    a.metric('Decision', 'WITHHOLD')
    b.metric('Timing signal', 'FRESH' if fresh else 'STALE')
    c.metric('Reading age', f'{age_s:.0f} s')
    st.write(f'Last displayed gap: **{gap_s:.1f} s** (synthetic).')
    if fresh:
        st.info('The timing passes, but the strategy changes across the traffic assumptions.')
    else:
        st.warning('The reading is older than the 10-second demo limit. Do not use it for a call.')

with scenarios:
    gains = [0.25, 0.50, 1.00]
    traffic = [0.0, 0.5, 1.5]
    grid = pd.DataFrame({f'{t:g} s traffic': [g - t for g in gains] for t in traffic},
                        index=pd.Index(gains, name='Illustrative tyre gain (s)'))
    st.dataframe(grid.round(2))
    st.caption('Positive favors pitting now. Negative favors waiting. Both options assume one stop at the same cost.')

with performance:
    path = Path(__file__).with_name('cuda_benchmark_rtx4060.json')
    if path.is_file():
        benchmark = json.loads(path.read_text(encoding='utf-8'))
        m = benchmark['summary_only_million_ms']
        st.bar_chart(pd.Series({'CPU': m['cpu'], 'GPU reuse': m['gpu_reuse'],
                               'GPU one-off': m['gpu_one_off']}, name='Milliseconds'))
        st.caption(f"Measured on {benchmark['gpu']}. One million synthetic scenarios; three outputs. Lower is faster.")
    else:
        st.warning('Copy cuda_benchmark_rtx4060.json beside app.py to show the measured results.')

st.caption('Not a live strategy tool. The timing examples are synthetic; the hardware benchmarks are measured.')