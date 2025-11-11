
from sklearn import tree

# Étape 1 : Données d'entraînement
# [poids (g), texture (1 = lisse, 0 = rugueuse)]
X = [
    [150, 1],  # pomme
    [170, 1],  # pomme
    [140, 0],  # orange
    [130, 0],  # orange
]

# Étiquettes (1 = pomme, 0 = orange)
y = [1, 1, 0, 0]

# Étape 2 : Créer le modèle (arbre de décision)
clf = tree.DecisionTreeClassifier()

# Étape 3 : Entraîner l’IA
clf = clf.fit(X, y)

# Étape 4 : Tester l’IA
poids = float(input("Entrez le poids du fruit (en g) : "))
texture_input = input("La texture est-elle lisse ? (oui/non) : ")

texture = 1 if texture_input.lower() == "oui" else 0

prediction = clf.predict([[poids, texture]])

# Étape 5 : Résultat
if prediction == 1:
    print("C'est probablement une 🍎 pomme !")
else:
    print("C'est probablement une 🍊 orange !")

