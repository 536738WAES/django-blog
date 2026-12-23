from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views import generic
from django.views.decorators.http import require_POST

from .forms import CommentForm
from .models import Comment, Post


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


@require_POST
@login_required
def comment_edit(request, slug, comment_id):
    """Update your own comment. It then needs approving again."""
    comment = get_object_or_404(
        Comment, pk=comment_id, post__slug=slug, author=request.user
    )
    comment_form = CommentForm(data=request.POST, instance=comment)

    if comment_form.is_valid():
        comment = comment_form.save(commit=False)
        comment.approved = False
        comment.save()
        messages.success(request, "Comment updated and awaiting approval")
    else:
        messages.error(request, "Comment not updated", extra_tags="danger")

    return redirect("post_detail", slug=slug)


@require_POST
@login_required
def comment_delete(request, slug, comment_id):
    """Delete your own comment."""
    comment = get_object_or_404(
        Comment, pk=comment_id, post__slug=slug, author=request.user
    )
    comment.delete()
    messages.success(request, "Comment deleted")

    return redirect("post_detail", slug=slug)