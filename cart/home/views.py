from django.shortcuts import render,redirect
from .models import product,cart
# Create your views here.
def loadProduct(request):
    if not product.objects.exists():
        product1=product(
            pId=1,
            productImg="🕶️",
            productName="Sun Glasses",
            productPrice=1500
        )
        product2=product(
            pId=2,
            productImg="⌚",
            productName="Watch",
            productPrice=5500
        )
        product3=product(
            pId=3,
            productImg="💍",
            productName="Ring",
            productPrice=3300
        )

        productList=[product1,product2,product3]

        for x in productList:
            x.save()
    products=product.objects.all()
    cartItems=cart.objects.all()
    grandTotal=0
    for item in cartItems:
        grandTotal+=item.totalPrice

    context={
        'products':products,
        'cartItems':cartItems,
        'grandTotal':grandTotal,
    }

    return render(request,'cart.html',context)

def addProducts(request,p_id):
    addProduct=product.objects.get(pId=p_id)

    existingItem=cart.objects.filter(pId=p_id).first()

    if existingItem:
        existingItem.productQuan+=1
        existingItem.save()
    
    else:
        addCart=cart(
            pId=addProduct.pId,
            productImg=addProduct.productImg,
            productName=addProduct.productName,
            productQuan=1,
            productPrice=addProduct.productPrice
        )
        addCart.save()
    return redirect('home')

def modifyCart(request):
    modifyProd=cart.objects.get()
    modifyProd=cart(
                productQuan=modifyProd.productQuan+1
    )
    modifyProd.save()

def removeProduct(request,p_id):
    try:
        cartItem=cart.objects.get(pId=p_id)
        if cartItem.productQuan>1:
            cartItem.productQuan-=1
            cartItem.save()
        else:
            cartItem.delete()
    except cart.DoesNotExist:
        pass
    return redirect('home')

def removeAll(request):
    cart.objects.all().delete()
    return redirect('home')