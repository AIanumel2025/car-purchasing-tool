from django.urls import path
from . import views

urlpatterns = [ # defining a list with one path
    path("sorn-table/", views.sorn_table, name="sorn_table"),
]
