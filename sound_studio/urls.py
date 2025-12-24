from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from home.views import home_view
from accounts.views import register_view  # Импортируем view напрямую

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Главная страница
    path('', home_view, name='home'),
    
    # URLs для авторизации
    path('accounts/login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/register/', register_view, name='register'),  # Прямой путь
    
    # Портфолио
    path('portfolio/', include('portfolio.urls')),
]

# Для обслуживания медиафайлов в разработке
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)