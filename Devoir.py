import mysql.connector
from mysql.connector import Error
from datetime import datetime


class ElectionDB:
    def __init__(self, host='localhost', database='election_db', user='root', password=''):
        """Initialiser la connexion à la base de données"""
        self.host = host
        self.database = database
        self.user = user
        self.password = password
        self.connection = None

    def connect(self):
        """Établir la connexion à MySQL"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password
            )
            if self.connection.is_connected():
                print(f"✓ Connecté à MySQL - Base de données: {self.database}")
                return True
        except Error as e:
            print(f"✗ Erreur de connexion: {e}")
            return False

    def disconnect(self):
        """Fermer la connexion"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("✓ Connexion fermée")

    # ==================== GESTION DES CANDIDATS ====================

    def ajouter_candidat(self, nom, prenom, parti_politique, programme):
        """Ajouter un nouveau candidat"""
        try:
            cursor = self.connection.cursor()
            query = """INSERT INTO Candidat (nom, prenom, parti_politique, programme) 
                      VALUES (%s, %s, %s, %s)"""
            cursor.execute(query, (nom, prenom, parti_politique, programme))
            self.connection.commit()
            print(f"✓ Candidat ajouté: {prenom} {nom} - ID: {cursor.lastrowid}")
            return cursor.lastrowid
        except Error as e:
            print(f"✗ Erreur ajout candidat: {e}")
            return None
        finally:
            cursor.close()

    def lister_candidats(self):
        """Lister tous les candidats"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM Candidat")
            candidats = cursor.fetchall()

            print("\n=== LISTE DES CANDIDATS ===")
            for c in candidats:
                print(f"ID: {c['id_candidat']} | {c['prenom']} {c['nom']} | Parti: {c['parti_politique']}")

            return candidats
        except Error as e:
            print(f"✗ Erreur: {e}")
            return []
        finally:
            cursor.close()

    # ==================== GESTION DES ÉLECTEURS ====================

    def ajouter_electeur(self, nom, prenom, date_naissance, adresse, numero_cni):
        """Ajouter un nouvel électeur"""
        try:
            cursor = self.connection.cursor()
            query = """INSERT INTO Electeur (nom, prenom, date_naissance, adresse, numero_cni) 
                      VALUES (%s, %s, %s, %s, %s)"""
            cursor.execute(query, (nom, prenom, date_naissance, adresse, numero_cni))
            self.connection.commit()
            print(f"✓ Électeur ajouté: {prenom} {nom} - ID: {cursor.lastrowid}")
            return cursor.lastrowid
        except Error as e:
            print(f"✗ Erreur ajout électeur: {e}")
            return None
        finally:
            cursor.close()

    def lister_electeurs(self):
        """Lister tous les électeurs"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM Electeur")
            electeurs = cursor.fetchall()

            print("\n=== LISTE DES ÉLECTEURS ===")
            for e in electeurs:
                print(f"ID: {e['id_electeur']} | {e['prenom']} {e['nom']} | CNI: {e['numero_cni']}")

            return electeurs
        except Error as e:
            print(f"✗ Erreur: {e}")
            return []
        finally:
            cursor.close()

    # ==================== GESTION DES VOTES ====================

    def enregistrer_vote(self, id_electeur, id_candidat, date_vote=None):
        """Enregistrer un vote"""
        try:
            if date_vote is None:
                date_vote = datetime.now()

            # Vérifier si l'électeur a déjà voté
            cursor = self.connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM Vote WHERE id_electeur = %s", (id_electeur,))
            if cursor.fetchone()[0] > 0:
                print(f"✗ Cet électeur (ID: {id_electeur}) a déjà voté!")
                return None

            # Enregistrer le vote
            query = """INSERT INTO Vote (id_electeur, id_candidat, date_vote) 
                      VALUES (%s, %s, %s)"""
            cursor.execute(query, (id_electeur, id_candidat, date_vote))
            self.connection.commit()
            print(f"✓ Vote enregistré: Électeur {id_electeur} → Candidat {id_candidat}")
            return cursor.lastrowid
        except Error as e:
            print(f"✗ Erreur enregistrement vote: {e}")
            return None
        finally:
            cursor.close()

    # ==================== RÉSULTATS ET STATISTIQUES ====================

    def resultats_election(self):
        """Afficher les résultats de l'élection"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT 
                    c.id_candidat,
                    c.nom,
                    c.prenom,
                    c.parti_politique,
                    COUNT(v.id_vote) as nombre_votes,
                    ROUND(COUNT(v.id_vote) * 100.0 / (SELECT COUNT(*) FROM Vote), 2) as pourcentage
                FROM Candidat c
                LEFT JOIN Vote v ON c.id_candidat = v.id_candidat
                GROUP BY c.id_candidat
                ORDER BY nombre_votes DESC
            """
            cursor.execute(query)
            resultats = cursor.fetchall()

            print("\n" + "=" * 60)
            print("           RÉSULTATS DE L'ÉLECTION")
            print("=" * 60)

            for i, r in enumerate(resultats, 1):
                print(f"{i}. {r['prenom']} {r['nom']} ({r['parti_politique']})")
                print(f"   Votes: {r['nombre_votes']} ({r['pourcentage']}%)")
                print("-" * 60)

            # Total des votes
            cursor.execute("SELECT COUNT(*) as total FROM Vote")
            total = cursor.fetchone()['total']
            print(f"\nTotal des votes exprimés: {total}")

            return resultats
        except Error as e:
            print(f"✗ Erreur: {e}")
            return []
        finally:
            cursor.close()

    def taux_participation(self):
        """Calculer le taux de participation"""
        try:
            cursor = self.connection.cursor(dictionary=True)

            cursor.execute("SELECT COUNT(*) as total_electeurs FROM Electeur")
            total_electeurs = cursor.fetchone()['total_electeurs']

            cursor.execute("SELECT COUNT(*) as total_votes FROM Vote")
            total_votes = cursor.fetchone()['total_votes']

            if total_electeurs > 0:
                taux = (total_votes / total_electeurs) * 100
                print(f"\n=== TAUX DE PARTICIPATION ===")
                print(f"Électeurs inscrits: {total_electeurs}")
                print(f"Votes exprimés: {total_votes}")
                print(f"Taux de participation: {taux:.2f}%")
                return taux
            else:
                print("Aucun électeur inscrit")
                return 0
        except Error as e:
            print(f"✗ Erreur: {e}")
            return 0
        finally:
            cursor.close()


# ==================== EXEMPLE D'UTILISATION ====================

def main():
    # Créer une instance et se connecter
    db = ElectionDB(host='localhost', database='election_db', user='root', password='votre_password')

    if not db.connect():
        return

    try:
        # Ajouter des candidats
        print("\n--- AJOUT DES CANDIDATS ---")
        c1 = db.ajouter_candidat("Dupont", "Jean", "Parti A", "Programme économique")
        c2 = db.ajouter_candidat("Martin", "Marie", "Parti B", "Programme social")
        c3 = db.ajouter_candidat("Durand", "Pierre", "Parti C", "Programme écologique")

        # Lister les candidats
        db.lister_candidats()

        # Ajouter des électeurs
        print("\n--- AJOUT DES ÉLECTEURS ---")
        e1 = db.ajouter_electeur("Doe", "John", "1990-05-15", "123 Rue de la Paix", "CNI001")
        e2 = db.ajouter_electeur("Smith", "Alice", "1985-08-20", "456 Avenue Victor Hugo", "CNI002")
        e3 = db.ajouter_electeur("Brown", "Bob", "1992-12-10", "789 Boulevard Liberté", "CNI003")

        # Lister les électeurs
        db.lister_electeurs()

        # Enregistrer des votes
        print("\n--- ENREGISTREMENT DES VOTES ---")
        db.enregistrer_vote(e1, c1)
        db.enregistrer_vote(e2, c2)
        db.enregistrer_vote(e3, c1)

        # Tentative de vote en double (sera rejeté)
        db.enregistrer_vote(e1, c2)

        # Afficher les résultats
        db.resultats_election()

        # Afficher le taux de participation
        db.taux_participation()

    finally:
        # Fermer la connexion
        db.disconnect()


if __name__ == "__main__":
    main()