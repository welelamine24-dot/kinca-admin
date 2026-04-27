import streamlit as st
import imaplib
import email
from email.header import decode_header

# Configuration de l'affichage mobile
st.set_page_config(page_title="Kinca-Admin", page_icon="🔑", layout="centered")

st.title("🔑 Kinca-Admin")
st.write("Tableau de bord des licences")

# --- TES IDENTIFIANTS MIS À JOUR ---
EMAIL_USER = "Welelamine24@gmail.com"
EMAIL_PASS = "ryfnxd bxyeylydfr" 

def charger_licences():
    liste_licences = []
    try:
        # Connexion sécurisée au serveur de Google
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(EMAIL_USER, EMAIL_PASS)
        mail.select("inbox")

        # Recherche des mails envoyés par ton générateur PC
        status, messages = mail.search(None, 'SUBJECT "K-LICENCE:"')
        
        # Lecture des messages du plus récent au plus ancien
        for num in reversed(messages[0].split()):
            _, msg_data = mail.fetch(num, "(RFC822)")
            for response_part in msg_data:
                if isinstance(response_part, tuple):
                    msg = email.message_from_bytes(response_part[1])
                    
                    # Extraction du texte du mail
                    body = ""
                    if msg.is_multipart():
                        for part in msg.walk():
                            if part.get_content_type() == "text/plain":
                                body = part.get_payload(decode=True).decode()
                    else:
                        body = msg.get_payload(decode=True).decode()
                    
                    # Découpage des lignes (CLIENT:, DATE:, CLE:)
                    infos = {}
                    for line in body.strip().split('\n'):
                        if ':' in line:
                            cle, valeur = line.split(':', 1)
                            infos[cle.strip()] = valeur.strip()
                    
                    if infos:
                        liste_licences.append(infos)
        
        mail.logout()
    except Exception as e:
        st.error(f"Erreur de connexion : {e}")
    return liste_licences

# --- INTERFACE DE L'APPLICATION ---

if st.button("🔄 ACTUALISER LES DONNÉES"):
    with st.spinner("Récupération depuis le Cloud..."):
        licences = charger_licences()
        
        if not licences:
            st.info("Aucune licence trouvée dans tes mails.")
        else:
            st.success(f"{len(licences)} licence(s) détectée(s)")
            
            for lic in licences:
                # Affichage sous forme de carte pour mobile
                with st.container():
                    st.markdown(f"""
                    ---
                    **👤 ID CLIENT :** `{lic.get('CLIENT', 'Inconnu')}`  
                    **📅 DATE EXPIRATION :** `{lic.get('DATE', 'Inconnue')}`  
                    **🔑 CODE GÉNÉRÉ :** `{lic.get('CLE', 'N/A')}`
                    """)
                    # Petit bouton interactif pour chaque licence
                    st.button(f"Gérer {lic.get('CLIENT')}", key=lic.get('CLE'))

st.info("💡 Conseil : Ajoute cette page à ton écran d'accueil pour y accéder comme une vraie appli.")