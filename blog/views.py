from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views import generic

from .forms import CommentForm
from .models import Post


class PostList(generic.ListView):
    queryset = Post.objects.filter(status=1)
    template_name = "blog/index.html"
    paginate_by = 6


def post_detail(request, slug):
    """Show one published post, its comments and the comment form."""
    queryset = Post.objects.filter(status=1)
    post = get_object_or_404(queryset, slug=slug)

    if request.method == "POST":
        # Only logged-in visitors can comment.
        if not request.user.is_authenticated:
            return redirect("account_login")

        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.author = request.user
            comment.post = post
            comment.save()
            messages.success(request, "Comment submitted and awaiting approval")
            return redirect("post_detail", slug=slug)
    else:
        comment_form = CommentForm()

    # Approved comments, plus your own that are still waiting.
    visible = Q(approved=True)
    if request.user.is_authenticated:
        visible = visible | Q(author=request.user)
    comments = post.comments.filter(visible).order_by("-created_on")
    comment_count = post.comments.filter(approved=True).count()

    return render(
        request,
        "blog/post_detail.html",
        {
            "post": post,
            "comments": comments,
            "comment_count": comment_count,
            "comment_form": comment_form,
        },
    )