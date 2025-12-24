import os
import sys

# Добавляем путь к проекту
path = 'C:\Users\patyt\AStudio'  # Замените на ваш путь
if path not in sys.path:
    sys.path.append(path)

# Настройка Django
os.environ['DJANGO_SETTINGS_MODULE'] = 'sound_studio.settings'

# Импорт и запуск приложения
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()