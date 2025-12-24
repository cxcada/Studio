from django.db import models
from django.contrib.auth.models import User

class Work(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название работы")
    description = models.TextField(verbose_name="Описание", blank=True)
    audio_file = models.FileField(upload_to='audio/', verbose_name="Аудио файл")
    image = models.ImageField(upload_to='work_images/', verbose_name="Обложка", blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата загрузки")
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Загружено")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Работа"
        verbose_name_plural = "Работы"
        ordering = ['-uploaded_at']