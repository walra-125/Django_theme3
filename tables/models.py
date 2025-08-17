from django.db import models

class Category(models.Model):
    name = models.CharField('Номер стола', max_length=255)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
    def __str__(self):
         return self.name


class Table(models.Model):
    number = models.IntegerField('Номер стола')
    vid = models.ImageField(upload_to='vid/', blank=True)
    title = models.CharField('Дополнительная информация', max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, blank=True, null=True)

    class Meta:
        verbose_name = 'Рабочее место'
        verbose_name_plural = 'Рабочие столы'
    def __str__(self):
         return self.title

class Employee(models.Model):
    name = models.CharField('Имя', max_length=255, null=True)
    surname = models.CharField('Фамилия', max_length=255, null=True)
    patronymic = models.CharField('Отчество', max_length=255, null=False)
    gender = models.CharField('Пол', max_length=255, null=True)
    skill = models.CharField('Навык', max_length=255, null=True)
    level_skill = models.CharField('Уровень освоения навыка', max_length=255, null=True)

    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'
    def __str__(self):
         return self.surname