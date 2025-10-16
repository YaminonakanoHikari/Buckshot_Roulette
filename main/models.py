from django.db import models

from django.db import models

class GameInfo(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название раздела")
    description = models.TextField(verbose_name="Описание")
    image = models.ImageField(upload_to='images/', blank=True, null=True, verbose_name="Изображение")

    def __str__(self):
        return self.title
