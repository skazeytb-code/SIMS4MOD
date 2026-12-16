# DERRIERE LES PORTES
# Systeme de protection de l'enfance

class DossierProtection:
    def __init__(self, adolescent):
        self.adolescent = adolescent
        self.signalements = []
        self.enquete_ouverte = False
        self.placement = None
        self.visites_encadrees = False

    def signaler(self, motif):
        self.signalements.append(motif)
        self.enquete_ouverte = True
        return "Un signalement a ete enregistre."

    def evaluer_danger(self):
        if len(self.signalements) >= 2:
            return "Evaluation approfondie necessaire."

        return "Situation a surveiller."

    def placer(self, lieu):
        self.placement = lieu
        self.visites_encadrees = True
        return "Placement temporaire enregistre."

    def retour_famille(self):
        self.placement = None
        self.visites_encadrees = False
        return "Retour dans la famille enregistre."
