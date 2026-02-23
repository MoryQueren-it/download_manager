import os
import sqlite3
import sys

def get_db_path():
    if getattr(sys, 'frozen', False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    db_folder = os.path.join(base_path, "database")
    os.makedirs(db_folder, exist_ok=True)

    return os.path.join(db_folder, "idm_db.db")


DB_PATH = get_db_path()


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fichiers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chemin TEXT NOT NULL,
        nom TEXT NOT NULL,
        type_fichier TEXT,
        taille INTEGER,
        date_ajout TEXT,
        statut TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

def ajouter_fichier(url, nom, type_fichier, taille, date_ajout):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO fichiers (chemin, nom, type_fichier, taille, date_ajout, statut)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (url, nom, type_fichier, taille, date_ajout, "TERMINÉ"))

    conn.commit()
    last_id = cursor.lastrowid
    conn.close()
    return last_id


def mettre_a_jour_statut(id_fichier, statut):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("UPDATE fichiers SET statut = ? WHERE id = ?", (statut, id_fichier))

    conn.commit()
    conn.close()


def recuperer_tous_fichiers():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, chemin, nom, type_fichier, statut
        FROM fichiers
    """)

    result = cursor.fetchall()
    conn.close()
    return result


def mettre_a_jour_fichier(id_fichier, taille, date_ajout, statut):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE fichiers
        SET taille = ?, date_ajout = ?, statut = ?
        WHERE id = ?
    """, (taille, date_ajout, statut, id_fichier))

    conn.commit()
    conn.close()


def supprimer_download(id_fichier):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM fichiers WHERE id = ?", (id_fichier,))

    conn.commit()
    conn.close()
