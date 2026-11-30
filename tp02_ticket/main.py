# TP 2 - Ticket de caisse d'une boutique (un seul article).

# --- Constantes ---
BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE_POURCENT = 5  # remise client fidèle : 5 %
LARGEUR = 36

# --- Partie A : saisie ---
# strip() enlève les espaces autour, title() met une majuscule à chaque mot.
client = input("Nom du client : ").strip().title()
# upper() met tout en majuscules.
article = input("Nom de l'article : ").strip().upper()
# int() transforme le texte saisi en nombre entier.
prix_unitaire = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))

# --- Partie B : calculs ---
montant_brut = prix_unitaire * quantite
# On choisit // (division entière) : le résultat est un nombre entier de francs,
# et il n'y a aucune erreur d'arrondi comme avec les décimaux.
remise = montant_brut * TAUX_REMISE_POURCENT // 100
net_a_payer = montant_brut - remise

# --- Partie C : affichage ---
# :^36 centre, :<20 aligne à gauche sur 20 signes, :>15 aligne à droite sur 15 signes.
print()
print("=" * LARGEUR)
print(f"{BOUTIQUE:^{LARGEUR}}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"{'Article':<20}: {article}")
print(f"{'Prix unitaire':<20}:{f'{prix_unitaire} FCFA':>15}")
print(f"{'Quantité':<20}:{quantite:>10}")
print(f"{'Montant brut':<20}:{f'{montant_brut} FCFA':>15}")
print(f"{f'Remise ({TAUX_REMISE_POURCENT} %)':<20}:{f'{remise} FCFA':>15}")
print("-" * LARGEUR)
print(f"{'NET À PAYER':<20}:{f'{net_a_payer} FCFA':>15}")
print("=" * LARGEUR)
print(f"{'Jazakoumoullahou Khayran !':^{LARGEUR}}")