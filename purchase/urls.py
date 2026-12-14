from django.urls import path
from . import views

urlpatterns = [ # defining a list with one path
    path("purchase-table/", views.purchase_table, name="purchase_table"),
]
