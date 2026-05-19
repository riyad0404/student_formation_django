from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_formations_etudiant, name='liste_formations_etudiant'),
    path('inscrire/<int:id>/', views.inscrire_formation, name='inscrire_formation'),
    path('signup/', views.student_signup, name='signup'),
]