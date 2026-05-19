from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from .models import Formation
from .forms import FormationForm


def is_admin(user):
    return user.is_superuser or user.groups.filter(name='Administrateur').exists()


@login_required
def dashboard_formations(request):
    if not is_admin(request.user):
        return redirect('liste_formations_etudiant')

    formations = Formation.objects.all()
    return render(request, 'formations/dashboard.html', {
        'formations': formations
    })


@login_required
def ajouter_formation(request):
    if not is_admin(request.user):
        return redirect('liste_formations_etudiant')

    if request.method == 'POST':
        form = FormationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard_formations')
    else:
        form = FormationForm()

    return render(request, 'formations/form.html', {
        'form': form,
        'titre_page': 'Ajouter une formation'
    })


@login_required
def modifier_formation(request, id):
    if not is_admin(request.user):
        return redirect('liste_formations_etudiant')

    formation = get_object_or_404(Formation, id=id)

    if request.method == 'POST':
        form = FormationForm(request.POST, instance=formation)
        if form.is_valid():
            form.save()
            return redirect('dashboard_formations')
    else:
        form = FormationForm(instance=formation)

    return render(request, 'formations/form.html', {
        'form': form,
        'titre_page': 'Modifier une formation'
    })


@login_required
def supprimer_formation(request, id):
    if not is_admin(request.user):
        return redirect('liste_formations_etudiant')

    formation = get_object_or_404(Formation, id=id)

    if request.method == 'POST':
        formation.delete()
        return redirect('dashboard_formations')

    return render(request, 'formations/delete.html', {
        'formation': formation
    })