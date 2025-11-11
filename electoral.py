import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# --- 1. Modèle de Données Global ---
# Liste spécifique des candidats
CANDIDATS_INITIAUX = ["Paul Biya", "Issa Tchiroma", "Maurice Kamto", "Cabral Libii"]

# Initialisation des votes à zéro pour cette liste
VOTES = {candidat: 0 for candidat in CANDIDATS_INITIAUX}
CANDIDATS = list(VOTES.keys())  # Assure que CANDIDATS est toujours la liste des clés de VOTES


# --- 2. Fonctions de Logique de Vote ---

def ajouter_nouveau_candidat(nom_candidat):
    """Ajoute un nouveau candidat avec 0 vote."""
    nom = nom_candidat.strip()
    if nom and nom not in VOTES:
        VOTES[nom] = 0
        CANDIDATS.append(nom)
        return True
    return False


def voter_pour_candidat(candidat_choisi):
    """Enregistre un vote pour le candidat donné."""
    if candidat_choisi in VOTES:
        VOTES[candidat_choisi] += 1
        return True
    return False


def obtenir_resultats_globaux():
    """Retourne le dictionnaire des votes."""
    return VOTES


def determiner_vainqueur():
    """Détermine le candidat avec le plus de votes."""
    if not VOTES or sum(VOTES.values()) == 0:
        return "Aucun vote enregistré pour le moment.", 0

    max_votes = -1
    vainqueurs = []

    # Trouver le max et gérer les égalités
    for candidat, votes in VOTES.items():
        if votes > max_votes:
            max_votes = votes
            vainqueurs = [candidat]
        elif votes == max_votes:
            vainqueurs.append(candidat)

    if len(vainqueurs) > 1 and max_votes > 0:
        return f"Égalité entre : {', '.join(vainqueurs)} avec {max_votes} votes chacun.", max_votes
    elif len(vainqueurs) == 1 and max_votes > 0:
        return f"Vainqueur : {vainqueurs[0]} avec {max_votes} votes.", max_votes
    else:
        return "Aucun vote enregistré pour le moment.", 0


# --- 3. Interface Tkinter (GUI) ---

class ElectionApp:
    def __init__(self, root):
        self.root = root
        root.title("Système de Vote Électronique - Candidats Africains")
        root.geometry("850x750")

        # Cadre principal
        main_frame = ttk.Frame(root, padding="15")
        main_frame.pack(fill='both', expand=True)

        # --- Cadre Ajout Candidat ---
        add_frame = ttk.LabelFrame(main_frame, text="✏️ Ajouter un Nouveau Candidat (Optionnel)", padding="10")
        add_frame.pack(pady=10, fill='x')

        ttk.Label(add_frame, text="Nom du Candidat :").pack(side=tk.LEFT, padx=5)
        self.new_candidat_entry = ttk.Entry(add_frame, width=40)
        self.new_candidat_entry.pack(side=tk.LEFT, padx=5, expand=True, fill='x')

        ttk.Button(add_frame, text="Ajouter", command=self.add_candidat).pack(side=tk.LEFT, padx=5)

        # --- Cadre Vote ---
        vote_frame = ttk.LabelFrame(main_frame, text="🗳️ Voter", padding="10")
        vote_frame.pack(pady=10, fill='x')

        ttk.Label(vote_frame, text="Sélectionnez un candidat pour voter :", font=("Arial", 12, "bold")).pack(pady=5)

        # Liste déroulante pour la sélection du candidat
        self.candidat_selectionne = tk.StringVar()
        self.candidat_dropdown = ttk.Combobox(vote_frame, textvariable=self.candidat_selectionne, state='readonly',
                                              width=50)
        self.candidat_dropdown.pack(pady=5, padx=10)
        self.update_candidat_list()  # Remplir la liste initiale

        ttk.Button(vote_frame, text="Voter pour ce Candidat", command=self.enregistrer_vote).pack(pady=10)

        # --- Cadre Résultats ---
        results_frame = ttk.LabelFrame(main_frame, text="📊 Résultats et Vainqueur", padding="10")
        results_frame.pack(pady=10, fill='x')

        self.total_votes_label = ttk.Label(results_frame, text="Total des votes : 0", font=("Arial", 12))
        self.total_votes_label.pack(pady=5)

        self.winner_label = ttk.Label(results_frame, text="Vainqueur : Aucun vote", font=("Arial", 14, "bold"),
                                      foreground="blue")
        self.winner_label.pack(pady=10)

        # --- Cadre Diagramme ---
        diagram_frame = ttk.LabelFrame(main_frame, text="📈 Répartition des Votes", padding="10")
        diagram_frame.pack(pady=10, fill='both', expand=True)

        # Création de la figure matplotlib
        self.figure, self.ax = plt.subplots(figsize=(6, 4), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.figure, master=diagram_frame)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # Mise à jour initiale
        self.update_results_display()

    def update_candidat_list(self):
        """Met à jour les options de la liste déroulante."""
        current_candidates = list(VOTES.keys())
        self.candidat_dropdown['values'] = current_candidates
        if current_candidates:
            # Sélectionner le premier candidat par défaut
            self.candidat_selectionne.set(current_candidates[0])
        else:
            self.candidat_selectionne.set("")

    def add_candidat(self):
        """Ajoute un candidat via l'interface."""
        nom = self.new_candidat_entry.get().strip()
        if not nom:
            messagebox.showwarning("Attention", "Veuillez entrer un nom pour le candidat.")
            return

        if ajouter_nouveau_candidat(nom):
            messagebox.showinfo("Succès", f"Le candidat '{nom}' a été ajouté !")
            self.new_candidat_entry.delete(0, tk.END)
            self.update_candidat_list()
            self.update_results_display()
        else:
            messagebox.showerror("Erreur", f"Le candidat '{nom}' existe déjà ou le nom est vide.")

    def enregistrer_vote(self):
        """Récupère le candidat sélectionné et enregistre le vote."""
        choix = self.candidat_selectionne.get()
        if choix:
            if voter_pour_candidat(choix):
                messagebox.showinfo("Vote Enregistré", f"Votre vote pour {choix} a été enregistré avec succès !")
                self.update_results_display()
            else:
                messagebox.showerror("Erreur de Vote", "Le candidat choisi n'est pas valide.")
        else:
            messagebox.showwarning("Aucun Choix", "Veuillez sélectionner un candidat avant de voter.")

    def update_results_display(self):
        """Met à jour le total des votes, le vainqueur et le diagramme."""
        current_votes = obtenir_resultats_globaux()
        total_votes = sum(current_votes.values())
        self.total_votes_label.config(text=f"Total des votes : {total_votes}")

        vainqueur_info, _ = determiner_vainqueur()
        self.winner_label.config(text=vainqueur_info)

        # Mise à jour du diagramme
        self.plot_diagram(current_votes)

    def plot_diagram(self, votes_data):
        """Génère et affiche le diagramme à barres des votes."""
        self.ax.clear()  # Réinitialisation du diagramme

        # Préparation des données pour Matplotlib
        candidats_noms = list(votes_data.keys())
        votes_comptes = list(votes_data.values())

        if not votes_comptes or sum(votes_comptes) == 0:
            self.ax.text(0.5, 0.5, "Aucun vote enregistré pour le moment.",
                         horizontalalignment='center', verticalalignment='center',
                         transform=self.ax.transAxes, fontsize=12)
            self.ax.set_xticks([])
            self.ax.set_yticks([])
        else:
            # Choix des couleurs pour une meilleure distinction
            colors = ['#003366', '#FF9900', '#CC0000', '#009933', '#9933FF', '#33CCFF', '#FF66B2', '#666666']

            # Création du diagramme à barres
            barres = self.ax.bar(candidats_noms, votes_comptes, color=colors[:len(candidats_noms)])

            self.ax.set_ylabel('Nombre de Votes')
            self.ax.set_title('Répartition des Votes')

            # Rotation des labels X pour la lisibilité
            self.ax.tick_params(axis='x', rotation=45, labelsize=10)

            # Afficher le nombre de votes au-dessus de chaque barre
            for barre in barres:
                height = barre.get_height()
                if height > 0:
                    self.ax.text(barre.get_x() + barre.get_width() / 2., height + 0.5,
                                 '%d' % int(height),
                                 ha='center', va='bottom')

        self.figure.tight_layout()
        self.canvas.draw()


# --- 4. Exécution de l'Application ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ElectionApp(root)
    root.mainloop()