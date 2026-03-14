"""
URL configuration for Projet project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from Livre.views import *
from Livre.viewEmprunt import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('livres/', acceuil, name='home'),
    path('addLivre/', addLivre, name='ajoutLivre'),

    path('supLivre/<int:id>', deleteLivre, name='supLivre'),
    path('modifLivre/<int:id>/', modifLivre, name='modifLivre'),
    path('updateLivre/',updateLivre, name='modifierLivre'),  # C'est ce nom que le HTML cherche
    path('',index, name='index'),

    # Liste des emprunts
    path('listeEmprunt/', acceuilEmprunt, name='listEmprunt'),

    # Action d'ajout
    path('ajoutEmprunt/', addEmprunt, name='ajoutEmprunt'),

    # Suppression : nécessite l'ID de l'emprunt (Ajout de <int:id>)
    path('supEmprunt/<int:id>/', supEmprunt, name='supEmprunt'),

    # Modification : nécessite l'ID de l'emprunt
    path('modifEmprunt/<int:id>/', modifEmprunt, name='modifEmprunt'),


]
