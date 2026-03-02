
from .models import Grocery
from .forms import GroceryForm
from django.shortcuts import render, redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import GrocerySerializer

def home(request):
    return render (request,'home.html')

def fruits(request):
    return render (request,'fruits_and_vegetables.html')

def bakery(request):
    return render(request,'bakery.html')

def seafood(request):
    return render(request,'meat_and_seafood.html')

def beverage(request):
    return render(request,'Beverage.html')

def snacks(request):
    return render(request,'Biscuits _and_Snacks.html')

def dairy(request):
    return render(request,'Dairy.html')

def FruitsVegetables(request):
    return render(request,'FruitsVegetables.html')

def meat_chicken(request):
    return render(request,'meat_chicken.html')

def about(request):
    return render(request,'about.html')

def imagesection(request):
    return render(request,'imagesection.html')

def cart(request):
    return render(request,'cart.html')


def grocery_list(request):
    grocerys = Grocery.objects.all()
    return render(request,'grocery_list.html',{'grocerys':grocerys})


def add_grocery(request):
    if request.method == 'POST':
        form = GroceryForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('grocerys')
    else:
        form = GroceryForm()

    return render(request, 'add_grocery.html', {'form': form})


@api_view(['GET'])
def grocery_api(request):
    grocery = Grocery.objects.all()
    serializer = GrocerySerializer(grocery, many=True,context={'request':request})
    return Response(serializer.data)


def add_to_cart(request,id):
    cart=request.session.get('cart',[])

    id=int(id)

    if id not in cart:
        cart.append(id)

    request.session['cart']=cart
    request.session.modified=True
    print('cart now',request.session['cart'])
    return redirect('cart')