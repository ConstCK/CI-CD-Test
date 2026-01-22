from django.urls import path
from . import views

app_name = 'languages'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('languages/', views.LanguageListView.as_view(), name='language_list'),
    path('languages/<int:language_id>/', views.LanguageDetailView.as_view(), name='language_detail'),
    path('languages/<int:language_id>/libraries/', views.LibrariesByLanguageView.as_view(), name='libraries_by_language'),
    path('libraries/', views.LibraryListView.as_view(), name='library_list'),
    path('libraries/<int:library_id>/', views.LibraryDetailView.as_view(), name='library_detail'),
]
