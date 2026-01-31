from django.shortcuts import render, redirect
from django.views import View
from .models import Post
from .forms import PostForm

class PostListView(View):

    def get(self, request):
        form = PostForm()
        posts = Post.objects.all().order_by('-created_at')
        return render(request, 'blog/post_list.html', {
            'form': form,
            'posts': posts
        })

    def post(self, request):
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post-list')

        posts = Post.objects.all().order_by('-created_at')
        return render(request, 'blog/post_list.html', {
            'form': form,
            'posts': posts
        })
    
from django.views.generic import DetailView
from .models import Post

class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'



