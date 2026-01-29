import streamlit as st
import pandas as pd
import numpy as np

st.title("📘 Zeugnisnoten Rechner (9. Klasse)")

st.write("Trage die Fächer und Noten ein. Leere Felder werden ignoriert.")

# Leere Tabelle erstellen
data = {
    "Fach": [""] * 6,
    "Mündlich 1": [np.nan] * 6,
    "Arbeit 1": [np.nan] * 6,
    "Arbeit 2": [np.nan] * 6,
    "Mündlich 2": [np.nan] * 6,
    "Arbeit 3": [np.nan] * 6,
    "Arbeit 4": [np.nan] * 6,
    "Durchschnitt": [np.nan] * 6
}

df = pd.DataFrame(data)

edited_df = st.data_editor(
    df,
    num_rows="dynamic",
    use_container_width=True
)

def berechne_durchschnitt(zeile):
    muendlich = zeile[["Mündlich 1", "Mündlich 2"]].dropna()
    arbeiten = zeile[["Arbeit 1", "Arbeit 2", "Arbeit 3", "Arbeit 4"]].dropna()

    if len(muendlich) == 0 and len(arbeiten) == 0:
        return np.nan

    muendlich_avg = muendlich.mean() if len(muendlich) > 0 else 0
    arbeiten_avg = arbeiten.mean() if len(arbeiten) > 0 else 0

    gewicht_muendlich = 0.7 if len(muendlich) > 0 else 0
    gewicht_arbeiten = 0.3 if len(arbeiten) > 0 else 0

    # Normierung falls nur eine Kategorie vorhanden ist
    gesamtgewicht = gewicht_muendlich + gewicht_arbeiten
    durchschnitt = (
        muendlich_avg * gewicht_muendlich +
        arbeiten_avg * gewicht_arbeiten
    ) / gesamtgewicht

    return round(durchschnitt, 2)

# Durchschnitt berechnen
edited_df["Durchschnitt"] = edited_df.apply(berechne_durchschnitt, axis=1)

st.subheader("📊 Ergebnis")
st.dataframe(edited_df, use_container_width=True)
