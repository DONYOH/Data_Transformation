import pandas as pd
import re

# Chargement du fichier
df = pd.read_excel("arborescence_fichier")

# Créer la colonne type_vetement
df["type_vetement"] = df["Product Type"]

# Déterminer sexeEnfant
def detect_sexe(product):
    product = str(product).lower()
    if "fille" in product:
        return "Fille"
    elif "garçon" in product or "garcon" in product:
        return "Garçon"
    elif "mixte" in product:
        return "Mixte"
    else:
        return "Inconnu"

df["sexeEnfant"] = df["Product Name"].apply(detect_sexe)

# Extraire l’âge
def extract_age(product):
    product = str(product).lower()
    age_match = re.search(r'(\d+)\s*ans', product)
    mois_match = re.search(r'(\d+)\s*mois', product)
    annee_match = re.search(r'(\d+)yo', product)

    if age_match:
        return f"{age_match.group(1)} ans"
    elif mois_match:
        return f"{mois_match.group(1)} mois"
    elif annee_match:
        return f"{annee_match.group(1)} ans"
    else:
        return "Non précisé"

df["Ages"] = df["Product Name"].apply(extract_age)

# Sauvegarde dans le répertoire courant
df.to_excel("donnees_traitees.xlsx", index=False)

print("✅ Fichier 'donnees_traitees.xlsx' sauvegardé dans le répertoire courant !")
