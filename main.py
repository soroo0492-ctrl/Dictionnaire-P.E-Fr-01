themes = {
    "Générale":                  {"couleur": "\033[94m", "icone": "🌍", "fond": "images/fonds/generale.jpg"},
    "Exploration / Recherche":   {"couleur": "\033[92m", "icone": "🔍", "fond": "images/fonds/exploration.jpg"},
    "Exploitation":              {"couleur": "\033[93m", "icone": "🛠️", "fond": "images/fonds/exploitation.jpg"},
    "Traitement":                {"couleur": "\033[91m", "icone": "🏭", "fond": "images/fonds/traitement.jpg"},
    "Stockage et Distribution":  {"couleur": "\033[96m", "icone": "🛢️", "fond": "images/fonds/stockage_distribution.jpg"},
    "Cadre Juridique":           {"couleur": "\033[95m", "icone": "⚖️", "fond": "images/fonds/cadre_juridique.jpg"},
}

# Une fiche = un mot + une catégorie.
# Un même mot peut donc avoir plusieurs fiches, une par catégorie.
mots = [
    # --- EXPLORATION / RECHERCHE ---
    {"id": "EXP-001", "fr": "prospection sismique", "en": "seismic survey", "categorie": "Exploration / Recherche", "type": "expression",
     "synonymes": ["sismique"], "definition_fr": "Technique qui envoie des ondes dans le sol pour photographier le sous-sol.",
     "explication_fr": "Les ondes rebondissent sur les couches de roche. On dessine ainsi une image du sous-sol et on repère où le pétrole peut être piégé, avant de forer.",
     "exemple_fr": "La prospection sismique a révélé une structure prometteuse.", "note": "",
     "mots_lies": ["gisement", "forage"], "image": "", "audio": ""},
    {"id": "EXP-002", "fr": "gisement", "en": "reservoir / deposit", "categorie": "Exploration / Recherche", "type": "mot",
     "synonymes": [], "definition_fr": "Accumulation naturelle de pétrole ou de gaz sous terre.",
     "explication_fr": "Le pétrole est piégé dans les pores d'une roche, sous une couche imperméable qui l'empêche de remonter à la surface.",
     "exemple_fr": "Un nouveau gisement a été découvert au large des côtes.", "note": "",
     "mots_lies": ["prospection sismique", "forage"], "image": "", "audio": ""},
    {"id": "EXP-003", "fr": "forage", "en": "exploratory drilling", "categorie": "Exploration / Recherche", "type": "mot",
     "synonymes": ["forage d'exploration"], "definition_fr": "Premier forage creusé pour vérifier s'il y a vraiment du pétrole.",
     "explication_fr": "C'est le moment de vérité : la sismique donne des indices, seul le forage confirme. S'il ne trouve rien, on parle de puits sec.",
     "exemple_fr": "Le forage d'exploration a confirmé la présence de gaz.", "note": "Ici, on cherche. En Exploitation, on produit.",
     "mots_lies": ["gisement", "puits"], "image": "", "audio": ""},

    # --- EXPLOITATION ---
    {"id": "EXPL-001", "fr": "forage", "en": "drilling", "categorie": "Exploitation", "type": "mot",
     "synonymes": ["forage de développement"], "definition_fr": "Action de creuser un puits pour produire le pétrole d'un gisement connu.",
     "explication_fr": "Un trépan tourne et broie la roche, pendant que la boue de forage refroidit l'outil et remonte les débris. On fore plusieurs puits pour vider le gisement.",
     "exemple_fr": "Le forage du puits a duré 45 jours.", "note": "Ici, on produit. En Exploration, on cherche.",
     "mots_lies": ["puits", "plateforme pétrolière"], "image": "", "audio": ""},
    {"id": "EXPL-002", "fr": "puits", "en": "well", "categorie": "Exploitation", "type": "mot",
     "synonymes": [], "definition_fr": "Trou foré dans le sol pour produire du pétrole ou du gaz.",
     "explication_fr": "Un puits peut descendre à plusieurs kilomètres. Il est tapissé de tubes en acier cimentés pour le protéger.",
     "exemple_fr": "Ce puits produit 500 barils par jour.", "note": "",
     "mots_lies": ["forage", "gisement"], "image": "", "audio": ""},
    {"id": "EXPL-003", "fr": "plateforme pétrolière", "en": "oil platform", "categorie": "Exploitation", "type": "expression",
     "synonymes": ["plateforme offshore"], "definition_fr": "Installation en mer pour forer et produire du pétrole.",
     "explication_fr": "Les équipes y vivent plusieurs semaines. Elle peut être posée sur le fond marin ou flotter.",
     "exemple_fr": "La plateforme pétrolière est à 80 km des côtes.", "note": "",
     "mots_lies": ["forage", "puits"], "image": "", "audio": ""},

    # --- TRAITEMENT ---
    {"id": "TRA-001", "fr": "pétrole brut", "en": "crude oil", "categorie": "Traitement", "type": "expression",
     "synonymes": ["brut"], "definition_fr": "Pétrole tel qu'il sort du puits, avant traitement.",
     "explication_fr": "C'est un mélange d'hydrocarbures, d'eau et de gaz. Il doit d'abord être séparé, puis raffiné, avant de servir de carburant.",
     "exemple_fr": "Le prix du pétrole brut est fixé en dollars par baril.", "note": "",
     "mots_lies": ["raffinage", "raffinerie"], "image": "", "audio": ""},
    {"id": "TRA-002", "fr": "raffinage", "en": "refining", "categorie": "Traitement", "type": "mot",
     "synonymes": [], "definition_fr": "Traitement du pétrole brut pour obtenir des produits utilisables.",
     "explication_fr": "Le brut est chauffé et séparé en essence, gasoil, kérosène et bitume selon la température d'ébullition de chacun.",
     "exemple_fr": "Le raffinage transforme le brut en essence et en gasoil.", "note": "",
     "mots_lies": ["pétrole brut", "raffinerie"], "image": "", "audio": ""},
    {"id": "TRA-003", "fr": "raffinerie", "en": "refinery", "categorie": "Traitement", "type": "mot",
     "synonymes": [], "definition_fr": "Usine où l'on raffine le pétrole brut.",
     "explication_fr": "On y reconnaît les grandes tours de distillation et les cheminées. Elle fonctionne jour et nuit, sans s'arrêter.",
     "exemple_fr": "La raffinerie traite 100 000 barils par jour.", "note": "",
     "mots_lies": ["raffinage", "stockage"], "image": "", "audio": ""},

    # --- STOCKAGE ET DISTRIBUTION ---
    {"id": "STO-001", "fr": "stockage", "en": "storage", "categorie": "Stockage et Distribution", "type": "mot",
     "synonymes": [], "definition_fr": "Conservation du pétrole ou des produits pétroliers dans des réservoirs.",
     "explication_fr": "Les grands réservoirs cylindriques, appelés bacs, gardent le brut ou l'essence en attendant le transport ou la vente.",
     "exemple_fr": "Le stockage stratégique couvre 30 jours de consommation.", "note": "",
     "mots_lies": ["oléoduc", "raffinerie"], "image": "", "audio": ""},
    {"id": "STO-002", "fr": "oléoduc", "en": "pipeline", "categorie": "Stockage et Distribution", "type": "mot",
     "synonymes": ["pipeline"], "definition_fr": "Tuyau qui transporte le pétrole sur de longues distances.",
     "explication_fr": "Pour le gaz, on dit gazoduc. C'est le moyen le moins cher de transporter de grandes quantités.",
     "exemple_fr": "L'oléoduc relie le champ pétrolier au port d'exportation.", "note": "Oléoduc = pétrole, gazoduc = gaz.",
     "mots_lies": ["stockage", "station-service"], "image": "", "audio": ""},
    {"id": "STO-003", "fr": "station-service", "en": "gas station / petrol station", "categorie": "Stockage et Distribution", "type": "expression",
     "synonymes": ["station essence"], "definition_fr": "Point de vente de carburant pour les véhicules.",
     "explication_fr": "C'est le bout de la chaîne : après l'exploration, l'exploitation, le traitement et le stockage, le produit arrive au consommateur.",
     "exemple_fr": "La station-service est ouverte 24h sur 24.", "note": "Faux ami : essence = gasoline (US) / petrol (UK), pas essence en anglais.",
     "mots_lies": ["stockage", "oléoduc"], "image": "", "audio": ""},

    # --- CADRE JURIDIQUE ---
    {"id": "JUR-001", "fr": "permis d'exploration", "en": "exploration licence", "categorie": "Cadre Juridique", "type": "expression",
     "synonymes": ["licence d'exploration"], "definition_fr": "Autorisation officielle de chercher du pétrole sur une zone donnée.",
     "explication_fr": "Le sous-sol appartient en général à l'État. Une compagnie ne peut pas forer sans autorisation, limitée dans le temps et sur une surface précise.",
     "exemple_fr": "La compagnie a obtenu un permis d'exploration de 3 ans.", "note": "",
     "mots_lies": ["concession", "contrat de partage de production"], "image": "", "audio": ""},
    {"id": "JUR-002", "fr": "concession", "en": "concession", "categorie": "Cadre Juridique", "type": "mot",
     "synonymes": [], "definition_fr": "Droit accordé par l'État d'exploiter un gisement pendant une durée fixée.",
     "explication_fr": "En échange, la compagnie paie des redevances et des taxes à l'État. À la fin, les installations reviennent souvent à l'État.",
     "exemple_fr": "La concession arrive à expiration dans 5 ans.", "note": "",
     "mots_lies": ["permis d'exploration", "contrat de partage de production"], "image": "", "audio": ""},
    {"id": "JUR-003", "fr": "contrat de partage de production", "en": "production sharing contract", "categorie": "Cadre Juridique", "type": "expression",
     "synonymes": ["CPP", "PSC"], "definition_fr": "Contrat où l'État et la compagnie se partagent le pétrole produit.",
     "explication_fr": "La compagnie finance la recherche et l'exploitation, récupère d'abord ses coûts en pétrole, puis le reste est partagé avec l'État.",
     "exemple_fr": "Le contrat de partage de production prévoit 60% pour l'État.", "note": "Abréviation anglaise : PSC.",
     "mots_lies": ["concession", "permis d'exploration"], "image": "", "audio": ""},
]
import unicodedata
import difflib
from datetime import date
import flet as ft

def normaliser(texte):
    texte = unicodedata.normalize("NFD", texte.lower().strip())
    return "".join(c for c in texte if unicodedata.category(c) != "Mn")

def main(page: ft.Page):
    page.title = "Dictionnaire Pétrole & Énergie"
    page.scroll = ft.ScrollMode.AUTO
    contenu = ft.Column()

    def afficher(elements):
        contenu.controls = elements
        page.update()

    def titre(texte):
        return ft.Text(texte, size=20, weight=ft.FontWeight.BOLD)

    def liste(fiches, retour):
        return [ft.ListTile(
            title=ft.Text(f"{m['fr']} ({m['en']})"),
            subtitle=ft.Text(f"{themes[m['categorie']]['icone']} {m['categorie']}"),
            on_click=lambda e, m=m: fiche(m, retour),
        ) for m in fiches]

    def accueil():
        jour = mots[date.today().toordinal() % len(mots)]
        boutons = [ft.Button(f"{t['icone']} {nom}",
                             on_click=lambda e, n=nom: categorie(n))
                   for nom, t in themes.items()]
        afficher([titre("⛽ Dictionnaire Pétrole & Énergie"),
                  ft.Text("⭐ Mot du jour"), *liste([jour], accueil),
                  *boutons])

    def categorie(nom):
        fiches = [m for m in mots
                  if nom == "Générale" or m["categorie"] == nom]
        fiches.sort(key=lambda m: normaliser(m["fr"]))
        afficher([ft.TextButton("← Retour", on_click=lambda e: accueil()),
                  titre(nom), *liste(fiches, lambda: categorie(nom))])

    def fiche(m, retour):
        elements = [
            ft.TextButton("← Retour", on_click=lambda e: retour()),
            titre(f"{m['fr'].upper()} → {m['en']}"),
            ft.Text(f"{themes[m['categorie']]['icone']} {m['categorie']}"),
            ft.Text("Définition : " + m["definition_fr"]),
            ft.Text("Explication : " + m["explication_fr"]),
            ft.Text("Exemple : " + m["exemple_fr"]),
        ]
        if m["note"]:
            elements.append(ft.Text("💡 " + m["note"]))
        if m["mots_lies"]:
            elements.append(ft.Text("Mots liés : " + ", ".join(m["mots_lies"])))
        afficher(elements)

    def rechercher(e):
        q = normaliser(saisie.value)
        if not q:
            accueil()
            return
        trouves = [m for m in mots
                   if q in normaliser(m["fr"]) or q in normaliser(m["en"])
                   or q in [normaliser(s) for s in m["synonymes"]]]
        elements = [ft.TextButton("← Retour", on_click=lambda e: accueil())]
        if trouves:
            elements += liste(trouves, lambda: rechercher(None))
        else:
            noms = list({normaliser(m["fr"]) for m in mots})
            proches = difflib.get_close_matches(q, noms, n=3, cutoff=0.5)
            elements.append(ft.Text("Mot introuvable. " + (
                "Essayez : " + ", ".join(proches) if proches else "")))
        afficher(elements)

    saisie = ft.TextField(label="Chercher un mot (FR ou EN)", on_submit=rechercher)
    page.add(ft.SafeArea(content=ft.Column(
        [saisie, ft.Button("Chercher", on_click=rechercher), contenu])))
    accueil()

ft.run(main)
        
