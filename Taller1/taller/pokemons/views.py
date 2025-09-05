from django.shortcuts import render,get_object_or_404,redirect
from .models import Pokemon
from .forms import PokemonForm
from django.core.paginator import Paginator

# Create your views here.
def pokemons(request):
    pokemons_list = Pokemon.objects.all().order_by('id')  # orden por id
    paginator = Paginator(pokemons_list, 20)  # 20 pokémon por página

    page_number = request.GET.get('page')  # obtiene la página de la query string ?page=2
    page_obj = paginator.get_page(page_number)

    return render(request, "pokemons/pokemons.html", {"pokemons": page_obj})


def pokemon_details(request, pokemon_id):
    pokemon=get_object_or_404(Pokemon, id=pokemon_id)
    return render(request, "pokemons/pokemon.html",{"pokemon": pokemon})

def pokemon_create(request):
    if request.method=="POST":
        form=PokemonForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "pokemons/pokemon.html",{"pokemon":form.instance})
    else:
        form= PokemonForm()
    return render(request, "pokemons/pokemon_form.html", {"form":form})

def pokemon_update(request,pokemon_id):
    pokemon=get_object_or_404(Pokemon, id=pokemon_id)
    if request.method=="POST":
        form=PokemonForm(request.POST,instance=pokemon)
        if form.is_valid():
            form.save()
            return render(request, "pokemons/pokemon.html",{"pokemon":form.instance})
    else:
        form= PokemonForm(instance=pokemon)
    return render(request, "pokemons/pokemon_form.html",{"form":form})

def pokemon_delete(request, pokemon_id):
    pokemon=get_object_or_404(Pokemon, id=pokemon_id)
    pokemon.delete()
    return redirect("pokemons")
    