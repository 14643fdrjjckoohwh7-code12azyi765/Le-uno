#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Apprendre Python : leçons, exercices et corrections.

Lancer :  python apprendre_python.py
Aucune installation nécessaire (Python 3.8+ avec Tkinter).

Pour ajouter une leçon, ajoute simplement un dictionnaire dans la liste LECONS.
"""

import json
import os
import subprocess
import sys
import tempfile
import tkinter as tk
from tkinter import messagebox, ttk

FICHIER_PROGRES = os.path.join(os.path.expanduser("~"), ".apprendre_python.json")

# ---------------------------------------------------------------------------
#  CONTENU : leçons, exercices, corrections
# ---------------------------------------------------------------------------
LECONS = [
    {
        "titre": "Premiers pas : print()",
        "cours": '''La fonction print() affiche du texte à l'écran.

    print("Bonjour !")
    print("2 + 3 =", 2 + 3)

• Le texte s'écrit entre guillemets "..." ou '...'.
• Une virgule sépare plusieurs valeurs : elles sont affichées avec un espace.
• Un commentaire commence par # : Python l'ignore.

    # Ceci est un commentaire
    print("a", "b", sep="-")   # affiche a-b
    print("Hello", end="!")    # pas de retour à la ligne
''',
        "exercice": '''Affiche exactement ces deux lignes :

Bonjour, Python !
2 + 3 = 5

(Pour la 2e ligne, laisse Python calculer 2 + 3.)''',
        "depart": '# Écris ton code ici\n',
        "solution": 'print("Bonjour, Python !")\nprint("2 + 3 =", 2 + 3)\n',
    },
    {
        "titre": "Variables et types",
        "cours": '''Une variable est un nom qui stocke une valeur.

    nom = "Alice"      # str   (texte)
    age = 30           # int   (entier)
    taille = 1.68      # float (décimal)
    majeur = True      # bool  (vrai / faux)

• type(x) donne le type de x.
• Les f-strings insèrent des variables dans un texte :

    print(f"{nom} a {age} ans")

• input() lit du texte tapé au clavier (toujours un str) :

    ville = input("Ta ville ? ")
    n = int(input("Un nombre ? "))   # conversion en entier
''',
        "exercice": '''Crée deux variables : nom = "Alice" et age = 30.
Affiche (avec une f-string) :

Alice a 30 ans

Puis, sur la ligne suivante, affiche le type de age.''',
        "depart": '# Écris ton code ici\n',
        "solution": 'nom = "Alice"\nage = 30\nprint(f"{nom} a {age} ans")\nprint(type(age))\n',
    },
    {
        "titre": "Les opérateurs",
        "cours": '''Opérateurs arithmétiques :

    +   addition          -   soustraction
    *   multiplication    /   division (résultat float)
    //  division entière  %   reste (modulo)
    **  puissance

Comparaisons (résultat True / False) :  ==  !=  <  >  <=  >=
Logiques : and, or, not

    print(7 // 2)    # 3
    print(7 % 2)     # 1
    print(2 ** 10)   # 1024
    print(5 > 3 and 2 == 2)   # True
''',
        "exercice": '''Avec a = 17 et b = 5, affiche sur 6 lignes :
a + b, a - b, a * b, a / b, a // b, a % b''',
        "depart": 'a = 17\nb = 5\n# Écris ton code ici\n',
        "solution": 'a = 17\nb = 5\nprint(a + b)\nprint(a - b)\nprint(a * b)\nprint(a / b)\nprint(a // b)\nprint(a % b)\n',
    },
    {
        "titre": "Les chaînes de caractères",
        "cours": '''Une chaîne (str) est une suite de caractères.

    s = "Python"
    len(s)          # 6
    s.upper()       # "PYTHON"
    s.lower()       # "python"
    s.replace("P", "J")   # "Jython"
    "  salut ".strip()    # "salut"
    s[0]            # "P"  (premier caractère)
    s[-1]           # "n"  (dernier)
    s[0:3]          # "Pyt" (tranche / slicing)
    "ab" * 3        # "ababab"
    "Py" in s       # True
''',
        "exercice": '''texte = "  Python est génial  "

1) Crée propre = texte sans les espaces au début et à la fin.
2) Affiche propre en majuscules.
3) Affiche propre en remplaçant "génial" par "super".
4) Affiche la longueur de propre.
5) Affiche les 6 premiers caractères de propre.''',
        "depart": 'texte = "  Python est génial  "\n# Écris ton code ici\n',
        "solution": 'texte = "  Python est génial  "\npropre = texte.strip()\nprint(propre.upper())\nprint(propre.replace("génial", "super"))\nprint(len(propre))\nprint(propre[:6])\n',
    },
    {
        "titre": "Conditions : if / elif / else",
        "cours": '''Les conditions exécutent du code selon un test.
L'indentation (4 espaces) est OBLIGATOIRE.

    age = 17
    if age >= 18:
        print("Majeur")
    elif age >= 16:
        print("Presque !")
    else:
        print("Mineur")

Astuce : une valeur vide (0, "", [], None) compte comme False.
''',
        "exercice": '''Avec note = 13, affiche la mention :

• note >= 16  → "Très bien"
• note >= 12  → "Bien"
• note >= 10  → "Passable"
• sinon       → "Échec"

(Teste ensuite d'autres notes pour vérifier !)''',
        "depart": 'note = 13\n# Écris ton code ici\n',
        "solution": 'note = 13\nif note >= 16:\n    print("Très bien")\nelif note >= 12:\n    print("Bien")\nelif note >= 10:\n    print("Passable")\nelse:\n    print("Échec")\n',
    },
    {
        "titre": "Boucles : for et range()",
        "cours": '''La boucle for répète un bloc pour chaque élément.

    for i in range(5):        # 0, 1, 2, 3, 4
        print(i)

    range(1, 6)       # 1 à 5
    range(0, 10, 2)   # 0, 2, 4, 6, 8

    for lettre in "abc":
        print(lettre)

• break  : sort de la boucle
• continue : passe à l'itération suivante
''',
        "exercice": '''1) Affiche la table de multiplication de 7 (de 1 à 10) :
   7 x 1 = 7
   7 x 2 = 14
   ...
2) Puis affiche la somme des nombres de 1 à 100.''',
        "depart": '# Écris ton code ici\n',
        "solution": 'for i in range(1, 11):\n    print(f"7 x {i} = {7 * i}")\n\ntotal = 0\nfor n in range(1, 101):\n    total += n\nprint(total)\n',
    },
    {
        "titre": "Boucles : while",
        "cours": '''while répète tant qu'une condition est vraie.

    n = 3
    while n > 0:
        print(n)
        n -= 1       # n = n - 1

⚠ Attention aux boucles infinies : la condition doit
finir par devenir fausse !
''',
        "exercice": '''Avec une boucle while, affiche un compte à rebours :

5
4
3
2
1
Décollage !''',
        "depart": '# Écris ton code ici\n',
        "solution": 'n = 5\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("Décollage !")\n',
    },
    {
        "titre": "Les listes",
        "cours": '''Une liste est une collection ordonnée et modifiable.

    fruits = ["pomme", "banane"]
    fruits.append("cerise")     # ajoute à la fin
    fruits.insert(0, "kiwi")    # insère à l'indice 0
    fruits.remove("banane")     # supprime un élément
    fruits.pop()                # retire et renvoie le dernier
    fruits.sort()               # trie
    len(fruits)                 # taille
    fruits[0], fruits[-1]       # premier, dernier
    "pomme" in fruits           # appartenance

    for f in fruits:
        print(f)
''',
        "exercice": '''Pars de fruits = ["pomme", "banane", "cerise"].

1) Ajoute "orange" à la fin.
2) Supprime "banane".
3) Trie la liste.
4) Affiche la liste, puis sa longueur, puis son dernier élément.''',
        "depart": 'fruits = ["pomme", "banane", "cerise"]\n# Écris ton code ici\n',
        "solution": 'fruits = ["pomme", "banane", "cerise"]\nfruits.append("orange")\nfruits.remove("banane")\nfruits.sort()\nprint(fruits)\nprint(len(fruits))\nprint(fruits[-1])\n',
    },
    {
        "titre": "Tuples et ensembles",
        "cours": '''Tuple : comme une liste mais NON modifiable.

    point = (3, 4)
    x, y = point        # dépaquetage

Ensemble (set) : éléments uniques, sans ordre.

    nombres = {1, 2, 2, 3}     # {1, 2, 3}
    s = set([1, 1, 2])         # supprime les doublons
    a = {1, 2, 3}; b = {2, 3, 4}
    a & b    # intersection {2, 3}
    a | b    # union {1, 2, 3, 4}
    a - b    # différence {1}
''',
        "exercice": '''nombres = [1, 2, 2, 3, 3, 3, 4]

1) Affiche la liste triée des valeurs uniques.
2) Avec point = (3, 4), dépaquette dans x et y,
   puis affiche x + y.''',
        "depart": 'nombres = [1, 2, 2, 3, 3, 3, 4]\npoint = (3, 4)\n# Écris ton code ici\n',
        "solution": 'nombres = [1, 2, 2, 3, 3, 3, 4]\npoint = (3, 4)\nprint(sorted(set(nombres)))\nx, y = point\nprint(x + y)\n',
    },
    {
        "titre": "Les dictionnaires",
        "cours": '''Un dictionnaire associe des clés à des valeurs.

    eleve = {"nom": "Bob", "age": 20}
    eleve["nom"]              # "Bob"
    eleve["ville"] = "Paris"  # ajoute / modifie
    eleve.get("note", 0)      # 0 si la clé n'existe pas
    del eleve["age"]          # supprime

    for cle, valeur in eleve.items():
        print(cle, ":", valeur)

    eleve.keys()    eleve.values()
''',
        "exercice": '''eleve = {"nom": "Bob", "age": 20}

1) Ajoute la clé "ville" avec la valeur "Paris".
2) Change "age" en 21.
3) Affiche chaque paire sous la forme  cle : valeur''',
        "depart": 'eleve = {"nom": "Bob", "age": 20}\n# Écris ton code ici\n',
        "solution": 'eleve = {"nom": "Bob", "age": 20}\neleve["ville"] = "Paris"\neleve["age"] = 21\nfor cle, valeur in eleve.items():\n    print(f"{cle} : {valeur}")\n',
    },
    {
        "titre": "Les fonctions",
        "cours": '''Une fonction regroupe du code réutilisable.

    def saluer(nom, politesse="Bonjour"):
        return f"{politesse} {nom} !"

    print(saluer("Léa"))              # Bonjour Léa !
    print(saluer("Léa", "Salut"))     # Salut Léa !

• def définit la fonction, return renvoie un résultat.
• Un paramètre peut avoir une valeur par défaut.
• Sans return, la fonction renvoie None.
• *args reçoit plusieurs arguments, **kwargs des arguments nommés.
''',
        "exercice": '''Écris une fonction est_pair(n) qui renvoie True
si n est pair, sinon False.

Le code de test en bas affiche True puis False.''',
        "depart": 'def est_pair(n):\n    pass  # remplace "pass" par ton code\n\n\nprint(est_pair(4))\nprint(est_pair(7))\n',
        "solution": 'def est_pair(n):\n    return n % 2 == 0\n\n\nprint(est_pair(4))\nprint(est_pair(7))\n',
    },
    {
        "titre": "Compréhensions de listes",
        "cours": '''Une façon courte de construire une liste ou un dictionnaire.

    carres = [x ** 2 for x in range(1, 6)]
    # [1, 4, 9, 16, 25]

    pairs = [x for x in range(10) if x % 2 == 0]
    # [0, 2, 4, 6, 8]

    longueurs = {m: len(m) for m in ["a", "bb"]}
    # {"a": 1, "bb": 2}
''',
        "exercice": '''1) Avec une compréhension, affiche la liste des carrés
   des nombres PAIRS de 1 à 10.
2) Pour mots = ["python", "code", "app"], affiche un
   dictionnaire {mot: longueur}.''',
        "depart": 'mots = ["python", "code", "app"]\n# Écris ton code ici\n',
        "solution": 'mots = ["python", "code", "app"]\nprint([x ** 2 for x in range(1, 11) if x % 2 == 0])\nprint({m: len(m) for m in mots})\n',
    },
    {
        "titre": "Gestion des erreurs",
        "cours": '''try / except évite que le programme plante.

    try:
        n = int("abc")
    except ValueError:
        print("Ce n'est pas un nombre")
    else:
        print("Pas d'erreur")
    finally:
        print("Toujours exécuté")

Erreurs courantes : ValueError, TypeError, ZeroDivisionError,
IndexError, KeyError, FileNotFoundError.

    raise ValueError("message")   # lever soi-même une erreur
''',
        "exercice": '''Écris division_sure(a, b) qui renvoie a / b, ou la
chaîne "Erreur : division par zéro" si b vaut 0.

Le code de test affiche 5.0 puis le message d'erreur.''',
        "depart": 'def division_sure(a, b):\n    pass  # remplace "pass" par ton code\n\n\nprint(division_sure(10, 2))\nprint(division_sure(5, 0))\n',
        "solution": 'def division_sure(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return "Erreur : division par zéro"\n\n\nprint(division_sure(10, 2))\nprint(division_sure(5, 0))\n',
    },
    {
        "titre": "Les fichiers",
        "cours": '''Toujours utiliser "with" : le fichier se ferme tout seul.

    # Écrire ("w" écrase, "a" ajoute)
    with open("notes.txt", "w", encoding="utf-8") as f:
        f.write("ligne 1\\nligne 2\\n")

    # Lire
    with open("notes.txt", encoding="utf-8") as f:
        contenu = f.read()          # tout le texte
    # ou : for ligne in f:  /  f.readlines()

    import os
    os.path.exists("notes.txt")
    os.remove("notes.txt")
''',
        "exercice": '''1) Écris 3 lignes dans "test_exo.txt" :
   ligne 1, ligne 2, ligne 3
2) Relis le fichier avec splitlines().
3) Affiche le nombre de lignes, puis la dernière ligne.
4) Supprime le fichier.''',
        "depart": 'import os\n# Écris ton code ici\n',
        "solution": 'import os\n\nwith open("test_exo.txt", "w", encoding="utf-8") as f:\n    f.write("ligne 1\\nligne 2\\nligne 3\\n")\n\nwith open("test_exo.txt", encoding="utf-8") as f:\n    lignes = f.read().splitlines()\n\nprint(len(lignes))\nprint(lignes[-1])\nos.remove("test_exo.txt")\n',
    },
    {
        "titre": "Modules et bibliothèque standard",
        "cours": '''Un module est un fichier Python réutilisable.

    import math
    math.sqrt(16)      # 4.0
    math.pi            # 3.14159...
    math.factorial(5)  # 120

    from random import randint
    randint(1, 6)      # dé à 6 faces

    import datetime
    datetime.date.today()

Autres modules utiles : os, sys, json, time, collections.
Les bibliothèques externes s'installent avec :  pip install nom
''',
        "exercice": '''Avec le module math, affiche sur 3 lignes :
1) la racine carrée de 144
2) pi arrondi à 2 décimales
3) la factorielle de 5''',
        "depart": 'import math\n# Écris ton code ici\n',
        "solution": 'import math\n\nprint(math.sqrt(144))\nprint(round(math.pi, 2))\nprint(math.factorial(5))\n',
    },
    {
        "titre": "Programmation orientée objet",
        "cours": '''Une classe est un modèle ; un objet en est une instance.

    class Animal:
        def __init__(self, nom):
            self.nom = nom          # attribut

        def parler(self):           # méthode
            return f"{self.nom} fait du bruit"

    class Chien(Animal):            # héritage
        def parler(self):
            return f"{self.nom} aboie"

    rex = Chien("Rex")
    print(rex.parler())             # Rex aboie

• self désigne l'objet courant.
• __init__ est le constructeur.
''',
        "exercice": '''Crée une classe Rectangle avec :
• __init__(self, largeur, hauteur)
• une méthode aire()
• une méthode perimetre()

Le code de test affiche 12 puis 14.''',
        "depart": 'class Rectangle:\n    pass  # écris ta classe ici\n\n\nr = Rectangle(4, 3)\nprint(r.aire())\nprint(r.perimetre())\n',
        "solution": 'class Rectangle:\n    def __init__(self, largeur, hauteur):\n        self.largeur = largeur\n        self.hauteur = hauteur\n\n    def aire(self):\n        return self.largeur * self.hauteur\n\n    def perimetre(self):\n        return 2 * (self.largeur + self.hauteur)\n\n\nr = Rectangle(4, 3)\nprint(r.aire())\nprint(r.perimetre())\n',
    },
    {
        "titre": "Mini-défi : FizzBuzz",
        "cours": '''Un classique des entretiens, qui combine boucles,
conditions et modulo.

Pour chaque nombre de 1 à N :
• multiple de 3 ET de 5 → "FizzBuzz"
• multiple de 3         → "Fizz"
• multiple de 5         → "Buzz"
• sinon                 → le nombre

Astuce : teste d'abord le cas "3 ET 5".
''',
        "exercice": '''Affiche le FizzBuzz de 1 à 15, un résultat par ligne.''',
        "depart": '# Écris ton code ici\n',
        "solution": 'for i in range(1, 16):\n    if i % 15 == 0:\n        print("FizzBuzz")\n    elif i % 3 == 0:\n        print("Fizz")\n    elif i % 5 == 0:\n        print("Buzz")\n    else:\n        print(i)\n',
    },
]


# ---------------------------------------------------------------------------
#  OUTILS
# ---------------------------------------------------------------------------
def executer_python(code, delai=10):
    """Exécute du code dans un processus séparé et renvoie (sortie, ok)."""
    with tempfile.NamedTemporaryFile(
        "w", suffix=".py", delete=False, encoding="utf-8"
    ) as f:
        f.write(code)
        chemin = f.name
    try:
        r = subprocess.run(
            [sys.executable, chemin],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=delai,
            cwd=tempfile.gettempdir(),
            stdin=subprocess.DEVNULL,
        )
        return r.stdout, r.stderr, r.returncode == 0
    except subprocess.TimeoutExpired:
        return "", f"⏱ Temps dépassé ({delai} s) : boucle infinie ?", False
    finally:
        try:
            os.remove(chemin)
        except OSError:
            pass


def charger_progres():
    try:
        with open(FICHIER_PROGRES, encoding="utf-8") as f:
            return set(json.load(f))
    except (OSError, ValueError):
        return set()


def sauver_progres(termines):
    try:
        with open(FICHIER_PROGRES, "w", encoding="utf-8") as f:
            json.dump(sorted(termines), f)
    except OSError:
        pass


# ---------------------------------------------------------------------------
#  INTERFACE
# ---------------------------------------------------------------------------
class Application(tk.Tk):
    POLICE_TEXTE = ("Segoe UI", 12)
    POLICE_CODE = ("Consolas", 12)

    def __init__(self):
        super().__init__()
        self.title("Apprendre Python — leçons, exercices, corrections")
        self.geometry("1150x740")
        self.minsize(900, 600)

        self.termines = charger_progres()
        self.index = 0

        self._construire()
        self._remplir_liste()
        self.liste.selection_set(0)
        self._afficher_lecon()

    # ----- construction -----------------------------------------------------
    def _construire(self):
        panneau = ttk.PanedWindow(self, orient="horizontal")
        panneau.pack(fill="both", expand=True)

        # Colonne de gauche : sommaire
        gauche = ttk.Frame(panneau)
        ttk.Label(
            gauche, text="📚 Sommaire", font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=8, pady=(8, 4))
        self.liste = tk.Listbox(
            gauche,
            width=34,
            font=("Segoe UI", 11),
            activestyle="none",
            exportselection=False,
            borderwidth=0,
        )
        self.liste.pack(fill="both", expand=True, padx=8)
        self.liste.bind("<<ListboxSelect>>", self._on_select)
        self.lbl_progres = ttk.Label(gauche, font=("Segoe UI", 10))
        self.lbl_progres.pack(anchor="w", padx=8, pady=8)
        panneau.add(gauche, weight=1)

        # Colonne de droite : onglets
        droite = ttk.Frame(panneau)
        self.lbl_titre = ttk.Label(droite, font=("Segoe UI", 16, "bold"))
        self.lbl_titre.pack(anchor="w", padx=10, pady=(8, 4))
        self.onglets = ttk.Notebook(droite)
        self.onglets.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        panneau.add(droite, weight=4)

        self._onglet_cours()
        self._onglet_exercice()
        self._onglet_solution()

    def _texte_lecture(self, parent, police, hauteur=None):
        cadre = ttk.Frame(parent)
        kw = {"height": hauteur} if hauteur else {}
        t = tk.Text(
            cadre, wrap="word", font=police, padx=10, pady=8,
            borderwidth=1, relief="solid", **kw
        )
        sb = ttk.Scrollbar(cadre, command=t.yview)
        t.configure(yscrollcommand=sb.set, state="disabled")
        sb.pack(side="right", fill="y")
        t.pack(side="left", fill="both", expand=True)
        return cadre, t

    def _onglet_cours(self):
        page = ttk.Frame(self.onglets)
        cadre, self.txt_cours = self._texte_lecture(page, self.POLICE_CODE)
        cadre.pack(fill="both", expand=True, padx=6, pady=6)
        self.onglets.add(page, text="📖 Leçon")

    def _onglet_exercice(self):
        page = ttk.Frame(self.onglets)

        ttk.Label(page, text="Énoncé", font=("Segoe UI", 11, "bold")).pack(
            anchor="w", padx=8, pady=(6, 0)
        )
        cadre, self.txt_enonce = self._texte_lecture(
            page, self.POLICE_TEXTE, hauteur=8
        )
        cadre.pack(fill="x", padx=6, pady=4)

        ttk.Label(page, text="Ton code", font=("Segoe UI", 11, "bold")).pack(
            anchor="w", padx=8
        )
        self.editeur = tk.Text(
            page, height=11, font=self.POLICE_CODE, undo=True, padx=8, pady=6,
            borderwidth=1, relief="solid", wrap="none"
        )
        self.editeur.pack(fill="both", expand=True, padx=6, pady=4)
        self.editeur.bind("<Tab>", self._tab)
        self.editeur.bind("<Return>", self._auto_indent)
        self.editeur.bind("<Control-Return>", lambda e: (self._executer(), "break")[1])

        barre = ttk.Frame(page)
        barre.pack(fill="x", padx=6, pady=2)
        ttk.Button(barre, text="▶ Exécuter (Ctrl+Entrée)", command=self._executer).pack(side="left", padx=2)
        ttk.Button(barre, text="✅ Vérifier", command=self._verifier).pack(side="left", padx=2)
        ttk.Button(barre, text="💡 Voir la solution", command=self._voir_solution).pack(side="left", padx=2)
        ttk.Button(barre, text="↺ Réinitialiser", command=self._reinitialiser).pack(side="left", padx=2)

        ttk.Label(page, text="Résultat", font=("Segoe UI", 11, "bold")).pack(
            anchor="w", padx=8, pady=(6, 0)
        )
        cadre2, self.txt_sortie = self._texte_lecture(
            page, self.POLICE_CODE, hauteur=7
        )
        cadre2.pack(fill="x", padx=6, pady=(2, 6))
        self.txt_sortie.tag_configure("ok", foreground="#15803d")
        self.txt_sortie.tag_configure("err", foreground="#b91c1c")

        self.onglets.add(page, text="✏️ Exercice")

    def _onglet_solution(self):
        page = ttk.Frame(self.onglets)
        cadre, self.txt_solution = self._texte_lecture(page, self.POLICE_CODE)
        cadre.pack(fill="both", expand=True, padx=6, pady=6)
        barre = ttk.Frame(page)
        barre.pack(fill="x", padx=6, pady=(0, 6))
        ttk.Button(
            barre, text="⬇ Copier dans l'éditeur", command=self._copier_solution
        ).pack(side="left", padx=2)
        ttk.Button(
            barre, text="▶ Exécuter la solution", command=self._executer_solution
        ).pack(side="left", padx=2)
        self.onglets.add(page, text="🔑 Solution")

    # ----- utilitaires ------------------------------------------------------
    @staticmethod
    def _ecrire(widget, texte, tag=None):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", texte, tag)
        widget.configure(state="disabled")

    def _tab(self, _event):
        self.editeur.insert("insert", "    ")
        return "break"

    def _auto_indent(self, _event):
        ligne = self.editeur.get("insert linestart", "insert")
        indent = ligne[: len(ligne) - len(ligne.lstrip())]
        if ligne.rstrip().endswith(":"):
            indent += "    "
        self.editeur.insert("insert", "\n" + indent)
        self.editeur.see("insert")
        return "break"

    @property
    def lecon(self):
        return LECONS[self.index]

    # ----- liste / progression ---------------------------------------------
    def _remplir_liste(self):
        sel = self.liste.curselection()
        self.liste.delete(0, "end")
        for i, l in enumerate(LECONS):
            coche = "✔" if i in self.termines else "  "
            self.liste.insert("end", f" {coche}  {i + 1}. {l['titre']}")
        if sel:
            self.liste.selection_set(sel[0])
        self.lbl_progres.config(
            text=f"Progression : {len(self.termines)} / {len(LECONS)} exercices réussis"
        )

    def _on_select(self, _event):
        sel = self.liste.curselection()
        if sel:
            self.index = sel[0]
            self._afficher_lecon()

    def _afficher_lecon(self):
        l = self.lecon
        self.lbl_titre.config(text=f"{self.index + 1}. {l['titre']}")
        self._ecrire(self.txt_cours, l["cours"])
        self._ecrire(self.txt_enonce, l["exercice"])
        self._ecrire(self.txt_solution, l["solution"])
        self.editeur.delete("1.0", "end")
        self.editeur.insert("1.0", l["depart"])
        self.editeur.edit_reset()
        self._ecrire(self.txt_sortie, "")
        self.onglets.select(0)

    # ----- actions ----------------------------------------------------------
    def _afficher_resultat(self, sortie, erreur, ok):
        texte = sortie + (("\n" + erreur) if erreur else "")
        if not texte.strip():
            texte = "(aucun affichage)"
        self._ecrire(self.txt_sortie, texte, "ok" if ok else "err")

    def _executer(self):
        code = self.editeur.get("1.0", "end")
        self._afficher_resultat(*executer_python(code))

    def _verifier(self):
        code = self.editeur.get("1.0", "end")
        sortie, erreur, ok = executer_python(code)
        attendu, _, _ = executer_python(self.lecon["solution"])
        if ok and sortie.strip() == attendu.strip():
            self.termines.add(self.index)
            sauver_progres(self.termines)
            self._remplir_liste()
            self._ecrire(
                self.txt_sortie,
                "🎉 Bravo ! Ta sortie est identique à celle attendue.\n\n" + sortie,
                "ok",
            )
        else:
            msg = "❌ Pas encore. "
            if not ok:
                msg += "Ton code contient une erreur :\n\n" + erreur
            else:
                msg += (
                    "Le résultat est différent de celui attendu.\n\n"
                    f"--- Ta sortie ---\n{sortie}\n--- Attendu ---\n{attendu}"
                )
            self._ecrire(self.txt_sortie, msg, "err")

    def _voir_solution(self):
        if messagebox.askyesno(
            "Solution", "Tu as bien essayé ? Voir la solution maintenant ?"
        ):
            self.onglets.select(2)

    def _reinitialiser(self):
        if messagebox.askyesno("Réinitialiser", "Remettre le code de départ ?"):
            self.editeur.delete("1.0", "end")
            self.editeur.insert("1.0", self.lecon["depart"])

    def _copier_solution(self):
        self.editeur.delete("1.0", "end")
        self.editeur.insert("1.0", self.lecon["solution"])
        self.onglets.select(1)

    def _executer_solution(self):
        self._afficher_resultat(*executer_python(self.lecon["solution"]))
        self.onglets.select(1)


if __name__ == "__main__":
    Application().mainloop()
