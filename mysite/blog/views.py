from django.views import View
from django.shortcuts import render
from .models import Post

class PostListView(View):
    def get(self, request):
        # 1. Query the database
        all_posts = Post.objects.all()

        # 2. Create context dictionary
        context = {
            'all_posts': all_posts
        }

        # 3. Send data to template
        return render(request, 'blog/post_list.html', context)
