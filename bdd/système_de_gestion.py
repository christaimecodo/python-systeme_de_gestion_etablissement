import sqlite3

# Connexion à la base
bdd = "systeme_de_gestion.db"
connexion = sqlite3.connect(bdd)
cursor = connexion.cursor()

# ============================================================
#  MODULE 1 : GESTION DES ÉTUDIANTS
# ============================================================

def ajouter_etudiant():
    print("\n=== AJOUTER UN ÉTUDIANT ===")
    ine = input("INE : ")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    email = input("Email : ")
    adresse = input("Adresse : ")
    ville = input("Ville : ")

    if "" in [ine, nom, prenom, email, adresse, ville]:
        print("Erreur : Tous les champs sont obligatoires.")
        return

    if "@" not in email or "." not in email:
        print("Erreur : Email invalide.")
        return

    cursor.execute("SELECT * FROM etudiants WHERE ine=?", (ine,))
    if cursor.fetchone():
        print("Erreur : Cet INE existe déjà.")
        return

    cursor.execute("INSERT INTO etudiants VALUES (?, ?, ?, ?, ?, ?)",
                   (ine, nom, prenom, email, adresse, ville))
    connexion.commit()
    print("Étudiant ajouté avec succès !")


def afficher_etudiants():
    print("\n=== LISTE DES ÉTUDIANTS ===")
    cursor.execute("SELECT * FROM etudiants")
    rows = cursor.fetchall()
    if not rows:
        print("Aucun étudiant trouvé.")
        return
    for e in rows:
        print(f"INE: {e[0]} | Nom: {e[1]} | Prénom: {e[2]} | Email: {e[3]} | Adresse: {e[4]} | Ville: {e[5]}")


def modifier_etudiant():
    print("\n=== MODIFIER UN ÉTUDIANT ===")
    ine = input("INE de l'étudiant : ")

    cursor.execute("SELECT * FROM etudiants WHERE ine=?", (ine,))
    e = cursor.fetchone()
    if not e:
        print("Étudiant non trouvé.")
        return

    print(f"Actuel : Nom={e[1]}, Prénom={e[2]}, Email={e[3]}, Adresse={e[4]}, Ville={e[5]}")

    nom = input("Nouveau nom : ")
    prenom = input("Nouveau prénom : ")
    email = input("Nouvel email : ")
    adresse = input("Nouvelle adresse : ")
    ville = input("Nouvelle ville : ")

    if "" in [nom, prenom, email, adresse, ville]:
        print("Erreur : Tous les champs sont obligatoires.")
        return

    cursor.execute("""
        UPDATE etudiants
        SET nom=?, prenom=?, email=?, adresse=?, ville=?
        WHERE ine=?
    """, (nom, prenom, email, adresse, ville, ine))
    connexion.commit()
    print("Étudiant modifié avec succès !")


def supprimer_etudiant():
    print("\n=== SUPPRIMER UN ÉTUDIANT ===")
    ine = input("INE : ")

    cursor.execute("SELECT * FROM etudiants WHERE ine=?", (ine,))
    if not cursor.fetchone():
        print("Étudiant non trouvé.")
        return

    confirm = input("Confirmer la suppression (oui/non) : ")
    if confirm.lower() == "oui":
        cursor.execute("DELETE FROM etudiants WHERE ine=?", (ine,))
        connexion.commit()
        print("Étudiant supprimé.")
    else:
        print("Suppression annulée.")


def rechercher_etudiant():
    print("\n=== RECHERCHER UN ÉTUDIANT ===")
    recherche = input("Nom ou email : ")

    cursor.execute("SELECT * FROM etudiants WHERE nom LIKE ? OR email LIKE ?",
                   (f"%{recherche}%", f"%{recherche}%"))
    rows = cursor.fetchall()

    if not rows:
        print("Aucun étudiant trouvé.")
        return

    for e in rows:
        print(f"INE: {e[0]} | Nom: {e[1]} | Prénom: {e[2]} | Email: {e[3]} | Adresse: {e[4]} | Ville: {e[5]}")

# ============================================================
#  MODULE 2 : GESTION DES FORMATIONS
# ============================================================

def ajouter_formation():
    print("\n=== AJOUTER UNE FORMATION ===")
    code = input("Code : ")
    intitule = input("Intitulé : ")
    langue = input("Langue : ")
    niveau = input("Niveau (Débutant/Intermédiaire/Avancé) : ")
    objectif = input("Objectif : ")

    if "" in [code, intitule, langue, niveau, objectif]:
        print("Erreur : Tous les champs sont obligatoires.")
        return

    cursor.execute("SELECT * FROM formations WHERE code=?", (code,))
    if cursor.fetchone():
        print("Erreur : Ce code existe déjà.")
        return

    cursor.execute("INSERT INTO formations VALUES (?, ?, ?, ?, ?)",
                   (code, intitule, langue, niveau, objectif))
    connexion.commit()
    print("Formation ajoutée avec succès !")


def afficher_formations():
    print("\n=== LISTE DES FORMATIONS ===")
    cursor.execute("SELECT * FROM formations")
    rows = cursor.fetchall()
    if not rows:
        print("Aucune formation trouvée.")
        return
    for f in rows:
        print(f"Code: {f[0]} | Intitulé: {f[1]} | Langue: {f[2]} | Niveau: {f[3]} | Objectif: {f[4]}")


def modifier_formation():
    print("\n=== MODIFIER UNE FORMATION ===")
    code = input("Code de la formation : ")

    cursor.execute("SELECT * FROM formations WHERE code=?", (code,))
    f = cursor.fetchone()
    if not f:
        print("Formation non trouvée.")
        return

    print(f"Actuel : Intitulé={f[1]}, Langue={f[2]}, Niveau={f[3]}, Objectif={f[4]}")

    intitule = input("Nouvel intitulé : ")
    langue = input("Nouvelle langue : ")
    niveau = input("Nouveau niveau : ")
    objectif = input("Nouvel objectif : ")

    if "" in [intitule, langue, niveau, objectif]:
        print("Erreur : Tous les champs sont obligatoires.")
        return

    cursor.execute("""
        UPDATE formations
        SET intitule=?, langue=?, niveau=?, objectif=?
        WHERE code=?
    """, (intitule, langue, niveau, objectif, code))
    connexion.commit()
    print("Formation modifiée avec succès !")


def supprimer_formation():
    print("\n=== SUPPRIMER UNE FORMATION ===")
    code = input("Code : ")

    cursor.execute("SELECT * FROM formations WHERE code=?", (code,))
    if not cursor.fetchone():
        print("Formation non trouvée.")
        return

    confirm = input("Confirmer la suppression (oui/non) : ")
    if confirm.lower() == "oui":
        cursor.execute("DELETE FROM formations WHERE code=?", (code,))
        connexion.commit()
        print("Formation supprimée.")
    else:
        print("Suppression annulée.")


def rechercher_formation():
    print("\n=== RECHERCHER UNE FORMATION ===")
    recherche = input("Code ou intitulé : ")

    cursor.execute("SELECT * FROM formations WHERE code LIKE ? OR intitule LIKE ?",
                   (f"%{recherche}%", f"%{recherche}%"))
    rows = cursor.fetchall()

    if not rows:
        print("Aucune formation trouvée.")
        return

    for f in rows:
        print(f"Code: {f[0]} | Intitulé: {f[1]} | Langue: {f[2]} | Niveau: {f[3]} | Objectif: {f[4]}")

# ============================================================
#  MODULE 3 : GESTION DES INSCRIPTIONS
# ============================================================

def inscrire_etudiant():
    print("\n=== INSCRIRE UN ÉTUDIANT ===")
    ine = input("INE : ")
    code = input("Code formation : ")
    date = input("Date d'inscription (JJ/MM/AAAA) : ")

    cursor.execute("SELECT * FROM etudiants WHERE ine=?", (ine,))
    if not cursor.fetchone():
        print("Étudiant introuvable.")
        return

    cursor.execute("SELECT * FROM formations WHERE code=?", (code,))
    if not cursor.fetchone():
        print("Formation introuvable.")
        return

    cursor.execute("INSERT INTO inscriptions (ine, code_formation, date_inscription) VALUES (?, ?, ?)",
                   (ine, code, date))
    connexion.commit()
    print("Inscription enregistrée !")


def desinscrire_etudiant():
    print("\n=== DÉSINSCRIRE UN ÉTUDIANT ===")
    ine = input("INE : ")
    code = input("Code formation : ")

    cursor.execute("DELETE FROM inscriptions WHERE ine=? AND code_formation=?", (ine, code))
    connexion.commit()
    print("Désinscription effectuée.")


def afficher_formations_etudiant():
    print("\n=== FORMATIONS D'UN ÉTUDIANT ===")
    ine = input("INE : ")

    cursor.execute("""
        SELECT formations.code, formations.intitule
        FROM inscriptions
        JOIN formations ON formations.code = inscriptions.code_formation
        WHERE inscriptions.ine=?
    """, (ine,))
    rows = cursor.fetchall()

    if not rows:
        print("Aucune formation trouvée pour cet étudiant.")
        return

    for f in rows:
        print(f"Code: {f[0]} | Intitulé: {f[1]}")


def afficher_etudiants_formation():
    print("\n=== ÉTUDIANTS INSCRITS À UNE FORMATION ===")
    code = input("Code formation : ")

    cursor.execute("""
        SELECT etudiants.ine, etudiants.nom, etudiants.prenom
        FROM inscriptions
        JOIN etudiants ON etudiants.ine = inscriptions.ine
        WHERE inscriptions.code_formation=?
    """, (code,))
    rows = cursor.fetchall()

    if not rows:
        print("Aucun étudiant inscrit à cette formation.")
        return

    for e in rows:
        print(f"INE: {e[0]} | Nom: {e[1]} | Prénom: {e[2]}")

# ============================================================
#  MODULE 4 : GESTION DES ENSEIGNANTS (MINIMAL)
# ============================================================

def ajouter_enseignant():
    print("\n=== MODULE NON EXIGÉ PAR LE PDF ===")


def afficher_enseignants():
    print("\n=== MODULE NON EXIGÉ PAR LE PDF ===")

# ============================================================
#  SOUS-MENUS
# ============================================================

def menu_etudiants():
    while True:
        print("\n=== GESTION DES ÉTUDIANTS ===")
        print("1. Ajouter")
        print("2. Afficher")
        print("3. Modifier")
        print("4. Supprimer")
        print("5. Rechercher")
        print("6. Retour")

        choix = input("Choix : ")

        if choix == "1": ajouter_etudiant()
        elif choix == "2": afficher_etudiants()
        elif choix == "3": modifier_etudiant()
        elif choix == "4": supprimer_etudiant()
        elif choix == "5": rechercher_etudiant()
        elif choix == "6": break
        else: print("Choix invalide.")


def menu_formations():
    while True:
        print("\n=== GESTION DES FORMATIONS ===")
        print("1. Ajouter")
        print("2. Afficher")
        print("3. Modifier")
        print("4. Supprimer")
        print("5. Rechercher")
        print("6. Retour")

        choix = input("Choix : ")

        if choix == "1": ajouter_formation()
        elif choix == "2": afficher_formations()
        elif choix == "3": modifier_formation()
        elif choix == "4": supprimer_formation()
        elif choix == "5": rechercher_formation()
        elif choix == "6": break
        else: print("Choix invalide.")


def menu_inscriptions():
    while True:
        print("\n=== GESTION DES INSCRIPTIONS ===")
        print("1. Inscrire un étudiant")
        print("2. Désinscrire un étudiant")
        print("3. Formations d’un étudiant")
        print("4. Étudiants d’une formation")
        print("5. Retour")

        choix = input("Choix : ")

        if choix == "1": inscrire_etudiant()
        elif choix == "2": desinscrire_etudiant()
        elif choix == "3": afficher_formations_etudiant()
        elif choix == "4": afficher_etudiants_formation()
        elif choix == "5": break
        else: print("Choix invalide.")


def menu_enseignants():
    while True:
        print("\n=== GESTION DES ENSEIGNANTS ===")
        print("1. Ajouter (optionnel)")
        print("2. Afficher (optionnel)")
        print("3. Retour")

        choix = input("Choix : ")

        if choix == "1": ajouter_enseignant()
        elif choix == "2": afficher_enseignants()
        elif choix == "3": break
        else: print("Choix invalide.")

# ============================================================
#  MENU PRINCIPAL
# ============================================================

def menu_principal():
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Gestion des étudiants")
        print("2. Gestion des formations")
        print("3. Gestion des inscriptions")
        print("4. Gestion des enseignants")
        print("5. Quitter")

        choix = input("Choix : ")

        if choix == "1": menu_etudiants()
        elif choix == "2": menu_formations()
        elif choix == "3": menu_inscriptions()
        elif choix == "4": menu_enseignants()
        elif choix == "5":
            print("Au revoir.")
            break
        else:
            print("Choix invalide.")

# Lancement
menu_principal()
connexion.close()
