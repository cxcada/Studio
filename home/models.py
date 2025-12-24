from django.db import models

class Service(models.Model):
    title = models.CharField(max_length=100, verbose_name="Название услуги")
    description = models.TextField(verbose_name="Описание")
    price = models.CharField(max_length=50, verbose_name="Стоимость")
    icon = models.CharField(max_length=50, help_text="Название иконки Bootstrap (напр. bi-mic)")

    def __str__(self):
        return self.title

class Application(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя клиента")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, verbose_name="Интересующая услуга")
    message = models.TextField(verbose_name="Сообщение", blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заявки")

    def __str__(self):
        return f"Заявка от {self.name} - {self.created_at.strftime('%d.%m %H:%M')}"