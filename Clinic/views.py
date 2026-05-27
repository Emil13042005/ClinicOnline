from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseNotFound, Http404, HttpResponsePermanentRedirect
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.template.loader import render_to_string
from django.template.defaultfilters import slugify

from Clinic.forms import AddPostForm, UploadFileForm
from Clinic.models import Clinic, Category, TagPost, UploadFiles

menu = [{'title': "О сайте", 'url_name': 'about'},
{'title': "Запись к врачу", 'url_name':
'appointment'},
{'title': "Обратная связь", 'url_name':
'contact'},
{'title': "🤖 Помощник", 'url_name': 'faq'},
{'title': "🗺️ Карта", 'url_name': 'map'},
]

data_db = [
    {'id': 1, 'title': 'Иванова А.А.', 'content': 'Врач-терапевт высшей категории, стаж работы более 15 лет. '
                                                  'Специализируется на диагностике и лечении заболеваний сердечно-сосудистой, '
                                                  'дыхательной и пищеварительной систем. Награждена грамотой Министерства '
                                                  'здравоохранения за вклад в развитие первичной медицинской помощи.',
     'is_available': True},
    {'id': 2, 'title': 'Петров Б.Б.', 'content': 'Опытный хирург с 12-летним стажем, специализируется на плановой '
                                                 'и экстренной хирургии. Выполняет более 200 успешных операций в год, '
                                                 'владеет современными малоинвазивными методиками. '
                                                 'Член Ассоциации хирургов России.',
     'is_available': True},
    {'id': 3, 'title': 'Сидорова В.В.', 'content': 'Детский врач-педиатр, кандидат медицинских наук. '
                                                   'Более 10 лет помогает детям оставаться здоровыми, '
                                                   'специализируется на профилактике и лечении детских инфекционных заболеваний. '
                                                   'Автор 15 научных публикаций по педиатрии.',
     'is_available': True},
]
cats_db = [
    {'id': 1, 'name': 'Терапевты'},
    {'id': 2, 'name': 'Хирурги'},
    {'id': 3, 'name': 'Педиатры'},
    {'id': 4, 'name': 'Окулисты'},
    {'id': 5, 'name': 'Стоматологи'},
]

def index(request):
    posts = Clinic.published.all()
    data = {
        'title': 'ClinicOnline',
        'menu': menu,
        'posts': posts,
        'cat_selected': 0,
        }
    return render(request, 'Clinic/index.html', context=data)


@login_required
def about(request):
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        # handle_uploaded_file(request.FILES['file_upload'])
        if form.is_valid():
            # handle_uploaded_file(form.cleaned_data['file'])
            fp = UploadFiles(file=form.cleaned_data['file'])
            fp.save()
    else:
        form = UploadFileForm()
    return render(request, 'Clinic/about.html', {'title': 'О сайте', 'menu': menu, 'form': form})


def show_post(request, post_slug):
    post = get_object_or_404(Clinic, slug=post_slug)
    data = {
        'title': post.title,
        'menu': menu,
        'post': post,
        'cat_selected': 1,
    }
    return render(request, 'Clinic/post.html', data)

@login_required
def addpage(request):
    if request.method == 'POST':
        form = AddPostForm(request.POST, request.FILES)
        if form.is_valid():
            # print(form.cleaned_data)
            #try:
            #    Clinic.objects.create(**form.cleaned_data)
            #    return redirect('home')
            #except:
            #   form.add_error(None, 'Ошибка добавленияпоста')
            form.save()
            return redirect('home')
    else:
        form = AddPostForm()

    form = AddPostForm()
    data= {
        'menu': menu,
        'title': 'Запись к врачу',
        'form': form

    }
    return render(request, 'Clinic/addpage.html', data)

def form_valid(self, form):
    w = form.save(commit=False)

    w.author = self.request.user
    return super().form_valid(form)


def contact(request):
    return HttpResponse("Обратная связь")


def login(request):
    return HttpResponse("Авторизация")


def page_not_found(request, exception):
    return HttpResponseNotFound('<h1>Страница ненайдена</h1>')

def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    posts = Clinic.published.filter(cat_id=category.pk)
    data = {
        'title': f'Рубрика: {category.name}',
        'menu': menu,
        'posts': posts,
        'cat_selected': category.pk,
        }
    return render(request, 'Clinic/index.html', context=data)

def show_tag_postlist(request, tag_slug):
    tag = get_object_or_404(TagPost, slug=tag_slug)
    posts = tag.tags.filter(is_published=Clinic.Status.PUBLISHED)
    data = {
        'title': f'Тег: {tag.tag}',
        'menu': menu,
        'posts': posts,
        'cat_selected': None,
    }
    return render(request, 'clinic/index.html', context=data)

#def handle_uploaded_file(f):
#    with open(f"uploads/{f.name}", "wb+") as destination:
#       for chunk in f.chunks():
#            destination.write(chunk)

from django.shortcuts import render
from .forms import FAQForm
from .openrouter import ask_openrouter


def faq_view(request):
    answer = None
    if request.method == "POST":
        form = FAQForm(request.POST)
        if form.is_valid():
            question = form.cleaned_data["question"]
            answer = ask_openrouter(question)
    else:
        form = FAQForm()

    return render(request, "clinic/faq.html", {"form": form, "answer": answer})

def map_view(request):
    return render(request, 'clinic/map.html')