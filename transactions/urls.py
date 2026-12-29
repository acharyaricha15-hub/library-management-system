from django.urls import path
from . import views


urlpatterns = [

    # Transaction list
    path(
        "",
        views.transaction_list,
        name="transaction_list"
    ),

    # Issue book
    path(
        "add/",
        views.transaction_create,
        name="transaction_create"
    ),

    # Return book
    path(
        "<int:id>/return/",
        views.transaction_return,
        name="transaction_return"
    ),

]