# app.py
# Assistant Revente Vinted — version stable Streamlit Cloud

import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from urllib.parse import quote_plus

# ----------------------------------------------------------
# CONFIGURATION D'ACCÈS PAYANT
# ----------------------------------------------------------
PRICE_TEXT = "25,99 €/mois"
AUTHORIZED_CODES = {"azertylolo123@"}  # code d'accès réservé
PAYPAL_LINK = "https://www.paypal.com/paypalme/VOTRECOMPTE/25.99"

st.set_page_config(page_title="Assistant Revente Vinted", layout="wide")

st.title("Assistant Revente Vinted - Accès réservé 🔐")

st.markdown(
    f"""
### 💶 Abonnement : {PRICE_TEXT}
Après paiement, tu reçois un **code d'accès**.
Utilise-le ci-dessous pour ouvrir l'application.

👉 [Payer maintenant via PayPal]({PAYPAL_LINK})
"""
)

code_input = st.text_input("Entre ton code d'accès :", type="password")

if code_input not in AUTHORIZED_CODES:
    st.warning("⛔ Accès refusé. Entre un code valide après paiement.")
    st.stop()

st.success("✅ Accès autorisé ! Bienvenue dans l'assistant Vinted ✨")

# ----------------------------------------------------------
# FONCTIONS
# ----------------------------------------------------------
def search_vinted(query, max_pages=2):
    """Scraper basique de Vinted.fr"""
    results = []
    headers = {"User-Agent": "Mozilla/5.0"}
    encoded_query = quote_plus(query)

    for page in range(1, max_pages + 1):
        url = f"https://www.vinted.fr/catalog?search_text={encoded_query}&page={page}"
        try:
            resp = requests.get(url, headers=headers, timeout=10)
            if resp.status_code != 200:
                continue
        except Exception:
            continue

        soup = BeautifulSoup(resp.text, "html.parser")
        items = soup.select(".feed-grid__item")
        for item in items:
            title_tag = item.select_one(".feed-grid__item-title")
