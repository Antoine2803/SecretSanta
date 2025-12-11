from django.core.management.base import BaseCommand
from SecretSanta.models import Credentials, Pool, Pioche
import random

def secret_santa(participants, families):

    candidates = {
        p: [x for x in participants if families[x] != families[p] and x != p]
        for p in participants
    }

    order = sorted(participants, key=lambda p: len(candidates[p]))

    assignments = {}
    used = set()

    def backtrack(index):
        if index == len(order):
            return True

        person = order[index]
        options = candidates[person][:]

        random.shuffle(options)

        for candidate in options:
            if candidate not in used:
                assignments[person] = candidate
                used.add(candidate)

                if backtrack(index + 1):
                    return True

                used.remove(candidate)
                del assignments[person]

        return False

    if not backtrack(0):
        raise ValueError("Aucune solution valide n'a pu être trouvée :((.")

    return assignments



class Command(BaseCommand):
    help = "Génère tous les couples du Secret Santa si ce n'est pas déjà fait"

    def handle(self, *args, **kwargs):

        if Pioche.objects.exists():
            self.stdout.write(self.style.WARNING("Le tirage existe déjà, rien à faire."))
            return

        creds = list(Credentials.objects.all())
        pools = {p.name: p for p in Pool.objects.all()}

        if not creds or not pools:
            self.stdout.write(self.style.ERROR("Données manquantes pour générer le tirage."))
            return

        participants = [p.name for p in pools.values()]
        families = {p.name: p.family for p in pools.values()}

        result = secret_santa(participants, families)
        creds_by_name = {c.uid: c for c in creds}

        for giver, receiver in result.items():
            Pioche.objects.create(
                piocheur=creds_by_name[giver],
                target=pools[receiver]
            )
            picked = Pool.objects.get(name=receiver)
            picked.picked = 1
            picked.save()

        self.stdout.write(self.style.SUCCESS("🎄 Tirage Secret Santa généré avec succès !"))
