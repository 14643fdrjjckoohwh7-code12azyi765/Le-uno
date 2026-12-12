# 🐍 Apprendre Python

Application pour apprendre les bases de Python : **leçons, exercices et corrections**.

17 chapitres, des variables jusqu'à la programmation orientée objet, avec vérification automatique des exercices et suivi de la progression.

## Contenu

| # | Chapitre |
|---|----------|
| 1 | Premiers pas : `print()` |
| 2 | Variables et types |
| 3 | Les opérateurs |
| 4 | Les chaînes de caractères |
| 5 | Conditions : `if / elif / else` |
| 6 | Boucles : `for` et `range()` |
| 7 | Boucles : `while` |
| 8 | Les listes |
| 9 | Tuples et ensembles |
| 10 | Les dictionnaires |
| 11 | Les fonctions |
| 12 | Compréhensions de listes |
| 13 | Gestion des erreurs |
| 14 | Les fichiers |
| 15 | Modules et bibliothèque standard |
| 16 | Programmation orientée objet |
| 17 | Mini-défi : FizzBuzz |

## Deux versions

| Fichier | Pour | Interface |
|---------|------|-----------|
| `apprendre_python_telephone.py` | Android (Pydroid 3, Termux), aussi PC | Console |
| `apprendre_python.py` | Ordinateur | Fenêtre (Tkinter) |

Aucune dépendance externe : Python 3.8+ suffit.

## Lancer l'application

**Sur Android** : installez [Pydroid 3](https://play.google.com/store/apps/details?id=ru.iiec.pydroid3), ouvrez `apprendre_python_telephone.py` et appuyez sur ▶.

**Sur ordinateur** :

```bash
python apprendre_python.py            # version avec fenêtre
python apprendre_python_telephone.py  # version console
```

## Utilisation (version console)

1. Choisissez une leçon par son numéro.
2. Lisez la leçon, puis faites l'exercice.
3. Tapez votre code ligne par ligne et terminez par une ligne `FIN`.
4. Si le résultat est correct, l'exercice est coché ✔.

## Ajouter une leçon

Ajoutez un dictionnaire dans la liste `LECONS` :

```python
{
    "titre": "Mon chapitre",
    "cours": "Texte de la leçon...",
    "exercice": "Énoncé...",
    "depart": "# code de départ\n",
    "solution": "print('Bonjour')\n",
}
```

## Licence

MIT, voir [LICENSE](LICENSE).
