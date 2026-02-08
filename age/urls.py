from django.urls import path
from .views import age_validate,home

urlpatterns = [
    path('age_validate/',age_validate),
    path('home/',home)
]