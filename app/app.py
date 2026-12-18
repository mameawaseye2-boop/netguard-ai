import streamlit as st, pandas as pd, joblib
from pathlib import Path

st.set_page_config(page_title="NetGuard AI", page_icon="🛡️")
st.title("🛡️ NetGuard AI")
st.write("Détection d'intrusions réseau par Machine Learning (UNSW-NB15)")

bundle = joblib.load(Path(__file__).parent.parent / "results" / "meilleur_modele.joblib")
model, columns = bundle["model"], bundle["columns"]

file = st.file_uploader("Importer un fichier de flux réseau (CSV)", type="csv")
if file:
    df = pd.read_csv(file)
    df.columns = df.columns.str.lower()
    st.subheader("Aperçu")
    st.dataframe(df.head())
    X = df.drop(columns=[c for c in ["id", "attack_cat", "label"] if c in df.columns])
    cat_cols = X.select_dtypes(include="object").columns.tolist()
    X = pd.get_dummies(X, columns=cat_cols).astype(float)
    X = X.reindex(columns=columns, fill_value=0)
    pred = model.predict(X)
    df["résultat"] = ["Suspect" if p == 1 else "Normal" for p in pred]
    n_susp = int(pred.sum())
    c1, c2 = st.columns(2)
    c1.metric("Flux normaux", len(df) - n_susp)
    c2.metric("Flux suspects", n_susp)
    if n_susp > 0:
        st.error(f"⚠️ Alerte : {n_susp} flux suspects détectés")
    else:
        st.success("Aucun flux suspect détecté")
    st.subheader("Résultats")
    st.dataframe(df)