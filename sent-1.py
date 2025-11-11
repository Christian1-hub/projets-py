from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer

from sent import labels

# Etablir les phrases + etiquettes

texts =[
    "J'adore ce film","Ce film est tres agreable","Tres bon film",
    "Je deteste ce film","Ce film est horrible","Tres mauvais film"
]
labels = ["positif","positif","positif","negatif","negatif","negatif"]

#Tranformer les textes en vecteurs ( nombres)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

#Creer et entrainer le modele
model = MultinomialNB()
model.fit(X, labels)

#Tester L'IA

while(True):
    phrase = input("\n Entrer une phrase (ou exit pour quitter):")
    if phrase.lower() == "exit":
        break

    X_text = vectorizer.transform(phrase)
    prediction = model.predict(X_text)[0]
    print("Sentiment predit:","positif" if prediction == 1 else "negatif" )