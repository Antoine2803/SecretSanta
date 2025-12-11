from django.shortcuts import render
from random import *
from .models import Credentials, Pool, Pioche
import hashlib


def index(request):
    return render(request, "secretsanta/login.html")

def pioche(request):
    try:
        uid = request.POST["login"]
        password = request.POST["password"]

        hash = Credentials.objects.get(uid=uid).password
        if str(hashlib.sha256(bytes(password, 'ascii')).hexdigest()) != hash:
            print(f"Failed password for {uid}: hash->{hash} != given->{hashlib.sha256(bytes(password, 'ascii')).hexdigest()}")
            raise AssertionError
    except:
        return render(request, "secretsanta/loginError.html", status=404)

    try:            
        user = Credentials.objects.get(uid=uid)

        if not(Pioche.objects.exists()):
            return render(request, 'secretsanta/noDraws.html', status=404)

        picked = Pool.objects.get(id = Pioche.objects.get(piocheur=user.id).target.id).name

        return render(request, "secretsanta/results.html", {"name": uid, "picked": picked})
    except:
        return render(request, "secretsanta/loginError.html", status=404)