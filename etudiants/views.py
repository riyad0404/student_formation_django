from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from formations.models import Formation
from .models import Etudiant
from .forms import StudentSignupForm


@login_required
def liste_formations_etudiant(request):
    formations = Formation.objects.all()

    etudiant = Etudiant.objects.filter(user=request.user).first()

    return render(request, 'etudiants/liste_formations.html', {
        'formations': formations,
        'etudiant': etudiant
    })


@login_required
def inscrire_formation(request, id):
    formation = get_object_or_404(Formation, id=id)

    etudiant, created = Etudiant.objects.get_or_create(
        user=request.user,
        defaults={
            'nom': request.user.last_name or request.user.username,
            'prenom': request.user.first_name or '',
            'email': request.user.email or f'{request.user.username}@email.com',
            'formation': formation
        }
    )

    if not created:
        etudiant.formation = formation
        etudiant.save()

    return redirect('liste_formations_etudiant')


def student_signup(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = StudentSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('liste_formations_etudiant')
    else:
        form = StudentSignupForm()

    return render(request, 'etudiants/signup.html', {
        'form': form
    })