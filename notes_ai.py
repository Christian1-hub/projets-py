from sklearn.linear_model import LinearRegression

#Etape 1 : Donnees d'entrainement
#[heures d'etudes , taux de participation en classe]

X = [
    [1, 20],
    [2, 40],
    [3, 60],
    [4, 80],
    [5, 100],
]

#Notes obtenues

y = [30, 45, 60, 75, 90]

#Etape 2 : Creer le modele
model = LinearRegression()

#Etape 3 : Entrainer le modele
model.fit(X,y)

#Etape 4 : Tester l'IA

print("--IA DE PREDICTION DES NOTES")
heures = float(input("Entrer votre nombre d'heures d'etude par jour : "))
participation = float(input("Quelle est votre taux de participations par jour : "))

prediction = model.predict([[heures,participation]])[0]

print(f"Ta note probable est : {prediction:.2f} /100")


