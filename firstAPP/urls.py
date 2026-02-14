from django.urls import path
from . import views

urlpatterns = [
    path("view1/", views.firstVW, name="firstVW"),
    path("view2/", views.firstVW2, name="firstVW2"),
]
