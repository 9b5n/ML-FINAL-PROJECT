# Case Study 161: Complaint Topic Discovery

Unsupervised machine learning project using **TF-IDF + NMF** (`random_state=42`) to discover 6 hidden complaint themes from 800 synthetic consumer electronics complaints, deployed with a **Streamlit** web app.

## Project Files
- `generate_data.py` — Generates 800 synthetic complaints across 6 themes (`complaints.csv`).
- `notebook.ipynb` — Loads & cleans text, builds TF-IDF features, runs NMF (`k = 3..8`) with elbow plot, displays top 10 words per topic, and checks against `true_theme`.
- `train_model.py` — Trains the final TF-IDF + NMF (`k=6`) model and saves it to `model.pkl`.
- `app.py` — Streamlit app for support agents to paste a complaint and view the closest topic, top 10 keywords, and topic weight bar chart.

## How to Run
```bash
pip install -r requirements.txt
python generate_data.py
python train_model.py
streamlit run app.py
```
