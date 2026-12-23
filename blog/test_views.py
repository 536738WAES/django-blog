from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import CommentForm
from .models import Comment, Post


class TestBlogViews(TestCase):
    """Checks for the blog pages."""

    def setUp(self):
        """Make a user and a post before each test."""
        self.user = User.objects.create_superuser(
            username="myUsername",
            password="myPassword",
            email="test@test.com",
        )
        self.post = Post.objects.create(
            title="Blog title",
            author=self.user,
            slug="blog-title",
            excerpt="Blog excerpt",
            content="Blog content",
            status=1,
        )

    def test_render_post_detail_page_with_comment_form(self):
        """The post page opens and shows the post and comment form."""
        response = self.client.get(reverse("post_detail", args=["blog-title"]))
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Blog title", response.content)
        self.assertIn(b"Blog content", response.content)
        self.assertIsInstance(response.context["comment_form"], CommentForm)

    def test_successful_comment_submission(self):
        """A logged-in user can comment, and it waits for approval."""
        self.client.login(username="myUsername", password="myPassword")
        response = self.client.post(
            reverse("post_detail", args=["blog-title"]),
            {"body": "This is a test comment."},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"Comment submitted and awaiting approval", response.content
        )
        comment = Comment.objects.get()
        self.assertEqual(comment.body, "This is a test comment.")
        self.assertFalse(comment.approved)