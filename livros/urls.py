from django.urls import path
from . import views

urlpatterns = [
    path('api/livros/', views.lista_livros, name='lista_livros'),
    path('api/livros/<int:id>/', views.detalhe_livro, name='detalhe_livro'),
    path('api/livros/disponiveis/', views.livros_disponiveis, name='livros_disponiveis'),
]