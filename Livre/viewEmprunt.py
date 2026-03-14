from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from Livre.models import Emprunt, Livre


def acceuilEmprunt(request):
    # On récupère tous les emprunts
    emprunts_list = Emprunt.objects.all().order_by('-id')
    pagination = Paginator(emprunts_list, 3)
    page = request.GET.get('page', 1)
    emprunts_obj = pagination.get_page(page)

    livres = Livre.objects.all()

    # On envoie 'emprunts' (pour la boucle) et 'cats' (pour la pagination)
    # pour correspondre à votre HTML
    context = {
        'livres': livres,
        'emprunts': emprunts_obj,
        'cats': emprunts_obj
    }
    return render(request, 'livre/emprunt/addEmprunt.html', context)


def addEmprunt(request):
    if request.method == 'POST':
        date_retour = request.POST.get('dateRetour')
        livre_id = request.POST.get('livre')

        if date_retour and livre_id:
            livre_instance = get_object_or_404(Livre, id=livre_id)
            Emprunt.objects.create(
                dateRetour=date_retour,
                livre=livre_instance
            )
    # Rediriger vers la vue qui affiche la liste
    return redirect("listEmprunt")


def supEmprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    emprunt.delete()
    return redirect('listEmprunt')


def modifEmprunt(request, id):
    emprunt_instance = get_object_or_404(Emprunt, id=id)
    livres = Livre.objects.all()

    if request.method == 'POST':
        # Attention : utiliser 'dateRetour' comme dans le formulaire d'ajout
        emprunt_instance.dateRetour = request.POST.get('dateRetour')
        livre_id = request.POST.get('livre')
        emprunt_instance.livre = get_object_or_404(Livre, id=livre_id)

        emprunt_instance.save()
        return redirect('listEmprunt')

    return render(request, 'livre/emprunt/updateEmprunt.html', {
        'emprunt': emprunt_instance,
        'livres': livres
    })