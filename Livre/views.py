from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from Livre.models import Livre


# Create your views here.


def acceuil(request):

    pagination = Paginator(Livre.objects.all(),3)
    page = request.GET.get('page',1)
    livres = pagination.get_page(page)
    return render(request, 'livre/livre/acceuil.html', {'livres':livres})

    return render(request,'')
def addLivre(request):
    if request.method == 'POST':
        titre = request.POST['titre']
        auteur = request.POST['auteur']
        isbn = request.POST['isbn']
        Livre.objects.create(titre=titre,auteur=auteur,isbn=isbn)
    return redirect('home')

def deleteLivre(request,id):
    livre = get_object_or_404(Livre,id=id)
    livre.delete()
    return redirect("home")
def modifLivre(request,id):
    livre = get_object_or_404(Livre,id=id)
    return render(request,'livre/livre/update.html',{'livre':livre})


def updateLivre(request):
    if request.method == 'POST':
        # On récupère l'ID depuis le champ caché du formulaire
        livre_id = request.POST.get('id')
        livre = get_object_or_404(Livre, id=livre_id)

        # Mise à jour des champs
        livre.titre = request.POST.get('titre')
        livre.auteur = request.POST.get('auteur')
        livre.isbn = request.POST.get('isbn')
        livre.save()

    # Vérifiez que 'home' est bien le name de votre page d'accueil dans urls.py
    return redirect("home")


from django.shortcuts import render
from django.db.models import Count
from Livre.models import Livre, Emprunt


def index(request):
    # 1. Nombre total de livres disponibles
    # Si tu considères "disponible" comme "tous les livres en base" :
    nb_livres = Livre.objects.count()
    nb_emprunt = Emprunt.objects.count()
    nb = nb_livres-nb_emprunt
    # 2. Trouver l'auteur qui a publié le plus de livres
    # On groupe par auteur, on compte, et on prend le premier après un tri décroissant
    top_auteur_data = Livre.objects.values('auteur').annotate(
        total=Count('auteur')
    ).order_by('-total').first()

    # On extrait le nom et le nombre
    nom_auteur = top_auteur_data['auteur'] if top_auteur_data else "Aucun"
    nb_livres_auteur = top_auteur_data['total'] if top_auteur_data else 0

    context = {
        'nb_livres': nb,
        'nom_auteur': nom_auteur,
        'nb_livres_auteur': nb_livres_auteur
    }

    return render(request, 'livre/index.html', context)