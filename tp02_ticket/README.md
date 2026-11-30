# TP 2 - Ticket de caisse

## Q5 : saisir 850,5 pour le prix
(recopie la dernière ligne de TON message d'erreur)
int() refuse un texte qui n'est pas un entier : ValueError.

## Q6 : retirer int() autour de la quantité
(à tester toi-même) Le programme plante à la ligne du calcul
prix_unitaire * quantite avec un TypeError, car la quantité est restée du texte.
Python ne vérifie le type qu'au moment d'utiliser la valeur.