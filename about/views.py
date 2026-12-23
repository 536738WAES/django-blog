from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import CollaborateForm
from .models import About


def about_me(request):
    """
    Show the latest About text and handle the collaboration form.

    **Context**

    ``about``
        The most recently updated :model:`about.About`.
    ``collaborate_form``
        An instance of :form:`about.CollaborateForm`.

    **Template**

    :template:`about/about.html`
    """
    about = About.objects.all().order_by("-updated_on").first()

    if request.method == "POST":
        collaborate_form = CollaborateForm(data=request.POST)
        if collaborate_form.is_valid():
            collaborate_form.save()
            messages.success(request, "Thanks, your message has been sent.")
            return redirect("about")
    else:
        collaborate_form = CollaborateForm()

    return render(
        request,
        "about/about.html",
        {"about": about, "collaborate_form": collaborate_form},
    )
