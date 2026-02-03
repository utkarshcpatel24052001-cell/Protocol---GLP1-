# ==========================================
# EPISODE 3: THE DASHBOARD (app.py)
# ==========================================
import streamlit as st
import pandas as pd
import plotly.express as px

# 1. SETUP
st.set_page_config(page_title="GLP-1 Analytics", layout="wide")
st.title("🧬 Protocol GLP-1: Drug Discovery Dashboard")
st.markdown("Automated bioactivity screening for **GLP-1 Agonists**.")

# 2. LOAD DATA (From your Desktop)
@st.cache_data
def load_data():
    # Make sure this matches the file you just created
    return pd.read_csv('GLP1_processed.csv')

try:
    df = load_data()
except:
    st.error("ERROR: Could not find 'GLP1_processed.csv' on Desktop.")
    st.stop()

# 3. SIDEBAR FILTERS
st.sidebar.header("Filter Candidates")
potency_threshold = st.sidebar.slider("Maximum IC50 (nM)", 0, 10000, 1000)

# Filter the dataframe
filtered_df = df[df['standard_value'] <= potency_threshold]

# 4. KEY METRICS
col1, col2, col3 = st.columns(3)
col1.metric("Total Candidates", len(filtered_df))
col2.metric("Active Compounds", len(filtered_df[filtered_df['Bioactivity'] == 'Active']))
col3.metric("Avg Mol Weight", f"{filtered_df['MW'].mean():.2f} Da")

# 5. CHARTS
st.subheader("Chemical Space Analysis")
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    # Lipinski Plot: MW vs LogP
    fig = px.scatter(filtered_df, x="MW", y="LogP", color="Bioactivity", 
                     hover_data=['molecule_chembl_id'], title="Lipinski Rule (MW vs LogP)")
    fig.add_hline(y=5, line_dash="dash", line_color="red")
    fig.add_vline(x=500, line_dash="dash", line_color="red")
    st.plotly_chart(fig, use_container_width=True)

with chart_col2:
    # Potency Histogram
    fig2 = px.histogram(filtered_df, x="standard_value", nbins=50, 
                        title="Potency Distribution (IC50)", color="Bioactivity")
    st.plotly_chart(fig2, use_container_width=True)

# 6. DATA TABLE
st.subheader("Filtered Database")
st.dataframe(filtered_df[['molecule_chembl_id', 'canonical_smiles', 'standard_value', 'Bioactivity', 'MW', 'LogP']])