from django.shortcuts import render
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Work

def work_list(request):
    # Получаем все работы, отсортированные по дате (новые первыми)
    works_list = Work.objects.all().order_by('-uploaded_at')
    
    # Настройка пагинации: по 6 работ на страницу
    paginator = Paginator(works_list, 6)
    
    # Получаем номер страницы из GET-параметра
    page_number = request.GET.get('page')
    
    try:
        works = paginator.page(page_number)
    except PageNotAnInteger:
        # Если page не число, показываем первую страницу
        works = paginator.page(1)
    except EmptyPage:
        # Если страница выходит за пределы, показываем последнюю
        works = paginator.page(paginator.num_pages)
    
    context = {
        'works': works,
    }
    return render(request, 'portfolio/list.html', context)