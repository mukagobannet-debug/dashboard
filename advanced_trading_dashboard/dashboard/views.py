
from django.shortcuts import render, redirect
from .models import Trade, TradePlan, Playbook

def dashboard(request):
    trades = Trade.objects.all()
    plans = TradePlan.objects.all()
    images = Playbook.objects.all()
    return render(request,'dashboard.html',{'trades':trades,'plans':plans,'images':images})

def add_playbook(request):
    if request.method == 'POST':
        Playbook.objects.create(
            title=request.POST['title'],
            image=request.FILES['image'],
            description=request.POST['description']
        )
        return redirect('/')
