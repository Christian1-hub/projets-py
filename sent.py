from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB


#Etape 1 : Donnees d'entrainement : phrases + etiquettes
texts = [
    "J'adore ce film", " ce film est agreable", "C'est un bon film",
    "Je deteste ce film","ce film est horrible","Tres mauvais film"
]

labels = ['positif','positif','positif','negatif','negatif','negatif']

#Etape 2 Transformer les textes en vecteurs (nombres)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

#Etape 3 : Creer et entrainer le modele
model = MultinomialNB()
model.fit(X, labels)

#Etape4 : Tester l'IA
while(True):
    phrase = input("\n Entrer un phrase (ou exit pour quitter) :")
    if phrase.lower() == "exit":
        break

    X_test = vectorizer.transform([phrase])
    prediction = model.predict(X_test)[0]
    print("Sentiment predit: ","positif" if prediction == 'positif' else "negatif" )