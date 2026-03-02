from django.urls import path

from . import views
from . import view
from . import catagory
from . import offers


urlpatterns=[
    path('home/',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('catagory/',catagory.catagory,name='catagory'),
    path('offers/',offers.offers,name='offers'),
    path('fruits/',views.fruits,name='fruits'),
    path('bakery/',views.bakery,name='bakery'),
    path('seafood/',views.seafood,name='seafood'),
    path('beverage/',views.beverage,name='beverage'),
    path('snacks/',views.snacks,name='snacks'),
    path('dairy/',views.dairy,name='dairy'),
    path('FruitsVegetables/',views.FruitsVegetables,name='FruitsVegetables'),
    path('meat_chicken/',views.meat_chicken,name='meat_chicken'),
    path('imagesection/',views.imagesection,name='imagesection'),
    path('grocerys/',views.grocery_list,name='grocerys'),
    path('add/',views.add_grocery,name='add'),
    path('api/grocery/', views.grocery_api,name='grocery_api'),
    path('cart/',views.cart, name='cart'),
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
  
 
    

]