
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contacts/', views.contacts, name='contacts'),
    path('sobre/', views.about, name='about'),
    path('trabalho/<int:id>/', views.post_detail, name='post_detail'),
    path('buscar/', views.search, name='search'),
]
