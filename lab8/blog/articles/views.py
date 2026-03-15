from django.shortcuts import render
from .models import Article
from django.http import Http404, HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})

def get_article(request, article_id):
    try:
        post = Article.objects.get(id=article_id)
        return render(request, 'article.html', {'post': post})
    except Article.DoesNotExist:
        raise Http404

def create_post(request):
    if request.user.is_anonymous:
        raise Http404

    if request.method == "POST":
        # обработать данные формы, если метод POST
        form = {
            'text': request.POST.get('text', ''),
            'title': request.POST.get('title', '')
        }
        # в словаре form будет храниться информация, введенная пользователем

        if form['text'] and form['title']:
            # если поля заполнены без ошибок

            if Article.objects.filter(title=form['title']).exists():
                # если наименование статьи не уникально
                form['errors'] = "Статья с таким названием уже существует"
                return render(request, 'create_post.html', {'form': form})

            article = Article.objects.create(
                text=form['text'],
                title=form['title'],
                author=request.user
            )
            return HttpResponseRedirect(reverse('get_article', args=(article.id,)))
            # перейти на страницу поста

        else:
            form['errors'] = "Не все поля заполнены"
            return render(request, 'create_post.html', {'form': form})

    else:
        # просто вернуть страницу с формой, если метод GET
        return render(request, 'create_post.html', {})

def register_view(request):
    if request.method == "POST":
        # получаем пользовательские данные, логин, пароль, email
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email', '')

        if not username or not password:
            # если логин или пароль не заполнен
            return render(request, 'register.html', {
                'error': 'Заполните все поля',
                'username': username,
                'email': email
            })

        if User.objects.filter(username=username).exists():
            # если пользователь с таким логином есть в базе данных
            return render(request, 'register.html', {'error': 'Пользователь уже существует'})

        # создание пользователя в базе данных
        user = User.objects.create_user(username=username, password=password, email=email)
        # авторизация пользователя
        login(request, user)
        # переброс на главную страницу со всеми записями
        return HttpResponseRedirect(reverse('archive'))
    else:
        # показываем пустую форму регистрации
        return render(request, 'register.html')

def login_view(request):
    if request.method == "POST":
        #получаем логин/пароль из формы
        username = request.POST.get('username')
        password = request.POST.get('password')

        # проверка логина/пароля через authenticate
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # авторизация
            login(request, user)
            # # переброс на главную страницу со всеми записями
            return HttpResponseRedirect(reverse('archive'))
        else:
            # если авторизация не прошла
            return render(request, 'login.html', {'error': 'Неверный логин или пароль'})
    else:
        # показываем пустую форму входа
        return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse('archive'))
