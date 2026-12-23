from django.test import TestCase
from django.urls import reverse

from .forms import CollaborateForm
from .models import About, CollaborateRequest


class TestAboutView(TestCase):
    """Checks for the About page."""

    def setUp(self):
        """Make some About text before each test."""
        self.about_content = About.objects.create(
            title="About Me",
            content="This is about me.",
        )

    def test_render_about_page_with_collaborate_form(self):
        """The About page opens and shows the text and form."""
        response = self.client.get(reverse("about"))
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"About Me", response.content)
        self.assertIn(b"This is about me.", response.content)
        self.assertIsInstance(
            response.context["collaborate_form"], CollaborateForm
        )

    def test_successful_collaboration_request_submission(self):
        """A completed form is saved and the visitor is thanked."""
        post_data = {
            "name": "Pip",
            "email": "test@test.com",
            "message": "Hello!",
        }
        response = self.client.post(reverse("about"), post_data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Thanks, your message has been sent.", response.content)
        self.assertEqual(CollaborateRequest.objects.count(), 1)