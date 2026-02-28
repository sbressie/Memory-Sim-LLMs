# 🚀 LLM Memory Bottleneck Simulator v2.0

An interactive Streamlit application designed to simulate and visualize the "Memory Wall" in Large Language Model (LLM) inference. This tool compares traditional GPU memory architectures against next-generation **PIM (Process-in-Memory)** and **CXL** solutions.



## 🌟 Features
- **Comparison Mode:** Side-by-side analysis of two distinct configurations (e.g., HBM3 vs. HBM4 or 70B vs. 400B models).
- **Advanced Hardware Modeling:** Adjust Bandwidth (TB/s), Model Size (Billions), and PIM Efficiency.
- **Real-time Visualization:** Dynamic latency curves that update instantly as parameters change.
- **Cloud-Ready:** Optimized for deployment on Streamlit Community Cloud, Azure, or AWS.
- **Data Export:** Generate and download comprehensive CSV reports of the simulation results.

## 🛠️ Technical Logic
The simulator calculates the per-token latency based on the data movement required for a single inference step:
- **Weights:** Assumes 4-bit quantization ($$Size \times 0.5 \text{ bytes}$$).
- **KV Cache:** Scaled linearly with context window ($$\sim 0.0025 \text{ GB per 1k tokens}$$).
- **PIM Optimization:** Reduces the effective data movement of the KV Cache by the specified efficiency factor.
