import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3

# ============================
#  THÈME ÉCOLE CLASSIQUE (TABLEAU VERT)
# ============================

BG = "#1E3D2F"          # Vert tableau
FG = "#F8F8F2"          # Craie blanche
BTN_BG = "#3A5A40"      # Vert foncé
BTN_HOVER = "#4F7A52"   # Vert clair
BORDER = "#C8A27A"      # Bois clair
ENTRY_BG = "#0F241C"    # Vert très foncé

FONT_TITLE = ("Garamond", 22, "bold")
FONT_TEXT = ("Garamond", 14)
FONT_BTN = ("Garamond", 14)

def style_button(btn):
    btn.configure(
        bg=BTN_BG, fg=FG,
        activebackground=BTN_HOVER,
        activeforeground=FG,
        font=FONT_BTN,
        relief="raised",
        bd=2,
        highlightbackground=BORDER
    )

def style_label(lbl):
    lbl.configure(bg=BG, fg=FG, font=FONT_TEXT)

def style_entry(entry):
    entry.configure(
        bg=ENTRY_BG, fg=FG,
        insertbackground=FG,
        font=FONT_TEXT,
        bd=2,
        relief="groove"
    )

# ============================
#  BASE DE DONNÉES
# ============================

bdd = "systeme_de_gestion.db"
connexion = sqlite3.connect(bdd)
cursor = connexion.cursor()

# ============================
#  MODULE : GESTION ÉTUDIANTS
# ============================

def ouvrir_gestion_etudiants():
    etu = tk.Toplevel()
    etu.title("Gestion des étudiants")
    etu.geometry("1000x700")
    etu.configure(bg=BG)

    label = tk.Label(etu, text="GESTION DES ÉTUDIANTS", font=FONT_TITLE, bg=BG, fg=FG)
    label.pack(pady=15)

    cadre_form = tk.Frame(etu, bg=BG)
    cadre_form.pack(pady=10)

    labels = ["INE :", "Nom :", "Prénom :", "Email :", "Adresse :", "Ville :"]
    entries = []

    for i, texte in enumerate(labels):
        lbl = tk.Label(cadre_form, text=texte)
        style_label(lbl)
        lbl.grid(row=i, column=0, sticky="w", pady=5)

        entry = tk.Entry(cadre_form)
        style_entry(entry)
        entry.grid(row=i, column=1, pady=5)
        entries.append(entry)

    entry_ine, entry_nom, entry_prenom, entry_email, entry_adresse, entry_ville = entries

    def enregistrer():
        ine = entry_ine.get()
        nom = entry_nom.get()
        prenom = entry_prenom.get()
        email = entry_email.get()
        adresse = entry_adresse.get()
        ville = entry_ville.get()

        if "" in [ine, nom, prenom, email, adresse, ville]:
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires.")
            return

        if "@" not in email:
            messagebox.showerror("Erreur", "Email invalide.")
            return

        cursor.execute("SELECT * FROM etudiants WHERE ine=?", (ine,))
        if cursor.fetchone():
            messagebox.showerror("Erreur", "Cet INE existe déjà.")
            return

        cursor.execute("INSERT INTO etudiants VALUES (?, ?, ?, ?, ?, ?)",
                       (ine, nom, prenom, email, adresse, ville))
        connexion.commit()
        afficher()

    def afficher():
        liste.delete(0, tk.END)
        cursor.execute("SELECT * FROM etudiants")
        for e in cursor.fetchall():
            liste.insert(tk.END, f"{e[0]} - {e[1]} {e[2]} - {e[3]} - {e[4]} - {e[5]}")

    def rechercher():
        fen = tk.Toplevel()
        fen.title("Recherche")
        fen.geometry("300x150")
        fen.configure(bg=BG)

        lbl = tk.Label(fen, text="Nom ou Email :", bg=BG, fg=FG)
        lbl.pack(pady=5)

        entry = tk.Entry(fen)
        style_entry(entry)
        entry.pack(pady=5)

        def lancer():
            texte = entry.get()
            liste.delete(0, tk.END)
            cursor.execute("SELECT * FROM etudiants WHERE nom LIKE ? OR email LIKE ?",
                           (f"%{texte}%", f"%{texte}%"))
            for e in cursor.fetchall():
                liste.insert(tk.END, f"{e[0]} - {e[1]} {e[2]} - {e[3]} - {e[4]} - {e[5]}")
            fen.destroy()

        btn = tk.Button(fen, text="Rechercher", command=lancer)
        style_button(btn)
        btn.pack(pady=10)

    def remplir(event):
        if not liste.curselection():
            return
        ligne = liste.get(liste.curselection()[0])
        parts = ligne.split(" - ")

        entry_ine.delete(0, tk.END)
        entry_ine.insert(0, parts[0])

        nom, prenom = parts[1].split(" ")
        entry_nom.delete(0, tk.END)
        entry_nom.insert(0, nom)

        entry_prenom.delete(0, tk.END)
        entry_prenom.insert(0, prenom)

        entry_email.delete(0, tk.END)
        entry_email.insert(0, parts[2])

        entry_adresse.delete(0, tk.END)
        entry_adresse.insert(0, parts[3])

        entry_ville.delete(0, tk.END)
        entry_ville.insert(0, parts[4])

    def modifier():
        ine = entry_ine.get()
        nom = entry_nom.get()
        prenom = entry_prenom.get()
        email = entry_email.get()
        adresse = entry_adresse.get()
        ville = entry_ville.get()

        cursor.execute("""
            UPDATE etudiants
            SET nom=?, prenom=?, email=?, adresse=?, ville=?
            WHERE ine=?
        """, (nom, prenom, email, adresse, ville, ine))
        connexion.commit()
        afficher()

    def supprimer():
        ine = entry_ine.get()
        cursor.execute("DELETE FROM etudiants WHERE ine=?", (ine,))
        connexion.commit()
        afficher()

    cadre_btn = tk.Frame(etu, bg=BG)
    cadre_btn.pack(pady=10)

    for txt, cmd in [
        ("Enregistrer", enregistrer),
        ("Modifier", modifier),
        ("Supprimer", supprimer),
        ("Rechercher", rechercher),
        ("Afficher tous", afficher)
    ]:
        btn = tk.Button(cadre_btn, text=txt, width=15, command=cmd)
        style_button(btn)
        btn.pack(side="left", padx=5)

    liste = tk.Listbox(etu, width=120, height=12, bg=ENTRY_BG, fg=FG, font=FONT_TEXT)
    liste.pack(pady=10)
    liste.bind("<<ListboxSelect>>", remplir)

# ============================
#  MODULE : GESTION FORMATIONS
# ============================

def ouvrir_gestion_formations():
    form = tk.Toplevel()
    form.title("Gestion des formations")
    form.geometry("1000x700")
    form.configure(bg=BG)

    label = tk.Label(form, text="GESTION DES FORMATIONS", font=FONT_TITLE, bg=BG, fg=FG)
    label.pack(pady=15)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS formations (
        code TEXT PRIMARY KEY,
        intitule TEXT,
        langue TEXT,
        niveau TEXT,
        objectif TEXT
    )
    """)
    connexion.commit()

    cadre_form = tk.Frame(form, bg=BG)
    cadre_form.pack(pady=10)

    labels = ["Code :", "Intitulé :", "Langue :", "Niveau :", "Objectif :"]
    entries = []

    for i, texte in enumerate(labels):
        lbl = tk.Label(cadre_form, text=texte)
        style_label(lbl)
        lbl.grid(row=i, column=0, sticky="w", pady=5)

        if texte == "Niveau :":
            box = ttk.Combobox(cadre_form, values=["Débutant", "Intermédiaire", "Avancé"], font=FONT_TEXT)
            box.grid(row=i, column=1, pady=5)
            entries.append(box)
        else:
            entry = tk.Entry(cadre_form)
            style_entry(entry)
            entry.grid(row=i, column=1, pady=5)
            entries.append(entry)

    entry_code, entry_intitule, entry_langue, entry_niveau, entry_objectif = entries

    def enregistrer():
        code = entry_code.get()
        intitule = entry_intitule.get()
        langue = entry_langue.get()
        niveau = entry_niveau.get()
        objectif = entry_objectif.get()

        cursor.execute("INSERT INTO formations VALUES (?, ?, ?, ?, ?)",
                       (code, intitule, langue, niveau, objectif))
        connexion.commit()
        afficher()

    def afficher():
        liste.delete(0, tk.END)
        cursor.execute("SELECT * FROM formations")
        for f in cursor.fetchall():
            liste.insert(tk.END, f"{f[0]} - {f[1]} - {f[2]} - {f[3]} - {f[4]}")

    def supprimer():
        code = entry_code.get()
        cursor.execute("DELETE FROM formations WHERE code=?", (code,))
        connexion.commit()
        afficher()

    cadre_btn = tk.Frame(form, bg=BG)
    cadre_btn.pack(pady=10)

    for txt, cmd in [
        ("Enregistrer", enregistrer),
        ("Afficher", afficher),
        ("Supprimer", supprimer)
    ]:
        btn = tk.Button(cadre_btn, text=txt, width=15, command=cmd)
        style_button(btn)
        btn.pack(side="left", padx=5)

    liste = tk.Listbox(form, width=120, height=12, bg=ENTRY_BG, fg=FG, font=FONT_TEXT)
    liste.pack(pady=10)

# ============================
#  MODULE : GESTION INSCRIPTIONS
# ============================

def ouvrir_gestion_inscriptions():
    ins = tk.Toplevel()
    ins.title("Gestion des inscriptions")
    ins.geometry("1000x700")
    ins.configure(bg=BG)

    label = tk.Label(ins, text="GESTION DES INSCRIPTIONS", font=FONT_TITLE, bg=BG, fg=FG)
    label.pack(pady=15)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS inscriptions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ine INTEGER,
        code_formation TEXT,
        date_inscription TEXT
    )
    """)
    connexion.commit()

    cadre_form = tk.Frame(ins, bg=BG)
    cadre_form.pack(pady=10)

    labels = ["INE étudiant :", "Code formation :", "Date (JJ/MM/AAAA) :"]
    entries = []

    for i, texte in enumerate(labels):
        lbl = tk.Label(cadre_form, text=texte)
        style_label(lbl)
        lbl.grid(row=i, column=0, sticky="w", pady=5)

        entry = tk.Entry(cadre_form)
        style_entry(entry)
        entry.grid(row=i, column=1, pady=5)
        entries.append(entry)

    entry_ine, entry_code, entry_date = entries

    def inscrire():
        ine = entry_ine.get()
        code = entry_code.get()
        date = entry_date.get()

        cursor.execute("INSERT INTO inscriptions (ine, code_formation, date_inscription) VALUES (?, ?, ?)",
                       (ine, code, date))
        connexion.commit()
        afficher()

    def afficher():
        liste.delete(0, tk.END)
        cursor.execute("""
        SELECT inscriptions.id, etudiants.nom, etudiants.prenom, formations.intitule, inscriptions.date_inscription
        FROM inscriptions
        JOIN etudiants ON etudiants.ine = inscriptions.ine
        JOIN formations ON formations.code = inscriptions.code_formation
        """)
        for row in cursor.fetchall():
            liste.insert(tk.END, f"{row[0]} - {row[1]} {row[2]} - {row[3]} - {row[4]}")

    def supprimer():
        if not liste.curselection():
            return
        ligne = liste.get(liste.curselection()[0])
        id_ins = ligne.split(" - ")[0]
        cursor.execute("DELETE FROM inscriptions WHERE id=?", (id_ins,))
        connexion.commit()
        afficher()

    cadre_btn = tk.Frame(ins, bg=BG)
    cadre_btn.pack(pady=10)

    for txt, cmd in [
        ("Inscrire", inscrire),
        ("Afficher", afficher),
        ("Supprimer", supprimer)
    ]:
        btn = tk.Button(cadre_btn, text=txt, width=15, command=cmd)
        style_button(btn)
        btn.pack(side="left", padx=5)

    liste = tk.Listbox(ins, width=120, height=12, bg=ENTRY_BG, fg=FG, font=FONT_TEXT)
    liste.pack(pady=10)

# ============================
#  MODULE : GESTION ENSEIGNANTS
# ============================

def ouvrir_gestion_enseignants():
    ens = tk.Toplevel()
    ens.title("Gestion des enseignants")
    ens.geometry("1000x700")
    ens.configure(bg=BG)

    label = tk.Label(ens, text="GESTION DES ENSEIGNANTS", font=FONT_TITLE, bg=BG, fg=FG)
    label.pack(pady=15)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS enseignants (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT,
        prenom TEXT,
        email TEXT
    )
    """)
    connexion.commit()

    cadre_form = tk.Frame(ens, bg=BG)
    cadre_form.pack(pady=10)

    labels = ["Nom :", "Prénom :", "Email :"]
    entries = []

    for i, texte in enumerate(labels):
        lbl = tk.Label(cadre_form, text=texte)
        style_label(lbl)
        lbl.grid(row=i, column=0, sticky="w", pady=5)

        entry = tk.Entry(cadre_form)
        style_entry(entry)
        entry.grid(row=i, column=1, pady=5)
        entries.append(entry)

    entry_nom, entry_prenom, entry_email = entries

    def enregistrer():
        cursor.execute("INSERT INTO enseignants (nom, prenom, email) VALUES (?, ?, ?)",
                       (entry_nom.get(), entry_prenom.get(), entry_email.get()))
        connexion.commit()
        afficher()

    def afficher():
        liste.delete(0, tk.END)
        cursor.execute("SELECT * FROM enseignants")
        for e in cursor.fetchall():
            liste.insert(tk.END, f"{e[0]} - {e[1]} {e[2]} - {e[3]}")

    def supprimer():
        if not liste.curselection():
            return
        ligne = liste.get(liste.curselection()[0])
        id_ens = ligne.split(" - ")[0]
        cursor.execute("DELETE FROM enseignants WHERE id=?", (id_ens,))
        connexion.commit()
        afficher()

    cadre_btn = tk.Frame(ens, bg=BG)
    cadre_btn.pack(pady=10)

    for txt, cmd in [
        ("Enregistrer", enregistrer),
        ("Afficher", afficher),
        ("Supprimer", supprimer)
    ]:
        btn = tk.Button(cadre_btn, text=txt, width=15, command=cmd)
        style_button(btn)
        btn.pack(side="left", padx=5)

    liste = tk.Listbox(ens, width=120, height=12, bg=ENTRY_BG, fg=FG, font=FONT_TEXT)
    liste.pack(pady=10)

# ============================
#  FENÊTRE PRINCIPALE
# ============================

fenetre = tk.Tk()
fenetre.title("Système de gestion d'un établissement")
fenetre.configure(bg=BG)

# 👉 Plein écran
fenetre.attributes("-fullscreen", True)

# 👉 Touche Échap pour quitter le plein écran
fenetre.bind("<Escape>", lambda e: fenetre.attributes("-fullscreen", False))

label_titre = tk.Label(fenetre, text="SYSTÈME DE GESTION", font=FONT_TITLE, bg=BG, fg=FG)
label_titre.pack(pady=40)

for txt, cmd in [
    ("Gestion des étudiants", ouvrir_gestion_etudiants),
    ("Gestion des formations", ouvrir_gestion_formations),
    ("Gestion des inscriptions", ouvrir_gestion_inscriptions),
    ("Gestion des enseignants", ouvrir_gestion_enseignants)
]:
    btn = tk.Button(fenetre, text=txt, width=30, command=cmd)
    style_button(btn)
    btn.pack(pady=15)

fenetre.mainloop()
