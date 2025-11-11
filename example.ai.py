from sklearn.linear_model import LinearRegression

# Étape 1 : Données d’entraînement
# [heures d’étude, taux de participation en classe]
X = [
    [1, 20],   # Étudiant 1
    [2, 40],   # Étudiant 2
    [3, 60],   # Étudiant 3
    [4, 80],   # Étudiant 4
    [5, 100],  # Étudiant 5
]

# Notes obtenues
y = [30, 45, 60, 75, 90]

# Étape 2 : Créer le modèle
model = LinearRegression()

# Étape 3 : Entraîner le modele
model.fit(X,y)

# Étape 4 : Tester le modèle
print("=== IA de prédiction des notes ===")
heures = float(input("Combien d'heures d'étude par jour ? "))
participation = float(input("Quel est ton taux de participation (%) ? "))

prediction = model.predict([[heures, participation]])[0]
print(f"Ta note probable est : {prediction:.2f} / 100")
