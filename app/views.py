from django.shortcuts import render,redirect,get_object_or_404
from .models import Furniture,Enquiry


# Create your views here. 
def landing(request):
    Furniture_data = Furniture.objects.all()
    print(Furniture_data)
    return render(request, 'landing.html' , {'data': Furniture_data})

def add(req):
    return render(req,'add.html')

    
def product_detail(req):
    if req.method == 'POST':
        n = req.POST.get('name')
        p = req.POST.get('price')
        s = req.POST.get('size')
        c = req.POST.get('company')
        i = req.FILES.get('photo')
        print(n, p, s, c, i)
        Furniture.objects.create(name=n, price=p, size=s, company=c, image=i)
        
        # Here you would typically save the product to the database
    return redirect('landing')


def below_499(req):
    p =  Furniture.objects.filter(price__lt=499)
    # print (p)
    card = []
    for i in p:
        card.append({
            'name': i.name,
            'price': i.price,
            'size': i.size,
            'company': i.company,
            'image': i.image
        })
    return render(req, 'landing.html', {'card': card})

def filter_500_to_999(req):
    p =  Furniture.objects.filter(price__gte=500, price__lte=999)
    card = []
    for i in p:
        card.append({
            'name': i.name,
            'price': i.price,
            'size': i.size,
            'company': i.company,
            'image': i.image
        })  
    return render(req, 'landing.html', {'card': card})

def filter_1000_to_1999(req):
    p =  Furniture.objects.filter(price__gte=1000, price__lte=1999)
    card = []
    for i in p:
        card.append({
            'name': i.name,
            'price': i.price,
            'size': i.size,
            'company': i.company,
            'image': i.image
        })
    return render(req, 'landing.html', {'card': card})

def filter_above_2000(req):
    p =  Furniture.objects.filter(price__gt=2000)
    card = []
    for i in p:
        card.append({
            'name': i.name,
            'price': i.price,
            'size': i.size,
            'company': i.company,
            'image': i.image
        })
    return render(req, 'landing.html', {'card': card})  

def sort_alphabetically(req):
    sort_order = req.GET.get('sort', 'asc')
    if sort_order == 'asc':
        p = Furniture.objects.all().order_by('name')
    else:
        p = Furniture.objects.all().order_by('-name')

    card = []
    for i in p:
        card.append({
            'name': i.name,
            'price': i.price,
            'size': i.size,
            'company': i.company,
            'image': i.image
        })
    return render(req, 'landing.html', {'card': card})

def item(request):
    Furniture_data = Furniture.objects.all()
    print(Furniture_data)
    return render(request, 'item.html', {'data': Furniture_data})

def edit(request):
    if request.method == 'POST':
        id = request.POST.get('id')

        product = get_object_or_404(Product, id=id)

        # yaha aap change kar sakte ho (abhi demo ke liye name update)
        product.name = product.name + " (Edited)"
        product.save() 

    return (req,'item.html')  # index ya list page

def delete(request):
    if request.method == 'POST':
        id = request.POST.get('id')   # ✔ sahi tarika

        print(id)

        product = get_object_or_404(Furniture, id=id)  # ✔ model name change
        product.delete()

    return redirect('item')

def enquiry(req):
    return (req,'landing.html') 
     