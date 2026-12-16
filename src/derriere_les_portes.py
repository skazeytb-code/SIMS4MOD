# DERRIERE LES PORTES - LES SIMS 4
# Prototype du système de conflits familiaux

MOD_NAME = "Derrière les portes"
MOD_VERSION = "0.2.0"


class Sim:
    def __init__(self, nom, age, role):
        self.nom = nom
        self.age = age
        self.role = role
        self.colere = 0
        self.tristesse = 0
        self.peur = 0
        self.relation_familiale = 100
        self.historique = []


def dispute(parent, adolescent):
    if parent.role != "parent":
        return "Ce Sim n'est pas le parent."

    if adolescent.age != "adolescent":
        return "Ce Sim n'est pas adolescent."

    parent.colere += 10
    adolescent.colere += 15
    adolescent.tristesse += 10

    parent.relation_familiale -= 10
    adolescent.relation_familiale -= 10

    adolescent.historique.append(
        "Dispute avec son parent"
    )

    return "Une dispute familiale a eu lieu."


def intimidation(parent, adolescent):
    adolescent.peur += 20
    adolescent.tristesse += 15
    adolescent.relation_familiale -= 15

    adolescent.historique.append(
        "Intimidation par son parent"
    )

    return "L'adolescent a subi une intimidation."


def demander_de_l_aide(adolescent):
    adolescent.historique.append(
        "A demandé de l'aide à un adulte"
    )

    return "Demande d'aide enregistrée."
def confrontation_physique(parent, adolescent):
    adolescent.peur += 25
    adolescent.tristesse += 20
    adolescent.relation_familiale -= 25

    parent.colere += 15

    adolescent.historique.append(
        "Confrontation physique avec son parent"
    )

    return "Confrontation terminée. Des conséquences sont enregistrées."


def intervention_proche(adolescent, proche):
    adolescent.historique.append(
        f"{proche} est intervenu pendant le conflit"
    )

    adolescent.peur = max(0, adolescent.peur - 10)

    return "Un proche est intervenu pour protéger l'adolescent."


def evaluer_situation(adolescent):
    if adolescent.peur >= 40 or adolescent.tristesse >= 50:
        return "Situation préoccupante : une aide extérieure est nécessaire."

    return "Situation à surveiller."

# ==========================================
# SYSTEME DES EMOTIONS ET TRAUMATISMES
# ==========================================

def ajouter_souvenir_difficile(adolescent, evenement):
    if not hasattr(adolescent, "traumatismes"):
        adolescent.traumatismes = []

    adolescent.traumatismes.append(evenement)
    adolescent.historique.append(
        "Souvenir difficile : " + evenement
    )

    adolescent.peur += 10
    adolescent.tristesse += 10

    return "Le souvenir a ete ajoute au dossier."


def evaluer_etat_emotionnel(adolescent):
    if adolescent.peur >= 50:
        return "Peur importante"

    if adolescent.tristesse >= 50:
        return "Grande tristesse"

    if adolescent.colere >= 40:
        return "Colere importante"

    return "Etat emotionnel stable"


def apporter_du_reconfort(adolescent):
    adolescent.peur = max(0, adolescent.peur - 10)
    adolescent.tristesse = max(0, adolescent.tristesse - 10)

    adolescent.historique.append(
        "A recu du reconfort"
    )

    return "L'adolescent a recu du reconfort."


def journee_apaisante(adolescent):
    adolescent.colere = max(0, adolescent.colere - 5)
    adolescent.peur = max(0, adolescent.peur - 3)
    adolescent.tristesse = max(0, adolescent.tristesse - 3)

    adolescent.historique.append(
        "A vecu une journee apaisante"
    )

    return "Une journee plus calme a ete enregistree."


def consulter_dossier_emotionnel(adolescent):
    return {
        "colere": adolescent.colere,
        "peur": adolescent.peur,
        "tristesse": adolescent.tristesse,
        "traumatismes": getattr(
            adolescent, "traumatismes", []
        ),
        "historique": adolescent.historique
    }

# ==========================================
# CONSEQUENCES SCOLAIRES ET SOCIALES
# ==========================================

def initialiser_vie_scolaire(adolescent):
    adolescent.absences = 0
    adolescent.retards = 0
    adolescent.concentration = 100
    adolescent.resultats_scolaires = 100
    adolescent.isolement = 0
    adolescent.confiance_autres = 100


def journee_difficile_ecole(adolescent):
    if not hasattr(adolescent, "absences"):
        initialiser_vie_scolaire(adolescent)

    adolescent.concentration = max(
        0, adolescent.concentration - 10
    )

    adolescent.resultats_scolaires = max(
        0, adolescent.resultats_scolaires - 5
    )

    adolescent.isolement = min(
        100, adolescent.isolement + 5
    )

    return "Journee scolaire difficile enregistree."


def absence_scolaire(adolescent):
    if not hasattr(adolescent, "absences"):
        initialiser_vie_scolaire(adolescent)

    adolescent.absences += 1

    return "Une absence scolaire a ete enregistree."


def se_confier_a_un_professeur(adolescent):
    adolescent.confiance_autres = min(
        100, adolescent.confiance_autres + 10
    )

    adolescent.isolement = max(
        0, adolescent.isolement - 10
    )

    adolescent.historique.append(
        "S'est confie a un professeur"
    )

    return "Le professeur a ecoute l'adolescent."


def consulter_situation_scolaire(adolescent):
    return {
        "absences": adolescent.absences,
        "retards": adolescent.retards,
        "concentration": adolescent.concentration,
        "resultats": adolescent.resultats_scolaires,
        "isolement": adolescent.isolement,
        "confiance": adolescent.confiance_autres
    }

# ==========================================
# CONSEQUENCES SUR LES FRERES ET SOEURS
# ==========================================

def assister_a_une_dispute(enfant):
    enfant.peur += 15
    enfant.tristesse += 10

    enfant.historique.append(
        "A assiste a une dispute familiale"
    )

    return "L'enfant a ete temoin d'une dispute."


def proteger_un_frere_soeur(enfant, frere_soeur):
    enfant.historique.append(
        "A tente de proteger " + frere_soeur
    )

    enfant.colere += 10

    return "Tentative de protection enregistree."


def rassurer_fratrie(enfant):
    enfant.peur = max(0, enfant.peur - 10)
    enfant.tristesse = max(0, enfant.tristesse - 10)

    enfant.historique.append(
        "A recu du soutien familial"
    )

    return "Un moment de soutien a ete enregistre."


def consulter_histoire_familiale(enfant):
    return {
        "evenements": enfant.historique,
        "peur": enfant.peur,
        "tristesse": enfant.tristesse,
        "colere": enfant.colere
    }
