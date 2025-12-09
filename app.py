import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Configuration de la page
st.set_page_config(page_title="Notation Candidat", page_icon="📝")

# Titre de l'application
st.title("📝 Notation de Pattern prototype")

# Fichier de sauvegarde
FILE_PATH = "votes.csv"

# Fonction pour charger les données
def load_data():
    if os.path.exists(FILE_PATH):
        return pd.read_csv(FILE_PATH)
    else:
        return pd.DataFrame(columns=["Date", "Note", "Evaluateur"])

# Fonction pour sauvegarder les données
def save_data(note, evaluateur):
    df = load_data()
    new_data = pd.DataFrame({
        "Date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Note": [note],
        "Evaluateur": [evaluateur]
    })
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(FILE_PATH, index=False)
    return df

# Formulaire de saisie
with st.form("vote_form"):
    st.subheader("Saisir une note")
    
    evaluateur = st.text_input("Votre Nom (Evaluateur)")
    
    note = st.slider("Note", min_value=0, max_value=10, value=5)
    
    submitted = st.form_submit_button("Enregistrer la note")
    
    if submitted:
        if not evaluateur:
            st.error("Veuillez remplir votre nom (Evaluateur).")
        else:
            save_data(note, evaluateur)
            st.success(f"Note de {note}/10 enregistrée !")

# Affichage des résultats (Optionnel)
st.divider()
st.subheader("Historique des notes")

if os.path.exists(FILE_PATH):
    df = pd.read_csv(FILE_PATH)
    
    # Calcul de la moyenne
    if not df.empty:
        average_score = df["Note"].mean()
        st.metric(label="Moyenne des notes", value=f"{average_score:.2f}/10")
    
    # Afficher les dernières notes en premier (Date et Note uniquement)
    st.dataframe(df[["Date", "Note"]].sort_values(by="Date", ascending=False), use_container_width=True)
else:
    st.info("Aucune note enregistrée pour le moment.")

# Instructions pour le réseau
# with st.sidebar:
#     st.header("ℹ️ Info Réseau")
#     st.markdown("""
#     Pour que d'autres personnes puissent utiliser cette application sur le même réseau :
    
#     1. Lancer l'application avec :
#     ```bash
#     streamlit run app.py --server.address 0.0.0.0
#     ```
#     2. Partager votre adresse IP locale (ex: `192.168.1.x:8501`)
#     """)
