from django.urls import path
from . import views

urlpatterns = [ # defining a list with one path
    path("running-table/", views.running_table, name="running_table"),
]
