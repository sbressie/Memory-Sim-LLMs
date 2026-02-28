import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from datetime import datetime

# --- Page Config ---
st.set_page_config(page_title="LLM Memory Comparison Tool", layout="wide")

st.title("🚀 LLM Memory Bottleneck Simulator")
st.markdown("Compare hardware or model configurations to see where the 'Memory Wall' hits.")

# --- Sidebar Inputs ---
with st.sidebar:
    st.header("Global Settings")
    max_context = st.number_input("Max Context Tokens", value=1000000, step=100000)
    pim_efficiency = st.slider("PIM Efficiency Offset", 0.0, 1.0, 0.4)
    st.divider()

    # Config A
    st.subheader("Config A (Baseline)")
    size_a = st.number_input("Model A Size (B)", value=400.0)
    bw_a = st.number_input("Bandwidth A (TB/s)", value=1.5)
    st.divider()

    # Config B
    st.subheader("Config B (Comparison)")
    size_b = st.number_input("Model B Size (B)", value=70.0)
    bw_b = st.number_input("Bandwidth B (TB/s)", value=2.0)

def simulate(size, context, bw, eff):
    context_sizes = np.linspace(1000, context, 25)
    weight_size_gb = (size * 4) / 8
    data = []
    for ctx in context_sizes:
        kv_cache_gb = (ctx / 1000) * 0.0025
        t_lat = ((weight_size_gb + kv_cache_gb) / (bw * 1024)) * 1000
        p_lat = ((weight_size_gb + (kv_cache_gb * (1 - eff))) / (bw * 1024)) * 1000
        data.append({"ctx": int(ctx/1000), "trad": t_lat, "pim": p_lat})
    return pd.DataFrame(data)

df_a = simulate(size_a, max_context, bw_a, pim_efficiency)
df_b = simulate(size_b, max_context, bw_b, pim_efficiency)

# --- Visualization (The "Cloud Safe" way) ---
fig, ax = plt.subplots(figsize=(10, 5))
plt.style.use('dark_background')
fig.patch.set_facecolor('#0e1117')
ax.set_facecolor('#0e1117')

ax.plot(df_a["ctx"], df_a["trad"], label=f'A ({size_a}B) - Trad', color='#ff4b4b', ls='--')
ax.plot(df_a["ctx"], df_a["pim"], label=f'A ({size_a}B) - PIM', color='#ff4b4b', lw=2)
ax.plot(df_b["ctx"], df_b["trad"], label=f'B ({size_b}B) - Trad', color='#00f2ff', ls='--')
ax.plot(df_b["ctx"], df_b["pim"], label=f'B ({size_b}B) - PIM', color='#00f2ff', lw=2)

ax.set_title("Latency Comparison")
ax.set_xlabel("Context (k tokens)")
ax.set_ylabel("Latency (ms)")
ax.legend()

# CRITICAL: Use st.pyplot instead of plt.show()
st.pyplot(fig)

# --- Data Export ---
csv_data = pd.concat([df_a, df_b], axis=1).to_csv(index=False).encode('utf-8')
st.download_button("📥 Download Data", csv_data, "results.csv", "text/csv")
