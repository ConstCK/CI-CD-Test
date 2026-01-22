from django.db import models


class Language(models.Model):
    """Модель для языков программирования"""
    name = models.CharField(max_length=100, unique=True, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    year_created = models.IntegerField(verbose_name='Год создания')
    creator = models.CharField(max_length=200, verbose_name='Создатель')
    paradigm = models.CharField(max_length=200, verbose_name='Парадигма')
    typing = models.CharField(max_length=100, verbose_name='Типизация')
    website = models.URLField(blank=True, verbose_name='Веб-сайт')
    logo_url = models.URLField(blank=True, verbose_name='URL логотипа')
    popularity_rank = models.IntegerField(default=0, verbose_name='Рейтинг популярности')
    use_cases = models.TextField(verbose_name='Основные применения')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Язык программирования'
        verbose_name_plural = 'Языки программирования'
        ordering = ['popularity_rank', 'name']

    def __str__(self):
        return self.name


class Library(models.Model):
    """Модель для библиотек"""
    name = models.CharField(max_length=200, verbose_name='Название')
    language = models.ForeignKey(
        Language,
        on_delete=models.CASCADE,
        related_name='libraries',
        verbose_name='Язык программирования'
    )
    description = models.TextField(verbose_name='Описание')
    short_description = models.CharField(max_length=300, verbose_name='Краткое описание')
    version = models.CharField(max_length=50, verbose_name='Версия')
    website = models.URLField(blank=True, verbose_name='Веб-сайт')
    github_url = models.URLField(blank=True, verbose_name='GitHub')
    documentation_url = models.URLField(blank=True, verbose_name='Документация')
    category = models.CharField(max_length=100, verbose_name='Категория')
    downloads = models.IntegerField(default=0, verbose_name='Количество загрузок')
    stars = models.IntegerField(default=0, verbose_name='GitHub stars')
    license = models.CharField(max_length=100, verbose_name='Лицензия')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Библиотека'
        verbose_name_plural = 'Библиотеки'
        ordering = ['-stars', 'name']
        unique_together = ['name', 'language']

    def __str__(self):
        return f'{self.name} ({self.language.name})'
