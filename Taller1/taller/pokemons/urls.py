from django.urls import path

from .views import *

urlpatterns=[
    path("", pokemons, name="pokemons"),
    path("pokemon/<int:pokemon_id>",pokemon_details,name="pokemon_details"),
    path("pokemon/create", pokemon_create,name="pokemon_create"),
    path("pokemon/<int:pokemon_id>/update", pokemon_update, name="pokemon_update"),
    path("pokemon/<int:pokemon_id>/delete", pokemon_delete, name="pokemon_delete"),
]