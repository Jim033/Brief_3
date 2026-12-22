import pandas as pd

lecteurs = pd.read_csv("lecteurs.csv")
emprunts = pd.read_csv("emprunts.csv")
livres = pd.read_csv("livres.csv")

# print(lecteurs.head, emprunts.head, livres.head)

# 1. Combien de lecteurs sont inscrits au total ?

# print(len(lecteurs))

# 2. Combien d'emprunts on été réalisés en tout ?

# print(len(emprunts))

# 3. Combien d'emprunts chaque lecteur a réalisés

# Je suis partit de la table lecteurs, j'ai join la table emprunts, groupé par nom et lecteurs_id, la fonction count pour compter et j'ai trier par du plus grand au plus petit

resultat = (
    lecteurs.merge(emprunts, left_on="id", right_on="lecteur_id")
    .groupby("nom")["lecteur_id"]
    .count()
    .sort_values(ascending=False)
)
print(resultat)

# 4. Quels lecteurs ont emprunté plus de 3 livres ?

print(resultat[resultat > 3])

# 5. Pour chaque genre, combien d'exemplaires la médiathèque possède-t-elle au total ?

nb_exemplaires = livres.groupby("genre")["nombre_exemplaires"].sum()
print(nb_exemplaires)

# 6. Quelle est la durée moyenne d'un emprunt (en jours), parmi ceux déjà rendus ?

# Je convertis les dates pour pouvoir calculer avec, je soustrait date de retour et date d'emprunts
emprunts["duree"] = pd.to_datetime(emprunts["date_retour"]) - pd.to_datetime(emprunts["date_emprunt"])

# Je calcule la moyenne
duree_emprunts = emprunts["duree"].dt.days.mean()
print(duree_emprunts)

# 7 Quelle est la durée moyenne d'emprunt, lecteur par lecteur (parmi les emprunts déjà rendus) ?

# Je créer la colonne avec le nombre de jour
emprunts["duree_jours"] = emprunts["duree"].dt.days

# Je créer un variable qui part de la table lecteur qui va joindre la table emprunts, je vais grouper par nom et durée de jours et faire la moyenne
duree_par_lecteur = (
    lecteurs.merge(emprunts, left_on="id", right_on="lecteur_id")
    .groupby(["nom"])["duree_jours"]
    .mean()
)

print(duree_par_lecteur)

# 8 Classer les lecteurs du plus actif (le plus d'emprunts) au moins actif.

# Je créer une variable qui part de la table lecteurs qui va joindre la table emprunts
# Je groupe par nom et date d'emprunts*
# Je calcule le pour savoir combien il y a eu d'emprunts par personne
# Je classe du plus actif au moins actif
class_lecteur = (
    lecteurs.merge(emprunts, left_on="id", right_on="lecteur_id")
    .groupby("nom")["date_emprunt"]
    .count()
    .sort_values(ascending=False)
)

print(class_lecteur)
