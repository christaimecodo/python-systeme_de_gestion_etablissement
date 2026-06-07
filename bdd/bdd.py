import sqlite3

# Connexion ou création de la base
connection = sqlite3.connect("systeme_de_gestion.db")
cursor = connection.cursor()

# ============================
#  TABLE ÉTUDIANTS
# ============================

cursor.execute("""
CREATE TABLE IF NOT EXISTS etudiants (
    ine INTEGER PRIMARY KEY,
    nom TEXT,
    prenom TEXT,
    email TEXT,
    adresse TEXT,
    ville TEXT
)
""")

# ============================
#  TABLE FORMATIONS
# ============================

cursor.execute("""
CREATE TABLE IF NOT EXISTS formations (
    code TEXT PRIMARY KEY,
    intitule TEXT,
    langue TEXT,
    niveau TEXT,
    objectif TEXT
)
""")

# ============================
#  TABLE INSCRIPTIONS
# ============================

cursor.execute("""
CREATE TABLE IF NOT EXISTS inscriptions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ine INTEGER,
    code_formation TEXT,
    date_inscription TEXT,
    FOREIGN KEY (ine) REFERENCES etudiants(ine),
    FOREIGN KEY (code_formation) REFERENCES formations(code)
)
""")

# ============================
#  TABLE ENSEIGNANTS
# ============================

cursor.execute("""
CREATE TABLE IF NOT EXISTS enseignants (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT,
    prenom TEXT,
    email TEXT
)
""")

# Sauvegarde
connection.commit()
connection.close()
