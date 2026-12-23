from django.test import TestCase

from .forms import CommentForm


class TestCommentForm(TestCase):
    """Checks for the comment form."""

    def test_form_is_valid(self):
        """A comment with some text is accepted."""
        comment_form = CommentForm({"body": "This is a great post"})
        self.assertTrue(comment_form.is_valid(), msg="Form is invalid")

    def test_form_is_invalid(self):
        """An empty comment is rejected."""
        comment_form = CommentForm({"body": ""})
        self.assertFalse(comment_form.is_valid(), msg="Form is valid")