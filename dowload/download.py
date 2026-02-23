import requests
from database.db_manager import mettre_a_jour_statut

def telecharger_fichier(id_fichier, url, nom_fichier):
    try:
        mettre_a_jour_statut(id_fichier, 'en cours')
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            with open(nom_fichier, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        mettre_a_jour_statut(id_fichier, 'terminé')
    except Exception as e:
        mettre_a_jour_statut(id_fichier, 'erreur')
        print(f"Erreur téléchargement: {e}")
