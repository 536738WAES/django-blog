from django.test import TestCase

from .forms import CollaborateForm


class TestCollaborateForm(TestCase):
    """Checks for the collaboration form."""

    def test_form_is_valid(self):
        """A fully completed form is accepted."""
        form = CollaborateForm({
            "name": "Pip",
            "email": "test@test.com",
            "message": "Hello!",
        })
        self.assertTrue(form.is_valid(), msg="Form is not valid")

    def test_name_is_required(self):
        """A missing name is rejected."""
        form = CollaborateForm({
            "name": "",
            "email": "test@test.com",
            "message": "Hello!",
        })
        self.assertFalse(form.is_valid(), msg="Accepted without a name")

    def test_email_is_required(self):
        """A missing email is rejected."""
        form = CollaborateForm({
            "name": "Pip",
            "email": "",
            "message": "Hello!",
        })
        self.assertFalse(form.is_valid(), msg="Accepted without an email")

    def test_message_is_required(self):
        """A missing message is rejected."""
        form = CollaborateForm({
            "name": "Pip",
            "email": "test@test.com",
            "message": "",
        })
        self.assertFalse(form.is_valid(), msg="Accepted without a message")