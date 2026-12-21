import pandas as pd

lecteurs = pd.read_csv("lecteurs.csv")
emprunts = pd.read_csv("emprunts.csv")
livres = pd.read_csv("livres.csv")

print(lecteurs.head, emprunts.head, livres.head)