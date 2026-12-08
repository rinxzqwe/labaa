from django.db import models

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    class Meta:
        abstract = True

class Service(BaseModel):
    name = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    def __str__(self):
        return self.name

class Booking(BaseModel):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, verbose_name="Пользователь")
    service = models.ForeignKey(Service, on_delete=models.CASCADE, verbose_name="Услуга")
    booking_date = models.DateTimeField(verbose_name="Дата бронирования")
    status = models.CharField(max_length=20, default='pending', verbose_name="Статус")
    def __str__(self):
        return f"{self.user.username} - {self.service.name}"

class Review(BaseModel):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, verbose_name="Бронирование")
    rating = models.IntegerField(verbose_name="Оценка")
    text = models.TextField(verbose_name="Текст отзыва")
    def __str__(self):
        return f"Отзыв на {self.booking}"