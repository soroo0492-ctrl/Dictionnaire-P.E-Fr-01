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

import time
import unicodedata
import difflib
from datetime import datemain.py

JAUNE, CYAN, VERT, GRAS, RESET = "\033[93m", "\033[96m", "\033[92m", "\033[1m", "\033[0m"

def normaliser(texte):
    texte = unicodedata.normalize("NFD", texte.lower().strip())
    return "".join(c for c in texte if unicodedata.category(c) != "Mn")

def autres_categories(mot):
    return [m["categorie"] for m in mots if m["fr"] == mot["fr"] and m["categorie"] != mot["categorie"]]

def afficher_bienvenue():
    print(f"{JAUNE}{'=' * 55}{RESET}")
    print(f"{GRAS}{CYAN}        ⛽  DICTIONNAIRE PÉTROLE & ÉNERGIE  ⚡{RESET}")
    print(f"{GRAS}              Français  <->  English{RESET}")
    print(f"{JAUNE}{'=' * 55}{RESET}")
    time.sleep(0.5)
    print(f"\n{VERT}Bienvenue !{RESET}")
    print("Le vocabulaire du pétrole, du gaz et de l'énergie,")
    print("expliqué simplement, en français et en anglais.")
    print("100% hors-ligne, partout, même sur le terrain.\n")
    mot_du_jour = mots[date.today().toordinal() % len(mots)]
    print(f"{GRAS}⭐ Mot du jour : {mot_du_jour['fr']} ({mot_du_jour['en']}){RESET}")
    print(f"   {mot_du_jour['definition_fr']}\n")
    print(f"{CYAN}Exemples à essayer : forage, oleoduc, CPP{RESET}")
    print(f"{JAUNE}{'-' * 55}{RESET}\n")

def afficher_resultat(mot):
    theme = themes[mot["categorie"]]
    print(f"\n{theme['couleur']}{'=' * 55}{RESET}")
    print(f"{GRAS}{mot['fr'].upper()}  ->  {mot['en']}{RESET}   ({mot['type']})")
    print(f"Catégorie : {theme['icone']} {mot['categorie']}")
    autres = autres_categories(mot)
    if autres:
        print(f"Aussi dans : {', '.join(autres)}")
    print(f"\nDéfinition : {mot['definition_fr']}")
    print(f"\nExplication : {mot['explication_fr']}")
    print(f"\nExemple : \"{mot['exemple_fr']}\"")
    if mot["note"]:
        print(f"\n💡 {mot['note']}")
    if mot["mots_lies"]:
        print(f"\nMots liés : {', '.join(mot['mots_lies'])}")
    print(f"{theme['couleur']}{'=' * 55}{RESET}")
    input("\nAppuie sur Entrée pour revenir en arrière...")

def choisir_dans_menu(resultats, titre):
    print(f"\n{titre}")
    for i, mot in enumerate(resultats, start=1):
        print(f"{i}. {mot['fr']} ({mot['en']}) - {themes[mot['categorie']]['icone']} {mot['categorie']}")
    print("0. Retour")
    choix = input("\nClique sur un numéro : ").strip()
    if choix.isdigit() and 1 <= int(choix) <= len(resultats):
        afficher_resultat(resultats[int(choix) - 1])

def rechercher(texte, liste_mots):
    recherche = normaliser(texte)

    exacts = [m for m in liste_mots
              if normaliser(m["fr"]) == recherche
              or recherche in [normaliser(s) for s in m["synonymes"]]]
    if len(exacts) == 1:
        afficher_resultat(exacts[0])
        return
    if len(exacts) > 1:
        choisir_dans_menu(exacts, f"« {texte} » existe dans {len(exacts)} catégories, choisis le contexte :")
        return

    partiels = [m for m in liste_mots if recherche in normaliser(m["fr"])]
    if partiels:
        choisir_dans_menu(partiels, "Plusieurs résultats, choisis :")
        return

    noms = list({m["fr"] for m in liste_mots})
    proches = difflib.get_close_matches(texte, noms, n=3, cutoff=0.5)
    if proches:
        print(f"Mot introuvable. Voulez-vous dire : {', '.join(proches)} ?")
    else:
        print("Mot introuvable dans le dictionnaire.")

def page_categorie(nom_categorie):
    if nom_categorie == "Générale":
        mots_categorie = sorted(mots, key=lambda m: normaliser(m["fr"]))
    else:
        mots_categorie = sorted([m for m in mots if m["categorie"] == nom_categorie],
                                key=lambda m: normaliser(m["fr"]))
    while True:
        theme = themes[nom_categorie]
        print(f"\n{theme['couleur']}{'=' * 55}")
        print(f"   {theme['icone']}  {nom_categorie.upper()}  {theme['icone']}")
        print(f"{'=' * 55}{RESET}")
        for i, mot in enumerate(mots_categorie, start=1):
            autres = autres_categories(mot)
            mention = f"  • aussi dans : {', '.join(autres)}" if autres and nom_categorie != "Générale" else ""
            print(f"{i}. {mot['fr']} ({mot['en']}){mention}")
        print("0. Retour")
        choix = input("\nClique sur un numéro, ou tape un mot à chercher : ").strip()
        if choix == "0":
            break
        elif choix.isdigit() and 1 <= int(choix) <= len(mots_categorie):
            afficher_resultat(mots_categorie[int(choix) - 1])
        else:
            rechercher(choix, mots_categorie)

def page_categories():
    categories = list(themes.keys())
    while True:
        print(f"\n{GRAS}--- Choisis une catégorie ---{RESET}")
        for i, categorie in enumerate(categories, start=1):
            if categorie == "Générale":
                nombre = len(mots)
            else:
                nombre = len([m for m in mots if m["categorie"] == categorie])
            print(f"{i}. {themes[categorie]['icone']} {categorie} ({nombre} fiches)")
        print("0. Retour à l'accueil")
        choix = input("\nClique sur un numéro, ou tape un mot à chercher : ").strip()
        if choix == "0":
            break
        elif choix.isdigit() and 1 <= int(choix) <= len(categories):
            page_categorie(categories[int(choix) - 1])
        else:
            rechercher(choix, mots)

while True:
    afficher_bienvenue()
    choix = input("Appuie sur Entrée pour continuer, ou tape 0 pour fermer : ").strip()
    if choix == "0":
        print("Au revoir !")
        break
    page_categories()
