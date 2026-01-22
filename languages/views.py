from django.views.generic import TemplateView, ListView, DetailView
from django.db.models import QuerySet
from .models import Language, Library


class HomeView(TemplateView):
    template_name = 'languages/home.html'

    def get_context_data(self, **kwargs) -> dict:
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Главная страница'
        return context


class LanguageListView(ListView):
    model = Language
    template_name = 'languages/language-list.html'
    context_object_name = 'languages'
    paginate_by = 10

    def get_queryset(self) -> QuerySet[Language]:
        return Language.objects.all().order_by('popularity_rank', 'name')

    def get_context_data(self, **kwargs) -> dict:
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Языки программирования'
        return context


class LanguageDetailView(DetailView):
    model = Language
    template_name = 'languages/language-detail.html'
    context_object_name = 'language'
    pk_url_kwarg = 'language_id'

    def get_context_data(self, **kwargs) -> dict:
        context = super().get_context_data(**kwargs)
        language = self.get_object()
        context['libraries'] = language.libraries.all().order_by('-stars', 'name')
        context['page_title'] = f'{language.name} - Детали'
        return context


class LibraryListView(ListView):
    model = Library
    template_name = 'languages/library-list.html'
    context_object_name = 'libraries'
    paginate_by = 10

    def get_queryset(self) -> QuerySet[Library]:
        return Library.objects.select_related('language').all().order_by('-stars', 'name')

    def get_context_data(self, **kwargs) -> dict:
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Библиотеки'
        return context


class LibraryDetailView(DetailView):
    model = Library
    template_name = 'languages/library-detail.html'
    context_object_name = 'library'
    pk_url_kwarg = 'library_id'

    def get_queryset(self) -> QuerySet[Library]:
        return Library.objects.select_related('language')

    def get_context_data(self, **kwargs) -> dict:
        context = super().get_context_data(**kwargs)
        library = self.get_object()
        context['related_libraries'] = Library.objects.filter(
            language=library.language
        ).exclude(pk=library.pk).order_by('-stars', 'name')[:5]
        context['page_title'] = f'{library.name} - Детали'
        return context


class LibrariesByLanguageView(ListView):
    model = Library
    template_name = 'languages/libraries-by-language.html'
    context_object_name = 'libraries'
    paginate_by = 10

    def get_queryset(self) -> QuerySet[Library]:
        language_id = self.kwargs['language_id']
        return Library.objects.filter(language_id=language_id).select_related('language').order_by('-stars', 'name')

    def get_context_data(self, **kwargs) -> dict:
        context = super().get_context_data(**kwargs)
        from django.shortcuts import get_object_or_404
        language = get_object_or_404(Language, pk=self.kwargs['language_id'])
        context['language'] = language
        context['page_title'] = f'Библиотеки для {language.name}'
        return context
