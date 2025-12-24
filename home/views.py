from django.shortcuts import render, redirect
from django.contrib import messages
from portfolio.models import Work
from .models import Service, Application

def home_view(request):
    if request.method == 'POST':

        name = request.POST.get('name')
        phone = request.POST.get('phone')
        service_id = request.POST.get('service')
        message = request.POST.get('message')
        
        service = Service.objects.get(id=service_id) if service_id else None
        
        Application.objects.create(
            name=name,
            phone=phone,
            service=service,
            message=message
        )
        messages.success(request, 'Ваша заявка успешно отправлена! Мы свяжемся с вами в ближайшее время.')
        return redirect('home')

    latest_works = Work.objects.all().order_by('-uploaded_at')[:3]
    services = Service.objects.all()
    
    context = {
        'latest_works': latest_works,
        'services': services,
    }
    return render(request, 'home/index.html', context)