import streamlit as st

# Sidebar pour les informations de contact
with st.sidebar:
    st.subheader("📌 Aida bitty DIENG")
    st.subheader("🏠 Adresse")
    st.write("Dakar")
    st.subheader("📩 Email")
    st.write("bettydieng3@gmail.com")
    st.subheader("📞 Contact")
    st.write("78 469 94 00")

# En-tête principal
st.subheader("Géomaticienne")
st.markdown("""je suis une experte de la donnée spatiale capable d'acquérir et de traiter des informations complexes sur ArcMap et QGIS. Grâce à ta maîtrise du lever topographique et de la modélisation 2D/3D sur AutoCAD et SketchUp, tu transformes des mesures de terrain en outils d'aide à la décision stratégiques. Ton profil allie la précision technique de la collecte de données avec Mobil Topo à une vision globale pour l'optimisation des infrastructures..""")

st.divider()

# Section Formations
st.header("📚 Formations")
col1, col2 = st.columns(2)
with col1:
    st.write("**Diplôme de Technicien Supérieur**")
    st.caption("Suivi Technique et Gestion des Ouvrages Hydrauliques / ISEP-Thiès")
with col2:
    st.write("**Brevet de Technicien Supérieur**")
    st.caption("Géomatique / CEDT Le G15")

st.divider()

# Section Compétences (Géomatique uniquement)
st.header("🛠️ Compétences en Géomatique")
# Utilisation de colonnes pour une meilleure lisibilité des listes
col_a, col_b = st.columns(2)

with col_a:
    st.write("* ✅ Maîtrise des Outils SIG (Systèmes d'Information Géographique)")
    st.write("* ✅ Acquisition et traitement des données sur ArcMap et QGIS")
    st.write("* ✅ Étude Topographique")
    st.write("* ✅ Lever Topographique avec Station Totale")
    st.write("* ✅ Collecte de données avec Mobil Topo")

with col_b:
    st.write("* ✅ Utilisation des Outils de Travail Collaboratifs")
    st.write("* ✅ Modélisation Bâtiment 2D sur AutoCAD")
    st.write("* ✅ Modélisation Bâtiment 3D sur SketchUp")
    st.write("* ✅ Anglais Technique")

st.divider()

# Section Expériences
st.header("🏗️ Expériences")
st.markdown("""
**STAGE EN GEOMATIQUE** * | Lieu : DAKAR* *Poste : Technicien Supérieur en GEOMATIQUE *
""")

# Liste des missions
missions = [
    "Étude réseau TOPOGRAPHIQUE",
    "Dessin asiste par AUTOCAD",
    "Gestion des donnees geographie",
    "Diagnostic des ouvrages",
]

for mission in missions:
    st.write(f"▶️ {mission}")