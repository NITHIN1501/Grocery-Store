from django.shortcuts import render,Grocery
def cart(request):
    cart=request.session.get('cart',[])
    print("Cart in cart view :",cart)
    products=Grocery.objects.filter(id__in=cart)
    return render (request,'cart.html',{'products':products})