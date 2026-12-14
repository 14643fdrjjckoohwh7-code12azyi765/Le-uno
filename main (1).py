from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

from lecons import LECONS


def bouton(texte, action):
    b = Button(text=texte, size_hint_y=None, height=dp(56), font_size=sp(17))
    b.bind(on_release=lambda *_: action())
    return b


def paragraphe(texte, taille=16):
    l = Label(text=texte, font_size=sp(taille), size_hint_y=None, halign="left")
    l.bind(width=lambda w, v: setattr(w, "text_size", (v, None)))
    l.bind(texture_size=lambda w, v: setattr(w, "height", v[1]))
    return l


class CoursApp(App):
    title = "Cours Python"

    def build(self):
        self.racine = BoxLayout(padding=dp(12))
        self.dans_lecon = False
        Window.bind(on_keyboard=self.touche)
        self.accueil()
        return self.racine

    def afficher(self, widgets):
        boite = BoxLayout(orientation="vertical", spacing=dp(12), size_hint_y=None)
        boite.bind(minimum_height=boite.setter("height"))
        for w in widgets:
            boite.add_widget(w)
        defilement = ScrollView()
        defilement.add_widget(boite)
        self.racine.clear_widgets()
        self.racine.add_widget(defilement)

    def accueil(self):
        self.dans_lecon = False
        boutons = [bouton(l["titre"], lambda l=l: self.lecon(l)) for l in LECONS]
        self.afficher([paragraphe("Mes leçons de Python", 24)] + boutons)

    def lecon(self, l):
        self.dans_lecon = True
        solution = paragraphe("")

        def montrer():
            solution.text = l["solution"]

        self.afficher([
            bouton("< Retour", self.accueil),
            paragraphe(l["titre"], 22),
            paragraphe(l["cours"]),
            paragraphe("Exercice : " + l["exercice"], 18),
            bouton("Voir la solution", montrer),
            solution,
        ])

    def touche(self, window, key, *args):
        # Bouton « retour » d'Android
        if key == 27 and self.dans_lecon:
            self.accueil()
            return True
        return False


if __name__ == "__main__":
    CoursApp().run()
