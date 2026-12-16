# Derrière les portes - Les Sims 4
# Premier prototype du système familial

MOD_NAME = "Derrière les portes"
MOD_VERSION = "0.1.0"


class DossierFamilial:
    def __init__(self, sim_id):
        self.sim_id = sim_id
        self.evenements = []
        self.traumatismes = []
        self.placements = []
        self.etat_emotionnel = "Neutre"

    def ajouter_evenement(self, evenement):
        self.evenements.append(evenement)

    def ajouter_traumatisme(self, traumatisme):
        self.traumatismes.append(traumatisme)

    def ajouter_placement(self, placement):
        self.placements.append(placement)


def enregistrer_dispute(dossier, gravite):
    dossier.ajouter_evenement(
        f"Dispute familiale : {gravite}"
    )


def signaler_violences(dossier):
    dossier.ajouter_evenement(
        "Signalement aux services sociaux"
    )


def enregistrer_deces(dossier):
    dossier.ajouter_evenement(
        "Décès familial : événement raconté hors écran"
    )
