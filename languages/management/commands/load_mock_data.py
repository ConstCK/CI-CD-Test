from django.core.management.base import BaseCommand
from languages.models import Language, Library


class Command(BaseCommand):
    help = 'Загрузка тестовых данных о языках программирования и библиотеках'

    def handle(self, *args, **options):
        self.stdout.write('Начинаем загрузку данных...')

        # Очищаем существующие данные
        Library.objects.all().delete()
        Language.objects.all().delete()
        self.stdout.write('Существующие данные удалены.')

        # Python
        python = Language.objects.create(
            name='Python',
            description='''Python - высокоуровневый язык программирования общего назначения с акцентом на читаемость кода и его простоту. Синтаксис ядра Python минималистичен. В то же время стандартная библиотека включает большой объём полезных функций.

Python поддерживает структурное, объектно-ориентированное, функциональное, императивное и аспектно-ориентированное программирование. Основные архитектурные черты — динамическая типизация, автоматическое управление памятью, полная интроспекция, механизм обработки исключений, поддержка многопоточных вычислений, высокоуровневые структуры данных.

Python используется во многих проектах в качестве встраиваемого языка, что позволяет добавлять новые функциональные возможности за счёт написания сценариев на Python.''',
            year_created=1991,
            creator='Guido van Rossum',
            paradigm='Мультипарадигменный: процедурный, объектно-ориентированный, функциональный',
            typing='Динамическая, строгая',
            website='https://www.python.org',
            popularity_rank=1,
            use_cases='''- Веб-разработка (Django, Flask, FastAPI)
- Data Science и Machine Learning
- Автоматизация и скриптинг
- Научные вычисления
- Разработка игр
- Системное администрирование'''
        )

        # JavaScript
        javascript = Language.objects.create(
            name='JavaScript',
            description='''JavaScript - мультипарадигменный язык программирования. Поддерживает объектно-ориентированный, императивный и функциональный стили. Является реализацией стандарта ECMAScript.

JavaScript обычно используется как встраиваемый язык для программного доступа к объектам приложений. Наиболее широкое применение находит в браузерах как язык сценариев для придания интерактивности веб-страницам.

Основные архитектурные черты: динамическая типизация, слабая типизация, автоматическое управление памятью, прототипное программирование, функции как объекты первого класса.''',
            year_created=1995,
            creator='Brendan Eich',
            paradigm='Мультипарадигменный: событийно-ориентированный, функциональный, императивный',
            typing='Динамическая, слабая',
            website='https://developer.mozilla.org/en-US/docs/Web/JavaScript',
            popularity_rank=2,
            use_cases='''- Фронтенд веб-разработка
- Backend разработка (Node.js)
- Мобильная разработка (React Native)
- Desktop приложения (Electron)
- Game development
- IoT приложения'''
        )

        # Java
        java = Language.objects.create(
            name='Java',
            description='''Java - строго типизированный объектно-ориентированный язык программирования общего назначения. Разработан компанией Sun Microsystems. Приложения Java обычно компилируются в специальный байт-код, поэтому они могут работать на любой компьютерной архитектуре с помощью виртуальной машины Java.

Компания Sun разработала Java как язык с Си-подобным синтаксисом, что должно сделать его знакомым для программистов на C/C++. В Java исключены такие низкоуровневые средства, как указатели, и добавлена автоматическая сборка мусора.

Ключевые особенности: переносимость, объектная ориентированность, безопасность, многопоточность, динамичность.''',
            year_created=1995,
            creator='James Gosling (Sun Microsystems)',
            paradigm='Объектно-ориентированный, класс-ориентированный, императивный',
            typing='Статическая, строгая',
            website='https://www.java.com',
            popularity_rank=3,
            use_cases='''- Enterprise приложения
- Android разработка
- Веб-приложения
- Серверные приложения
- Big Data обработка
- Научные приложения'''
        )

        # C++
        cpp = Language.objects.create(
            name='C++',
            description='''C++ - компилируемый, статически типизированный язык программирования общего назначения. Поддерживает различные парадигмы программирования: процедурную, объектно-ориентированную, обобщённую. Язык имеет богатую стандартную библиотеку, которая включает в себя распространённые контейнеры и алгоритмы.

C++ сочетает свойства как высокоуровневых, так и низкоуровневых языков. В сравнении с его предшественником — языком C — наибольшее внимание уделено поддержке объектно-ориентированного и обобщённого программирования.

C++ широко используется для разработки программного обеспечения, являясь одним из самых популярных языков программирования.''',
            year_created=1985,
            creator='Bjarne Stroustrup',
            paradigm='Мультипарадигменный: процедурный, объектно-ориентированный, обобщённый',
            typing='Статическая, строгая',
            website='https://isocpp.org',
            popularity_rank=4,
            use_cases='''- Системное программирование
- Разработка игр
- Embedded системы
- Высокопроизводительные приложения
- Драйверы и операционные системы
- Графические приложения'''
        )

        # C#
        csharp = Language.objects.create(
            name='C#',
            description='''C# - объектно-ориентированный язык программирования. Разработан в 1998—2001 годах группой инженеров компании Microsoft как язык разработки приложений для платформы Microsoft .NET Framework.

C# относится к семье языков с C-подобным синтаксисом, из них его синтаксис наиболее близок к C++ и Java. Язык имеет статическую типизацию, поддерживает полиморфизм, перегрузку операторов, делегаты, атрибуты, события, свойства, обобщённые типы и методы, итераторы, анонимные функции с поддержкой замыканий, LINQ, исключения, комментарии в формате XML.

Переняв многое от своих предшественников — языков C++, Pascal, Модула, Smalltalk и, в особенности, Java — С#, опираясь на практику их использования, исключает некоторые модели, зарекомендовавшие себя как проблематичные.''',
            year_created=2000,
            creator='Microsoft (Anders Hejlsberg)',
            paradigm='Мультипарадигменный: структурный, императивный, объектно-ориентированный, событийно-ориентированный, функциональный',
            typing='Статическая, строгая',
            website='https://docs.microsoft.com/en-us/dotnet/csharp/',
            popularity_rank=5,
            use_cases='''- Desktop приложения (Windows)
- Веб-разработка (ASP.NET)
- Разработка игр (Unity)
- Мобильная разработка (Xamarin)
- Enterprise приложения
- Cloud сервисы'''
        )

        self.stdout.write(self.style.SUCCESS(f'Создано {Language.objects.count()} языков программирования'))

        # Библиотеки для Python
        Library.objects.bulk_create([
            Library(
                name='Django',
                language=python,
                description='''Django - это высокоуровневый веб-фреймворк на Python, который способствует быстрой разработке и чистому, прагматичному дизайну. Построенный опытными разработчиками, он берёт на себя большую часть хлопот веб-разработки, поэтому вы можете сосредоточиться на написании своего приложения без необходимости изобретать велосипед.

Django включает десятки дополнений, которые можно использовать для решения общих задач веб-разработки. Django заботится о безопасности пользователя, помогая вам избежать многих распространённых ошибок безопасности, таких как SQL-инъекции, межсайтовый скриптинг, подделка межсайтовых запросов и кликджекинг.''',
                short_description='Высокоуровневый веб-фреймворк для быстрой разработки',
                version='5.0.1',
                website='https://www.djangoproject.com',
                github_url='https://github.com/django/django',
                documentation_url='https://docs.djangoproject.com',
                category='Web Framework',
                downloads=50000000,
                stars=75000,
                license='BSD-3-Clause'
            ),
            Library(
                name='Flask',
                language=python,
                description='''Flask - это микрофреймворк для веб-разработки на Python. Он классифицируется как микрофреймворк, потому что не требует конкретных инструментов или библиотек. У него нет уровня абстракции базы данных, проверки форм или любых других компонентов, где существующие сторонние библиотеки обеспечивают общие функции.

Flask поддерживает расширения, которые могут добавлять функции приложения так, как если бы они были реализованы в самом Flask. Расширения существуют для объектно-реляционных преобразователей, проверки форм, обработки загрузок, различных технологий открытой аутентификации и нескольких распространённых инструментов, связанных с фреймворками.''',
                short_description='Гибкий микрофреймворк для веб-приложений',
                version='3.0.0',
                website='https://flask.palletsprojects.com',
                github_url='https://github.com/pallets/flask',
                documentation_url='https://flask.palletsprojects.com/en/3.0.x/',
                category='Web Framework',
                downloads=45000000,
                stars=65000,
                license='BSD-3-Clause'
            ),
            Library(
                name='NumPy',
                language=python,
                description='''NumPy - это фундаментальный пакет для научных вычислений на Python. Он предоставляет многомерный объект массива, различные производные объекты (такие как маскированные массивы и матрицы) и набор подпрограмм для быстрых операций с массивами, включая математические, логические, манипуляции с формой, сортировку, выбор, ввод-вывод, дискретные преобразования Фурье, базовую линейную алгебру, базовые статистические операции, случайное моделирование и многое другое.

NumPy является основой экосистемы научных вычислений Python. Многие другие популярные библиотеки, такие как pandas, SciPy и scikit-learn, построены на основе NumPy.''',
                short_description='Фундаментальный пакет для научных вычислений',
                version='1.26.3',
                website='https://numpy.org',
                github_url='https://github.com/numpy/numpy',
                documentation_url='https://numpy.org/doc/',
                category='Data Science',
                downloads=80000000,
                stars=25000,
                license='BSD-3-Clause'
            ),
            Library(
                name='Pandas',
                language=python,
                description='''Pandas - это быстрая, мощная, гибкая и простая в использовании библиотека для анализа и манипулирования данными с открытым исходным кодом, построенная на основе языка программирования Python.

Pandas предоставляет высокопроизводительные, простые в использовании структуры данных и инструменты анализа данных. Две основные структуры данных pandas, Series (одномерная) и DataFrame (двумерная), обрабатывают подавляющее большинство типичных случаев использования в финансах, статистике, социальных науках и многих областях инженерии.''',
                short_description='Мощная библиотека для анализа данных',
                version='2.2.0',
                website='https://pandas.pydata.org',
                github_url='https://github.com/pandas-dev/pandas',
                documentation_url='https://pandas.pydata.org/docs/',
                category='Data Science',
                downloads=70000000,
                stars=41000,
                license='BSD-3-Clause'
            ),
            Library(
                name='Requests',
                language=python,
                description='''Requests - это элегантная и простая HTTP-библиотека для Python, построенная для людей. Requests позволяет отправлять HTTP/1.1 запросы чрезвычайно легко. Нет необходимости вручную добавлять строки запроса к вашим URL или кодировать данные POST в форме.

Requests автоматически декодирует gzip и deflate кодирование ответов, автоматически распаковывает JSON, поддерживает международные домены и URL, сохраняет куки между запросами, автоматически следует за перенаправлениями, поддерживает загрузку файлов, таймауты, потоковые загрузки и многое другое.''',
                short_description='HTTP-библиотека для Python',
                version='2.31.0',
                website='https://requests.readthedocs.io',
                github_url='https://github.com/psf/requests',
                documentation_url='https://requests.readthedocs.io/en/latest/',
                category='HTTP Client',
                downloads=150000000,
                stars=51000,
                license='Apache-2.0'
            ),
        ])

        # Библиотеки для JavaScript
        Library.objects.bulk_create([
            Library(
                name='React',
                language=javascript,
                description='''React - это JavaScript-библиотека для создания пользовательских интерфейсов. React позволяет создавать инкапсулированные компоненты, которые управляют своим собственным состоянием, а затем компоновать их для создания сложных пользовательских интерфейсов.

Поскольку логика компонентов написана на JavaScript, а не в шаблонах, вы можете легко передавать богатые данные через ваше приложение и держать состояние вне DOM. React может рендерить на сервере с помощью Node и питать мобильные приложения с помощью React Native.''',
                short_description='JavaScript-библиотека для создания пользовательских интерфейсов',
                version='18.2.0',
                website='https://react.dev',
                github_url='https://github.com/facebook/react',
                documentation_url='https://react.dev/learn',
                category='Frontend Framework',
                downloads=20000000,
                stars=220000,
                license='MIT'
            ),
            Library(
                name='Vue.js',
                language=javascript,
                description='''Vue.js - это прогрессивный JavaScript-фреймворк для создания пользовательских интерфейсов. В отличие от других монолитных фреймворков, Vue разработан с нуля, чтобы быть постепенно адаптируемым.

Основная библиотека сосредоточена только на слое представления, и её легко подобрать и интегрировать с другими библиотеками или существующими проектами. С другой стороны, Vue также полностью способен работать с современными инструментами и поддерживающими библиотеками для создания сложных одностраничных приложений.''',
                short_description='Прогрессивный JavaScript-фреймворк',
                version='3.4.15',
                website='https://vuejs.org',
                github_url='https://github.com/vuejs/vue',
                documentation_url='https://vuejs.org/guide/',
                category='Frontend Framework',
                downloads=8000000,
                stars=205000,
                license='MIT'
            ),
            Library(
                name='Express.js',
                language=javascript,
                description='''Express - это минималистичный и гибкий веб-фреймворк для Node.js, предоставляющий надёжный набор функций для веб и мобильных приложений. С помощью множества доступных HTTP-утилит и промежуточного программного обеспечения, создание надёжного API становится быстрым и лёгким.

Express предоставляет тонкий слой фундаментальных функций веб-приложений, не скрывая функции Node.js, которые вы знаете и любите. Множество популярных фреймворков основаны на Express.''',
                short_description='Минималистичный веб-фреймворк для Node.js',
                version='4.18.2',
                website='https://expressjs.com',
                github_url='https://github.com/expressjs/express',
                documentation_url='https://expressjs.com/en/guide/routing.html',
                category='Backend Framework',
                downloads=25000000,
                stars=63000,
                license='MIT'
            ),
            Library(
                name='Lodash',
                language=javascript,
                description='''Lodash - это современная утилитарная JavaScript-библиотека, предоставляющая модульность, производительность и дополнительные возможности. Lodash делает JavaScript проще, убирая хлопоты работы с массивами, числами, объектами, строками и т.д.

Модульные методы Lodash отлично подходят для итерации по массивам, объектам и строкам, манипулирования и тестирования значений, создания составных функций. Lodash доступен в различных сборках и форматах модулей.''',
                short_description='Утилитарная JavaScript-библиотека',
                version='4.17.21',
                website='https://lodash.com',
                github_url='https://github.com/lodash/lodash',
                documentation_url='https://lodash.com/docs/',
                category='Utility',
                downloads=40000000,
                stars=58000,
                license='MIT'
            ),
            Library(
                name='Axios',
                language=javascript,
                description='''Axios - это простой в использовании HTTP-клиент на основе промисов для браузера и Node.js. Axios предоставляет единый API для выполнения XMLHttpRequests и http-запросов Node.

Axios поддерживает Promise API, перехватывает запросы и ответы, преобразует данные запроса и ответа, отменяет запросы, автоматически преобразует данные JSON, защищает от XSRF на стороне клиента.''',
                short_description='HTTP-клиент на основе промисов',
                version='1.6.5',
                website='https://axios-http.com',
                github_url='https://github.com/axios/axios',
                documentation_url='https://axios-http.com/docs/intro',
                category='HTTP Client',
                downloads=35000000,
                stars=103000,
                license='MIT'
            ),
        ])

        # Библиотеки для Java
        Library.objects.bulk_create([
            Library(
                name='Spring Framework',
                language=java,
                description='''Spring Framework - это всеобъемлющая модель программирования и настройки для современных корпоративных Java-приложений. Spring предоставляет инфраструктурную поддержку на уровне приложения: вы фокусируетесь на бизнес-логике вашего приложения, не беспокоясь об окружении.

Spring Framework состоит из функций, организованных в около 20 модулей. Эти модули сгруппированы в Core Container, Data Access/Integration, Web, AOP (Aspect Oriented Programming), Instrumentation и Test.''',
                short_description='Всеобъемлющий фреймворк для Java-приложений',
                version='6.1.3',
                website='https://spring.io/projects/spring-framework',
                github_url='https://github.com/spring-projects/spring-framework',
                documentation_url='https://docs.spring.io/spring-framework/reference/',
                category='Application Framework',
                downloads=15000000,
                stars=54000,
                license='Apache-2.0'
            ),
            Library(
                name='Hibernate',
                language=java,
                description='''Hibernate ORM - это стабильный объектно-реляционный маппинг (ORM) фреймворк для Java. Hibernate отображает Java-классы на таблицы базы данных (и Java-типы данных на SQL-типы данных), избавляя разработчика от 95% общих задач по сохранению данных.

Hibernate не только заботится о отображении из Java-классов в таблицы базы данных (и из Java-типов данных в SQL-типы данных), но также предоставляет возможности запроса и извлечения данных и может значительно сократить время разработки.''',
                short_description='ORM фреймворк для Java',
                version='6.4.1',
                website='https://hibernate.org',
                github_url='https://github.com/hibernate/hibernate-orm',
                documentation_url='https://hibernate.org/orm/documentation/',
                category='ORM',
                downloads=8000000,
                stars=5800,
                license='LGPL-2.1'
            ),
            Library(
                name='Apache Maven',
                language=java,
                description='''Apache Maven - это инструмент управления и понимания проектов программного обеспечения. На основе концепции объектной модели проекта (POM), Maven может управлять сборкой проекта, отчётностью и документацией из центрального фрагмента информации.

Maven использует декларативный подход, где структура проекта и содержимое описываются, а не как задачи, которые должны быть выполнены как в Ant. Это помогает сделать сборки более стандартизированными.''',
                short_description='Инструмент управления проектами и сборки',
                version='3.9.6',
                website='https://maven.apache.org',
                github_url='https://github.com/apache/maven',
                documentation_url='https://maven.apache.org/guides/',
                category='Build Tool',
                downloads=5000000,
                stars=4100,
                license='Apache-2.0'
            ),
            Library(
                name='JUnit',
                language=java,
                description='''JUnit - это простой фреймворк для написания повторяемых тестов. Это экземпляр архитектуры xUnit для фреймворков модульного тестирования. JUnit продвигает идею "сначала тестирование", которая подчёркивает настройку тестовых данных для фрагмента кода, который можно протестировать сначала, а затем может быть реализован.

JUnit предоставляет аннотации для идентификации тестовых методов, утверждения для тестирования ожидаемых результатов, поддержку предположений тестов и многое другое.''',
                short_description='Фреймворк для модульного тестирования',
                version='5.10.1',
                website='https://junit.org/junit5/',
                github_url='https://github.com/junit-team/junit5',
                documentation_url='https://junit.org/junit5/docs/current/user-guide/',
                category='Testing',
                downloads=12000000,
                stars=8300,
                license='EPL-2.0'
            ),
        ])

        # Библиотеки для C++
        Library.objects.bulk_create([
            Library(
                name='Boost',
                language=cpp,
                description='''Boost предоставляет бесплатные рецензированные переносимые библиотеки C++ исходного кода. Мы подчёркиваем библиотеки, которые хорошо работают со стандартной библиотекой C++. Библиотеки Boost предназначены для широкого применения и полезны в широком спектре приложений.

Лицензия Boost предназначена для поощрения как коммерческого, так и некоммерческого использования. Многие библиотеки Boost были приняты в стандарт C++, включая smart pointers, thread, filesystem, regex и многие другие.''',
                short_description='Набор переносимых библиотек C++',
                version='1.84.0',
                website='https://www.boost.org',
                github_url='https://github.com/boostorg/boost',
                documentation_url='https://www.boost.org/doc/',
                category='Utility Library',
                downloads=2000000,
                stars=6500,
                license='BSL-1.0'
            ),
            Library(
                name='Qt',
                language=cpp,
                description='''Qt - это кроссплатформенный фреймворк для разработки приложений, который позволяет запускать программное обеспечение на различных программных и аппаратных платформах практически без изменений в базовом коде, оставаясь при этом мощным и быстрым нативным приложением.

Qt используется на множестве платформ и отраслей - от потребительской электроники до медицинских устройств и промышленных систем. Развивая приложения с Qt, вы можете запускать их на различных платформах без переписывания исходного кода.''',
                short_description='Кроссплатформенный фреймворк для разработки приложений',
                version='6.6.1',
                website='https://www.qt.io',
                github_url='https://github.com/qt/qt5',
                documentation_url='https://doc.qt.io',
                category='GUI Framework',
                downloads=1500000,
                stars=4100,
                license='LGPL-3.0'
            ),
            Library(
                name='OpenCV',
                language=cpp,
                description='''OpenCV (Open Source Computer Vision Library) - это библиотека с открытым исходным кодом для компьютерного зрения и машинного обучения. OpenCV была создана для предоставления общей инфраструктуры для приложений компьютерного зрения и для ускорения использования машинного восприятия в коммерческих продуктах.

Библиотека имеет более 2500 оптимизированных алгоритмов, которые включают полный набор как классических, так и современных алгоритмов компьютерного зрения и машинного обучения.''',
                short_description='Библиотека для компьютерного зрения',
                version='4.9.0',
                website='https://opencv.org',
                github_url='https://github.com/opencv/opencv',
                documentation_url='https://docs.opencv.org',
                category='Computer Vision',
                downloads=3000000,
                stars=75000,
                license='Apache-2.0'
            ),
        ])

        # Библиотеки для C#
        Library.objects.bulk_create([
            Library(
                name='ASP.NET Core',
                language=csharp,
                description='''ASP.NET Core - это кроссплатформенный высокопроизводительный фреймворк с открытым исходным кодом для создания современных облачных приложений, подключённых к Интернету. С помощью ASP.NET Core вы можете создавать веб-приложения и сервисы, приложения IoT и мобильные бэкенды.

ASP.NET Core работает на .NET, который поддерживает Windows, macOS и Linux. Он обеспечивает быструю разработку, простое развёртывание в облаке и может быть размещён на IIS, Nginx, Apache, Docker или самостоятельно размещён в вашем собственном процессе.''',
                short_description='Кроссплатформенный веб-фреймворк',
                version='8.0',
                website='https://dotnet.microsoft.com/apps/aspnet',
                github_url='https://github.com/dotnet/aspnetcore',
                documentation_url='https://docs.microsoft.com/aspnet/core',
                category='Web Framework',
                downloads=10000000,
                stars=34000,
                license='MIT'
            ),
            Library(
                name='Entity Framework Core',
                language=csharp,
                description='''Entity Framework Core - это современный объектно-реляционный маппер (ORM) для .NET. Он поддерживает LINQ-запросы, отслеживание изменений, обновления и миграции схемы. EF Core работает со многими базами данных, включая SQL Database (on-premises и Azure), SQLite, MySQL, PostgreSQL и Azure Cosmos DB.

EF Core является лёгким, расширяемым и кроссплатформенным преемником популярной технологии доступа к данным Entity Framework.''',
                short_description='Современный ORM для .NET',
                version='8.0',
                website='https://docs.microsoft.com/ef/core/',
                github_url='https://github.com/dotnet/efcore',
                documentation_url='https://docs.microsoft.com/ef/core/',
                category='ORM',
                downloads=8000000,
                stars=13500,
                license='MIT'
            ),
            Library(
                name='Newtonsoft.Json',
                language=csharp,
                description='''Json.NET - это популярный высокопроизводительный JSON-фреймворк для .NET. Json.NET делает работу с JSON простой. Он обеспечивает быструю сериализацию и десериализацию JSON, мощную обработку JSON с LINQ to JSON и гибкую настройку сериализации JSON.

Json.NET поддерживает многие расширенные .NET функции, такие как nullable типы, коллекции, обобщённые типы. Он также имеет обширную поддержку различных сценариев, включая работу с динамическими типами, пользовательскими конвертерами и многим другим.''',
                short_description='Популярный JSON-фреймворк для .NET',
                version='13.0.3',
                website='https://www.newtonsoft.com/json',
                github_url='https://github.com/JamesNK/Newtonsoft.Json',
                documentation_url='https://www.newtonsoft.com/json/help/html/Introduction.htm',
                category='Serialization',
                downloads=500000000,
                stars=10500,
                license='MIT'
            ),
            Library(
                name='Unity',
                language=csharp,
                description='''Unity Container (Dependency Injection) - это лёгкий, расширяемый контейнер внедрения зависимостей. Он облегчает создание слабосвязанных приложений и предоставляет разработчикам следующие преимущества: упрощённое создание объектов, требование зависимостей при создании, гибкость отложенного указания зависимостей во время выполнения.

Unity упрощает управление временем жизни объектов, перехват и интероперабельность.''',
                short_description='Контейнер внедрения зависимостей',
                version='5.11.11',
                website='https://github.com/unitycontainer/unity',
                github_url='https://github.com/unitycontainer/unity',
                documentation_url='https://unitycontainer.github.io',
                category='Dependency Injection',
                downloads=5000000,
                stars=1700,
                license='Apache-2.0'
            ),
        ])

        self.stdout.write(self.style.SUCCESS(f'Создано {Library.objects.count()} библиотек'))
        self.stdout.write(self.style.SUCCESS('Загрузка данных завершена успешно!'))
