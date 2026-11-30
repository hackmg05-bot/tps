# TP 1 - Prise en main : moyenne pondérée d'un module.

# 1. Les données : chaque variable est une étiquette collée sur une valeur.
module = "Programmation Python"
note_cc = 13.5
note_projet = 16
note_examen = 11

# 2. Les poids du cours (20 %, 20 %, 60 %) et le seuil de validation.
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
SEUIL_VALIDATION = 10

# 3. Le calcul de la moyenne pondérée.
moyenne = (
    note_cc * POIDS_CC
    + note_projet * POIDS_PROJET
    + note_examen * POIDS_EXAMEN
)

# 4. La décision : validé si la moyenne atteint 10.
if moyenne >= SEUIL_VALIDATION:
    decision = "validé"
else:
    decision = "non validé"

# 5. L'affichage avec des f-strings.
print(f"Module : {module}")
print(f"Moyenne pondérée : {moyenne:.2f} / 20")
print(f"Le module est {decision}.")