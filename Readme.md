# 🧬 Protocol GLP-1: Computational Drug Discovery Pipeline

## 📌 Project Overview
An end-to-end bioinformatics pipeline to identify potential **GLP-1 Agonists** for Type 2 Diabetes treatment. This tool automates the extraction of bioactivity data from the ChEMBL database, cleanses chemical structures, and screens compounds based on **Lipinski's Rule of 5** and FDA-standard potency thresholds.

## 🚀 Features
- **Data Mining:** Extracts IC50/EC50 bioactivity data for Human GLP-1 Receptor (CHEMBL244).
- **Cheminformatics:** Calculates molecular descriptors (MW, LogP, H-Donors/Acceptors) using **RDKit**.
- **Data Engineering:** Cleans raw datasets and handles standardizing chemical units.
- **Interactive Dashboard:** A **Streamlit** web app to visualize the chemical space and filter candidates.

## 🛠️ Tech Stack
- **Python 3.9**
- **Bioinformatics:** RDKit
- **Data Science:** Pandas, NumPy
- **Visualization:** Plotly Express, Streamlit

## 📂 File Structure
- `process_data.py`: The extraction and cleaning engine.
- `app.py`: The dashboard application code.
- `GLP1_processed.csv`: The clean dataset ready for analysis.
- `requirements.txt`: List of dependencies.

## 📊 How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt