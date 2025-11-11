import pandas as pd
data = pd.read_csv("ventes.csv")

# Calcul du total
data["Total"] = data["Quantité"] * data["Prix_unitaire"]

# Afficher le produit le plus vendu
print(data.groupby("Produit")["Total"].sum().sort_values(ascending=False))

# Visualisation
import matplotlib.pyplot as plt
data.groupby("Produit")["Total"].sum().plot(kind="bar")
plt.title("Ventes totales par produit")
plt.show()
