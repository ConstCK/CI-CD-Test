from django.test import TestCase, Client
from django.urls import reverse
from .models import Language, Library


class LanguageModelTest(TestCase):
    """Тесты для модели Language"""

    def setUp(self):
        self.language = Language.objects.create(
            name='Python',
            description='High-level programming language',
            year_created=1991,
            creator='Guido van Rossum',
            paradigm='Multi-paradigm',
            typing='Dynamic, strong',
            website='https://www.python.org',
            popularity_rank=1,
            use_cases='Web development, Data Science'
        )

    def test_language_creation(self):
        """Тест создания языка программирования"""
        self.assertEqual(self.language.name, 'Python')
        self.assertEqual(self.language.year_created, 1991)
        self.assertEqual(self.language.popularity_rank, 1)

    def test_language_str(self):
        """Тест строкового представления языка"""
        self.assertEqual(str(self.language), 'Python')

    def test_language_ordering(self):
        """Тест сортировки языков"""
        lang2 = Language.objects.create(
            name='JavaScript',
            description='Web programming language',
            year_created=1995,
            creator='Brendan Eich',
            paradigm='Multi-paradigm',
            typing='Dynamic, weak',
            popularity_rank=2,
            use_cases='Web development'
        )
        languages = Language.objects.all()
        self.assertEqual(languages[0], self.language)
        self.assertEqual(languages[1], lang2)


class LibraryModelTest(TestCase):
    """Тесты для модели Library"""

    def setUp(self):
        self.language = Language.objects.create(
            name='Python',
            description='High-level programming language',
            year_created=1991,
            creator='Guido van Rossum',
            paradigm='Multi-paradigm',
            typing='Dynamic, strong',
            popularity_rank=1,
            use_cases='Web development'
        )
        self.library = Library.objects.create(
            name='Django',
            language=self.language,
            description='Web framework for Python',
            short_description='High-level web framework',
            version='5.0',
            category='Web Framework',
            downloads=50000000,
            stars=75000,
            license='BSD-3-Clause'
        )

    def test_library_creation(self):
        """Тест создания библиотеки"""
        self.assertEqual(self.library.name, 'Django')
        self.assertEqual(self.library.language, self.language)
        self.assertEqual(self.library.stars, 75000)

    def test_library_str(self):
        """Тест строкового представления библиотеки"""
        self.assertEqual(str(self.library), 'Django (Python)')

    def test_library_relationship(self):
        """Тест связи библиотеки с языком"""
        self.assertEqual(self.library.language.name, 'Python')
        self.assertIn(self.library, self.language.libraries.all())


class ViewsTest(TestCase):
    """Тесты для представлений"""

    def setUp(self):
        self.client = Client()
        self.language = Language.objects.create(
            name='Python',
            description='High-level programming language',
            year_created=1991,
            creator='Guido van Rossum',
            paradigm='Multi-paradigm',
            typing='Dynamic, strong',
            popularity_rank=1,
            use_cases='Web development'
        )
        self.library = Library.objects.create(
            name='Django',
            language=self.language,
            description='Web framework for Python',
            short_description='High-level web framework',
            version='5.0',
            category='Web Framework',
            downloads=50000000,
            stars=75000,
            license='BSD-3-Clause'
        )

    def test_home_view(self):
        """Тест главной страницы"""
        response = self.client.get(reverse('languages:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'languages/home.html')

    def test_language_list_view(self):
        """Тест списка языков"""
        response = self.client.get(reverse('languages:language_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'languages/language-list.html')
        self.assertContains(response, 'Python')

    def test_language_detail_view(self):
        """Тест детальной страницы языка"""
        response = self.client.get(
            reverse('languages:language_detail', args=[self.language.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'languages/language-detail.html')
        self.assertContains(response, 'Python')
        self.assertContains(response, 'Guido van Rossum')

    def test_language_detail_not_found(self):
        """Тест несуществующего языка"""
        response = self.client.get(
            reverse('languages:language_detail', args=[9999])
        )
        self.assertEqual(response.status_code, 404)

    def test_library_list_view(self):
        """Тест списка библиотек"""
        response = self.client.get(reverse('languages:library_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'languages/library-list.html')
        self.assertContains(response, 'Django')

    def test_library_detail_view(self):
        """Тест детальной страницы библиотеки"""
        response = self.client.get(
            reverse('languages:library_detail', args=[self.library.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'languages/library-detail.html')
        self.assertContains(response, 'Django')
        self.assertContains(response, 'Python')

    def test_library_detail_not_found(self):
        """Тест несуществующей библиотеки"""
        response = self.client.get(
            reverse('languages:library_detail', args=[9999])
        )
        self.assertEqual(response.status_code, 404)

    def test_libraries_by_language_view(self):
        """Тест библиотек по языку"""
        response = self.client.get(
            reverse('languages:libraries_by_language', args=[self.language.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'languages/libraries-by-language.html')
        self.assertContains(response, 'Django')
        self.assertContains(response, 'Python')


class URLsTest(TestCase):
    """Тесты для URL маршрутов"""

    def test_home_url_resolves(self):
        """Тест разрешения URL главной страницы"""
        url = reverse('languages:home')
        self.assertEqual(url, '/')

    def test_language_list_url_resolves(self):
        """Тест разрешения URL списка языков"""
        url = reverse('languages:language_list')
        self.assertEqual(url, '/languages/')

    def test_language_detail_url_resolves(self):
        """Тест разрешения URL детальной страницы языка"""
        url = reverse('languages:language_detail', args=[1])
        self.assertEqual(url, '/languages/1/')

    def test_library_list_url_resolves(self):
        """Тест разрешения URL списка библиотек"""
        url = reverse('languages:library_list')
        self.assertEqual(url, '/libraries/')

    def test_library_detail_url_resolves(self):
        """Тест разрешения URL детальной страницы библиотеки"""
        url = reverse('languages:library_detail', args=[1])
        self.assertEqual(url, '/libraries/1/')

    def test_libraries_by_language_url_resolves(self):
        """Тест разрешения URL библиотек по языку"""
        url = reverse('languages:libraries_by_language', args=[1])
        self.assertEqual(url, '/languages/1/libraries/')


class IntegrationTest(TestCase):
    """Интеграционные тесты"""

    def setUp(self):
        self.client = Client()

    def test_full_user_journey(self):
        """Тест полного пути пользователя"""
        # Создаем тестовые данные
        language = Language.objects.create(
            name='Python',
            description='Test description',
            year_created=1991,
            creator='Guido van Rossum',
            paradigm='Multi-paradigm',
            typing='Dynamic',
            popularity_rank=1,
            use_cases='Web, Data Science'
        )
        library = Library.objects.create(
            name='Django',
            language=language,
            description='Test library',
            short_description='Web framework',
            version='5.0',
            category='Web',
            stars=75000,
            license='BSD'
        )

        # Главная страница
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

        # Переход к списку языков
        response = self.client.get('/languages/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Python')

        # Переход к детальной странице языка
        response = self.client.get(f'/languages/{language.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Python')
        self.assertContains(response, 'Django')

        # Переход к детальной странице библиотеки
        response = self.client.get(f'/libraries/{library.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Django')
        self.assertContains(response, 'Python')

        # Список всех библиотек
        response = self.client.get('/libraries/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Django')
