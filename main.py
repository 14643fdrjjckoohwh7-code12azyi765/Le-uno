# -*- coding: utf-8 -*-
"""
Apprendre Python : application Android (Kivy)
Leçons, exercices et corrections.
"""

import contextlib
import io
import json
import os
import sys
import time
import traceback

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.resources import resource_find
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.scrollview import ScrollView
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.textinput import TextInput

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

• note >= 16  -> "Très bien"
• note >= 12  -> "Bien"
• note >= 10  -> "Passable"
• sinon       -> "Échec"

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

Attention aux boucles infinies : la condition doit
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
• multiple de 3 ET de 5 -> "FizzBuzz"
• multiple de 3         -> "Fizz"
• multiple de 5         -> "Buzz"
• sinon                 -> le nombre

Astuce : teste d'abord le cas "3 ET 5".
''',
        "exercice": '''Affiche le FizzBuzz de 1 à 15, un résultat par ligne.''',
        "depart": '# Écris ton code ici\n',
        "solution": 'for i in range(1, 16):\n    if i % 15 == 0:\n        print("FizzBuzz")\n    elif i % 3 == 0:\n        print("Fizz")\n    elif i % 5 == 0:\n        print("Buzz")\n    else:\n        print(i)\n',
    },
]

FONT_CODE = resource_find("data/fonts/RobotoMono-Regular.ttf") or "Roboto"
VERT = (0.45, 0.9, 0.55, 1)
ROUGE = (1, 0.5, 0.5, 1)
BLANC = (1, 1, 1, 1)


# ---------------------------------------------------------------------------
def lancer(code, delai=5):
    """Exécute le code. Renvoie (sortie, message_erreur, ok)."""
    tampon = io.StringIO()
    ns = {"__name__": "__main__", "input": lambda *a: ""}
    fin = time.time() + delai

    def traceur(frame, event, arg):
        if time.time() > fin:
            raise TimeoutError("Temps dépassé : boucle infinie ?")
        return traceur

    ancien = sys.gettrace()
    try:
        compile_ok = compile(code, "<exercice>", "exec")
        with contextlib.redirect_stdout(tampon), contextlib.redirect_stderr(tampon):
            sys.settrace(traceur)
            try:
                exec(compile_ok, ns)
            finally:
                sys.settrace(ancien)
        return tampon.getvalue(), "", True
    except SystemExit:
        return tampon.getvalue(), "", True
    except Exception as e:
        ligne = getattr(e, "lineno", None) if isinstance(e, SyntaxError) else None
        if ligne is None:
            for f in reversed(traceback.extract_tb(e.__traceback__)):
                if f.filename == "<exercice>":
                    ligne = f.lineno
                    break
        msg = f"{type(e).__name__}: {e}"
        if ligne:
            msg += f"  (ligne {ligne})"
        return tampon.getvalue(), msg, False


class TexteDefilant(ScrollView):
    """Zone de texte en lecture seule, avec défilement."""

    def __init__(self, texte="", mono=False, **kw):
        super().__init__(**kw)
        self.label = Label(
            text=texte,
            size_hint_y=None,
            halign="left",
            valign="top",
            font_size=sp(15),
            font_name=FONT_CODE if mono else "Roboto",
            padding=(dp(10), dp(10)),
        )
        self.label.bind(
            width=lambda *_: setattr(
                self.label, "text_size", (self.label.width - dp(20), None)
            ),
            texture_size=lambda *_: setattr(
                self.label, "height", self.label.texture_size[1] + dp(20)
            ),
        )
        self.add_widget(self.label)

    def set(self, texte, couleur=BLANC):
        self.label.text = texte
        self.label.color = couleur
        self.scroll_y = 1


def bouton(texte, action, **kw):
    b = Button(text=texte, font_size=sp(15), **kw)
    b.bind(on_release=lambda *_: action())
    return b


# ---------------------------------------------------------------------------
class EcranAccueil(Screen):
    def __init__(self, appli, **kw):
        super().__init__(name="accueil", **kw)
        self.appli = appli
        racine = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(6))
        racine.add_widget(
            Label(
                text="Apprendre Python",
                font_size=sp(26),
                bold=True,
                size_hint_y=None,
                height=dp(60),
            )
        )
        self.lbl = Label(size_hint_y=None, height=dp(30), font_size=sp(14))
        racine.add_widget(self.lbl)
        sv = ScrollView()
        self.grille = GridLayout(cols=1, spacing=dp(6), size_hint_y=None)
        self.grille.bind(minimum_height=self.grille.setter("height"))
        sv.add_widget(self.grille)
        racine.add_widget(sv)
        self.add_widget(racine)

    def rafraichir(self, termines):
        self.lbl.text = f"Progression : {len(termines)} / {len(LECONS)} exercices réussis"
        self.grille.clear_widgets()
        for i, l in enumerate(LECONS):
            coche = "[OK] " if i in termines else ""
            b = Button(
                text=f"{coche}{i + 1}. {l['titre']}",
                size_hint_y=None,
                height=dp(56),
                font_size=sp(16),
                halign="left",
                valign="middle",
            )
            b.bind(
                size=lambda inst, s: setattr(inst, "text_size", (s[0] - dp(24), s[1]))
            )
            b.bind(on_release=lambda _b, i=i: self.appli.ouvrir(i))
            self.grille.add_widget(b)


class EcranLecon(Screen):
    def __init__(self, appli, **kw):
        super().__init__(name="lecon", **kw)
        self.appli = appli
        self.index = 0

        racine = BoxLayout(orientation="vertical", spacing=dp(4))

        barre = BoxLayout(size_hint_y=None, height=dp(52), spacing=dp(6), padding=dp(4))
        barre.add_widget(
            bouton("< Menu", self.appli.accueil, size_hint_x=None, width=dp(100))
        )
        self.lbl_titre = Label(font_size=sp(17), bold=True, halign="left", valign="middle")
        self.lbl_titre.bind(
            size=lambda inst, s: setattr(inst, "text_size", (s[0], s[1]))
        )
        barre.add_widget(self.lbl_titre)
        racine.add_widget(barre)

        self.tp = TabbedPanel(do_default_tab=False, tab_width=dp(110), tab_height=dp(44))

        # --- onglet Leçon
        self.tab_cours = TabbedPanelItem(text="Leçon")
        self.txt_cours = TexteDefilant(mono=True)
        self.tab_cours.add_widget(self.txt_cours)
        self.tp.add_widget(self.tab_cours)

        # --- onglet Exercice
        self.tab_exo = TabbedPanelItem(text="Exercice")
        boite = BoxLayout(orientation="vertical", spacing=dp(4))
        self.txt_enonce = TexteDefilant(size_hint_y=0.25)
        boite.add_widget(self.txt_enonce)
        self.editeur = TextInput(
            font_name=FONT_CODE,
            font_size=sp(15),
            multiline=True,
            size_hint_y=0.32,
            input_type="text",
            write_tab=False,
        )
        try:
            self.editeur.keyboard_suggestions = False
        except Exception:
            pass
        boite.add_widget(self.editeur)
        grille = GridLayout(cols=2, size_hint_y=None, height=dp(104), spacing=dp(4))
        grille.add_widget(bouton("Exécuter", self.executer))
        grille.add_widget(bouton("Vérifier", self.verifier))
        grille.add_widget(bouton("Voir la solution", self.voir_solution))
        grille.add_widget(bouton("Réinitialiser", self.reinitialiser))
        boite.add_widget(grille)
        self.txt_sortie = TexteDefilant(mono=True, size_hint_y=0.25)
        boite.add_widget(self.txt_sortie)
        self.tab_exo.add_widget(boite)
        self.tp.add_widget(self.tab_exo)

        # --- onglet Solution
        self.tab_sol = TabbedPanelItem(text="Solution")
        boite2 = BoxLayout(orientation="vertical", spacing=dp(4))
        self.txt_solution = TexteDefilant(mono=True)
        boite2.add_widget(self.txt_solution)
        ligne = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(4))
        ligne.add_widget(bouton("Copier dans l'éditeur", self.copier_solution))
        ligne.add_widget(bouton("Exécuter", self.executer_solution))
        boite2.add_widget(ligne)
        self.tab_sol.add_widget(boite2)
        self.tp.add_widget(self.tab_sol)

        racine.add_widget(self.tp)
        self.add_widget(racine)

    @property
    def lecon(self):
        return LECONS[self.index]

    def charger(self, i):
        self.index = i
        l = self.lecon
        self.lbl_titre.text = f"{i + 1}. {l['titre']}"
        self.txt_cours.set(l["cours"])
        self.txt_enonce.set(l["exercice"])
        self.txt_solution.set(l["solution"])
        self.editeur.text = l["depart"]
        self.txt_sortie.set("")
        self.tp.switch_to(self.tab_cours)

    def afficher(self, sortie, erreur, ok):
        texte = sortie.rstrip() if sortie.strip() else "(aucun affichage)"
        if erreur:
            texte += "\n\nErreur : " + erreur
        self.txt_sortie.set(texte, VERT if ok else ROUGE)

    def executer(self):
        self.afficher(*lancer(self.editeur.text))

    def verifier(self):
        sortie, erreur, ok = lancer(self.editeur.text)
        attendu, _, _ = lancer(self.lecon["solution"])
        if ok and sortie.strip() == attendu.strip():
            self.appli.valider(self.index)
            self.txt_sortie.set("BRAVO ! Résultat identique à celui attendu.\n\n" + sortie, VERT)
        elif ok:
            self.txt_sortie.set(
                "Pas encore : le résultat est différent.\n\n"
                f"--- Ta sortie ---\n{sortie}\n--- Attendu ---\n{attendu}",
                ROUGE,
            )
        else:
            self.txt_sortie.set("Pas encore. Erreur :\n" + erreur, ROUGE)

    def voir_solution(self):
        self.tp.switch_to(self.tab_sol)

    def reinitialiser(self):
        self.editeur.text = self.lecon["depart"]
        self.txt_sortie.set("")

    def copier_solution(self):
        self.editeur.text = self.lecon["solution"]
        self.tp.switch_to(self.tab_exo)

    def executer_solution(self):
        self.afficher(*lancer(self.lecon["solution"]))
        self.tp.switch_to(self.tab_exo)


class ApprendrePythonApp(App):
    title = "Apprendre Python"

    def build(self):
        try:
            os.chdir(self.user_data_dir)
        except OSError:
            pass
        Window.softinput_mode = "below_target"
        Window.bind(on_keyboard=self.touche)
        self.fichier = os.path.join(self.user_data_dir, "progression.json")
        self.termines = self.charger_progres()
        self.sm = ScreenManager()
        self.ecran_accueil = EcranAccueil(self)
        self.ecran_lecon = EcranLecon(self)
        self.sm.add_widget(self.ecran_accueil)
        self.sm.add_widget(self.ecran_lecon)
        self.ecran_accueil.rafraichir(self.termines)
        return self.sm

    # --- progression
    def charger_progres(self):
        try:
            with open(self.fichier, encoding="utf-8") as f:
                return set(json.load(f))
        except (OSError, ValueError):
            return set()

    def valider(self, i):
        self.termines.add(i)
        try:
            with open(self.fichier, "w", encoding="utf-8") as f:
                json.dump(sorted(self.termines), f)
        except OSError:
            pass
        self.ecran_accueil.rafraichir(self.termines)

    # --- navigation
    def ouvrir(self, i):
        self.ecran_lecon.charger(i)
        self.sm.current = "lecon"

    def accueil(self):
        self.ecran_accueil.rafraichir(self.termines)
        self.sm.current = "accueil"

    def touche(self, _fenetre, cle, *args):
        # Bouton "retour" d'Android
        if cle == 27 and self.sm.current == "lecon":
            self.accueil()
            return True
        return False


if __name__ == "__main__":
    ApprendrePythonApp().run()
