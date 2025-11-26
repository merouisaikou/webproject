from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from .models import Thread, Post
from .forms import ThreadForm, PostForm


def index(request):
    threads = Thread.objects.all().order_by('-created_at')

    q = request.GET.get('q')
    if q:
        threads = threads.filter(title__icontains=q)

    paginator = Paginator(threads, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'bbs/index.html', {
        'page_obj': page_obj,
    })


def detail(request, pk):

    thread = get_object_or_404(Thread, pk=pk)

    # 投稿数
    thread.post_count = thread.posts.count()

    # 親投稿のみ
    posts = thread.posts.filter(parent__isnull=True).order_by('created_at')

    paginator = Paginator(posts, 20)
    page_obj = paginator.get_page(request.GET.get('page'))

    # --------------------------
    # 投稿 & 返信の受付処理
    # --------------------------
    if request.method == 'POST':

        form = PostForm(request.POST, request.FILES)
        parent_id = request.POST.get('parent')

        if form.is_valid():
            post = form.save(commit=False)
            post.thread = thread

            if request.user.is_authenticated:
                post.user = request.user     # ← ログインしてる場合だけセット
            else:
                post.user = None             # ← 匿名投稿

            if parent_id:
                post.parent_id = parent_id

            post.save()

            return redirect('bbs:detail', pk=thread.pk)

    else:
        form = PostForm()

    return render(request, 'bbs/detail.html', {
        'thread': thread,
        'page_obj': page_obj,
        'form': form,
    })


@login_required
def thread_create(request):

    if request.method == 'POST':
        form = ThreadForm(request.POST)

        if form.is_valid():
            thread = form.save(commit=False)

            thread.user = request.user
            thread.save()

            return redirect('bbs:detail', pk=thread.pk)

    else:
        form = ThreadForm()

    return render(request, 'bbs/thread_create.html', {'form': form})


@login_required
def post_delete(request, pk):

    post = get_object_or_404(Post, pk=pk)

    if post.user != request.user and not request.user.is_superuser:
        return redirect('bbs:detail', pk=post.thread.pk)

    if request.method == 'POST':
        thread_id = post.thread.pk
        post.delete()
        return redirect('bbs:detail', pk=thread_id)

    return render(request, 'bbs/post_delete.html', {'post': post})


@login_required
def mypage(request):

    posts = Post.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'bbs/mypage.html', {'posts': posts})
