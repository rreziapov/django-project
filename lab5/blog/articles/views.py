from django.shortcuts import render
from .models import Article
from django.http import Http404, HttpResponseRedirect
from django.urls import reverse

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
