# -*- coding: utf-8 -*-
"""Conjugaison française - application Kivy (fonctionne hors-ligne)."""
import unicodedata

# ===================== Moteur de conjugaison =====================
VOYELLES = "aeiouyàâäéèêëîïôöùûü"
PRON = ["je", "tu", "il/elle", "nous", "vous", "ils/elles"]
PRON_SUBJ = ["que je", "que tu", "qu'il/elle", "que nous", "que vous", "qu'ils/elles"]
FIN_IMP = ["ais", "ais", "ait", "ions", "iez", "aient"]
FIN_FUT = ["ai", "as", "a", "ons", "ez", "ont"]
ACCORD_ETRE = ["(e)", "(e)", "(e)", "(e)s", "(e)(s)", "(e)s"]

# nom: (présent, radical imparfait, radical futur, participe passé)
IRREG = {
    "être": ("suis es est sommes êtes sont", "ét", "ser", "été"),
    "avoir": ("ai as a avons avez ont", "av", "aur", "eu"),
    "aller": ("vais vas va allons allez vont", "all", "ir", "allé"),
    "faire": ("fais fais fait faisons faites font", "fais", "fer", "fait"),
    "pouvoir": ("peux peux peut pouvons pouvez peuvent", "pouv", "pourr", "pu"),
    "vouloir": ("veux veux veut voulons voulez veulent", "voul", "voudr", "voulu"),
    "savoir": ("sais sais sait savons savez savent", "sav", "saur", "su"),
    "devoir": ("dois dois doit devons devez doivent", "dev", "devr", "dû"),
    "recevoir": ("reçois reçois reçoit recevons recevez reçoivent", "recev", "recevr", "reçu"),
    "venir": ("viens viens vient venons venez viennent", "ven", "viendr", "venu"),
    "tenir": ("tiens tiens tient tenons tenez tiennent", "ten", "tiendr", "tenu"),
    "dire": ("dis dis dit disons dites disent", "dis", "dir", "dit"),
    "prendre": ("prends prends prend prenons prenez prennent", "pren", "prendr", "pris"),
    "mettre": ("mets mets met mettons mettez mettent", "mett", "mettr", "mis"),
    "voir": ("vois vois voit voyons voyez voient", "voy", "verr", "vu"),
    "lire": ("lis lis lit lisons lisez lisent", "lis", "lir", "lu"),
    "écrire": ("écris écris écrit écrivons écrivez écrivent", "écriv", "écrir", "écrit"),
    "boire": ("bois bois boit buvons buvez boivent", "buv", "boir", "bu"),
    "croire": ("crois crois croit croyons croyez croient", "croy", "croir", "cru"),
    "vivre": ("vis vis vit vivons vivez vivent", "viv", "vivr", "vécu"),
    "suivre": ("suis suis suit suivons suivez suivent", "suiv", "suivr", "suivi"),
    "connaître": ("connais connais connaît connaissons connaissez connaissent",
                  "connaiss", "connaîtr", "connu"),
    "conduire": ("conduis conduis conduit conduisons conduisez conduisent",
                 "conduis", "conduir", "conduit"),
    "courir": ("cours cours court courons courez courent", "cour", "courr", "couru"),
}
SUBJ_IRR = {
    "être": "sois sois soit soyons soyez soient",
    "avoir": "aie aies ait ayons ayez aient",
    "aller": "aille ailles aille allions alliez aillent",
    "faire": "fasse fasses fasse fassions fassiez fassent",
    "pouvoir": "puisse puisses puisse puissions puissiez puissent",
    "vouloir": "veuille veuilles veuille voulions vouliez veuillent",
    "savoir": "sache saches sache sachions sachiez sachent",
}
IMP_IRR = {
    "être": "sois soyons soyez",
    "avoir": "aie ayons ayez",
    "savoir": "sache sachons sachez",
    "vouloir": "veuille veuillons veuillez",
}
# verbe composé: (préfixe, verbe de base)
COMPOSES = {
    "apprendre": ("ap", "prendre"), "comprendre": ("com", "prendre"),
    "reprendre": ("re", "prendre"), "surprendre": ("sur", "prendre"),
    "permettre": ("per", "mettre"), "promettre": ("pro", "mettre"),
    "remettre": ("re", "mettre"), "admettre": ("ad", "mettre"),
    "devenir": ("de", "venir"), "revenir": ("re", "venir"),
    "parvenir": ("par", "venir"), "retenir": ("re", "tenir"),
    "obtenir": ("ob", "tenir"), "maintenir": ("main", "tenir"),
    "refaire": ("re", "faire"), "revoir": ("re", "voir"),
    "relire": ("re", "lire"), "reconnaître": ("re", "connaître"),
}
PARTIR_TYPE = {"partir", "sortir", "dormir", "sentir", "servir", "mentir"}
OUVRIR_TYPE = {"ouvrir", "couvrir", "offrir", "souffrir", "découvrir"}
ETRE_AUX = {"aller", "venir", "devenir", "revenir", "parvenir", "partir", "sortir",
            "arriver", "rester", "tomber", "entrer", "rentrer", "monter",
            "descendre", "retourner"}
DOUBLE_ER = {"appeler", "rappeler", "jeter", "rejeter", "projeter", "épeler", "feuilleter"}
ACCENT_ER = {"acheter", "racheter", "lever", "soulever", "relever", "enlever", "mener",
             "amener", "emmener", "ramener", "promener", "peser", "geler", "semer",
             "crever", "achever", "modeler", "peler", "harceler"}


def _sans_accent(s):
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")


_SPECIAUX = set(IRREG) | set(COMPOSES) | PARTIR_TYPE | OUVRIR_TYPE
_CANON = {_sans_accent(v): v for v in _SPECIAUX}


def _irreg(nom):
    pres, imp, fut, pp = IRREG[nom]
    m = {"pres": pres.split(), "ia": imp, "in": imp, "fut": fut, "pp": pp}
    if nom in SUBJ_IRR:
        m["subj"] = SUBJ_IRR[nom].split()
    if nom in IMP_IRR:
        m["imp"] = IMP_IRR[nom].split()
    return m


def _prefixe(m, p):
    r = dict(m)
    for k in ("ia", "in", "fut", "pp"):
        r[k] = p + m[k]
    for k in ("pres", "subj", "imp"):
        if k in m:
            r[k] = [p + f for f in m[k]]
    return r


def _partir(inf):
    c, courte = inf[-3], inf[:-3]
    pres = [courte + "s", courte + "s", courte + "t",
            courte + c + "ons", courte + c + "ez", courte + c + "ent"]
    return {"pres": pres, "ia": courte + c, "in": courte + c, "fut": inf, "pp": inf[:-1]}


def _ouvrir(inf):
    r = inf[:-2]
    pres = [r + "e", r + "es", r + "e", r + "ons", r + "ez", r + "ent"]
    return {"pres": pres, "ia": r, "in": r, "fut": inf, "pp": r[:-1] + "ert"}


def _er(inf):
    r = inf[:-2]
    sm = r          # radical devant e muet (je, tu, il, ils)
    fut = None
    if inf in DOUBLE_ER:
        sm = r + r[-1]
    elif inf in ACCENT_ER:
        sm = r[:-2] + "è" + r[-1]
    elif r.endswith("y"):
        sm = r[:-1] + "i"
    elif len(r) >= 2 and r[-2] == "é" and r[-1] not in VOYELLES:
        sm = r[:-2] + "è" + r[-1]
        fut = r + "er"   # préférerai
    if inf.endswith("envoyer"):
        fut = inf[:-7] + "enverr"
    a = r               # radical devant a / o (nous, imparfait)
    if inf.endswith("ger"):
        a = r + "e"
    elif inf.endswith("cer"):
        a = r[:-1] + "ç"
    pres = [sm + "e", sm + "es", sm + "e", a + "ons", r + "ez", sm + "ent"]
    subj = [sm + "e", sm + "es", sm + "e", r + "ions", r + "iez", sm + "ent"]
    return {"pres": pres, "ia": a, "in": r, "fut": fut or sm + "er",
            "pp": r + "é", "subj": subj}


def _ir2(inf):
    r = inf[:-2]
    pres = [r + "is", r + "is", r + "it", r + "issons", r + "issez", r + "issent"]
    return {"pres": pres, "ia": r + "iss", "in": r + "iss", "fut": inf, "pp": r + "i",
            "note": "Verbe en -ir traité comme du 2e groupe (comme finir)."}


def _re(inf):
    r = inf[:-2]
    pres = [r + "s", r + "s", r, r + "ons", r + "ez", r + "ent"]
    return {"pres": pres, "ia": r, "in": r, "fut": inf[:-1], "pp": r + "u",
            "note": "Verbe en -re traité comme régulier (comme vendre)."}


def _finaliser(m, inf):
    p = m["pres"]
    if "subj" not in m:
        s = p[5][:-3]
        m["subj"] = [s + "e", s + "es", s + "e",
                     m["in"] + "ions", m["in"] + "iez", s + "ent"]
    if "imp" not in m:
        tu = p[1]
        if p[0].endswith("e") and tu.endswith("s"):
            tu = tu[:-1]
        if inf == "aller":
            tu = "va"
        m["imp"] = [tu, p[3], p[4]]
    m["aux"] = "être" if inf in ETRE_AUX else "avoir"
    return m


def _modele(verbe):
    inf = verbe.strip().lower()
    if not inf:
        raise ValueError("Saisissez un verbe à l'infinitif (ex. : manger).")
    if " " in inf or inf.startswith("s'"):
        raise ValueError("Saisissez uniquement l'infinitif, sans « se » ni « s' ».")
    inf = _CANON.get(_sans_accent(inf), inf)
    if inf in IRREG:
        m = _irreg(inf)
    elif inf in COMPOSES:
        pre, base = COMPOSES[inf]
        m = _prefixe(_irreg(base), pre)
    elif inf in PARTIR_TYPE:
        m = _partir(inf)
    elif inf in OUVRIR_TYPE:
        m = _ouvrir(inf)
    elif inf.endswith("oir"):
        raise ValueError("Ce verbe en -oir n'est pas encore géré.")
    elif len(inf) > 3 and inf.endswith("er"):
        m = _er(inf)
    elif len(inf) > 3 and inf.endswith("ir"):
        m = _ir2(inf)
    elif len(inf) > 3 and inf.endswith("re"):
        m = _re(inf)
    else:
        raise ValueError("« %s » ne ressemble pas à un verbe à l'infinitif." % inf)
    return inf, _finaliser(m, inf)


def _lier(pron, forme):
    if pron.endswith("je") and forme[0] in VOYELLES + "h":
        return pron[:-1] + "'" + forme
    return pron + " " + forme


def _imparfait(a, n):
    return [a + FIN_IMP[0], a + FIN_IMP[1], a + FIN_IMP[2],
            n + FIN_IMP[3], n + FIN_IMP[4], a + FIN_IMP[5]]


def _aux(nom):
    m = _irreg(nom)
    return {
        "pres": m["pres"],
        "imp": _imparfait(m["ia"], m["in"]),
        "fut": [m["fut"] + e for e in FIN_FUT],
        "cond": [m["fut"] + e for e in FIN_IMP],
    }


AUX = {"avoir": _aux("avoir"), "être": _aux("être")}


def conjuguer(verbe):
    """Renvoie (infinitif, modèle, liste de (temps, lignes))."""
    inf, m = _modele(verbe)
    etre = m["aux"] == "être"
    aux = AUX[m["aux"]]
    suf = ACCORD_ETRE if etre else [""] * 6

    def simple(formes, prons=PRON):
        return [_lier(prons[i], formes[i]) for i in range(6)]

    def compose(formes_aux):
        return [_lier(PRON[i], "%s %s%s" % (formes_aux[i], m["pp"], suf[i]))
                for i in range(6)]

    temps = [
        ("Présent", simple(m["pres"])),
        ("Imparfait", simple(_imparfait(m["ia"], m["in"]))),
        ("Futur simple", simple([m["fut"] + e for e in FIN_FUT])),
        ("Passé composé", compose(aux["pres"])),
        ("Plus-que-parfait", compose(aux["imp"])),
        ("Futur antérieur", compose(aux["fut"])),
        ("Conditionnel présent", simple([m["fut"] + e for e in FIN_IMP])),
        ("Conditionnel passé", compose(aux["cond"])),
        ("Subjonctif présent", simple(m["subj"], PRON_SUBJ)),
        ("Impératif", ["%s (%s)" % (f, p) for f, p in zip(m["imp"], ("tu", "nous", "vous"))]),
    ]
    return inf, m, temps


# ========================= Interface Kivy =========================
from kivy.app import App
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput


class Carte(BoxLayout):
    """Bloc arrondi : un titre + des lignes de texte."""

    def __init__(self, titre, lignes, **kw):
        super().__init__(size_hint_y=None, padding=dp(14), **kw)
        with self.canvas.before:
            Color(0.15, 0.17, 0.22, 1)
            self._fond = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(12)])
        self.bind(pos=self._maj_fond, size=self._maj_fond)
        texte = "[b][color=66bbff]%s[/color][/b]\n%s" % (titre, "\n".join(lignes))
        lab = Label(text=texte, markup=True, size_hint_y=None, halign="left",
                    valign="top", font_size=sp(16), line_height=1.3)
        lab.bind(width=lambda w, v: setattr(w, "text_size", (v, None)))
        lab.bind(texture_size=self._maj_hauteur)
        self.add_widget(lab)

    def _maj_fond(self, *_):
        self._fond.pos, self._fond.size = self.pos, self.size

    def _maj_hauteur(self, lab, taille):
        lab.height = taille[1]
        self.height = taille[1] + dp(28)


class ConjugaisonApp(App):
    title = "Conjugaison"

    def build(self):
        Window.clearcolor = (0.08, 0.09, 0.12, 1)
        Window.softinput_mode = "below_target"

        racine = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        racine.add_widget(Label(text="[b]Conjugaison française[/b]", markup=True,
                                font_size=sp(24), size_hint_y=None, height=dp(48)))

        ligne = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        self.champ = TextInput(hint_text="Verbe à l'infinitif (ex. : manger)",
                               multiline=False, font_size=sp(18), write_tab=False)
        self.champ.bind(on_text_validate=self.lancer)
        ligne.add_widget(self.champ)
        ligne.add_widget(Button(text="Conjuguer", size_hint_x=None, width=dp(120),
                                on_release=self.lancer))
        racine.add_widget(ligne)

        self.liste = GridLayout(cols=1, spacing=dp(10), size_hint_y=None)
        self.liste.bind(minimum_height=self.liste.setter("height"))
        defil = ScrollView()
        defil.add_widget(self.liste)
        racine.add_widget(defil)

        self._message("Tapez un verbe à l'infinitif puis appuyez sur « Conjuguer ».\n"
                      "Exemples : manger, finir, vendre, être, aller, prendre…")
        return racine

    def _message(self, texte):
        self.liste.clear_widgets()
        lab = Label(text=texte, size_hint_y=None, halign="center", valign="middle",
                    font_size=sp(16), color=(0.75, 0.78, 0.85, 1))
        lab.bind(width=lambda w, v: setattr(w, "text_size", (v, None)))
        lab.bind(texture_size=lambda w, s: setattr(w, "height", s[1] + dp(20)))
        self.liste.add_widget(lab)

    def lancer(self, *_):
        try:
            inf, m, temps = conjuguer(self.champ.text)
        except ValueError as e:
            self._message(str(e))
            return
        self.liste.clear_widgets()
        entete = ["[b]%s[/b]" % inf,
                  "Participe passé : %s  (auxiliaire %s)" % (m["pp"], m["aux"])]
        if m.get("note"):
            entete.append(m["note"])
        self.liste.add_widget(Carte("Verbe", entete))
        for titre, lignes in temps:
            self.liste.add_widget(Carte(titre, lignes))


if __name__ == "__main__":
    ConjugaisonApp().run()
