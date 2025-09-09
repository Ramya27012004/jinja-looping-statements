from django.shortcuts import render

# Create your views here.
def loop(request):
    d={'name':"RAMYA" ,"num":[1,2,3,4], "val":("ramya","neha")}
    return render(request,'loop.html',d)