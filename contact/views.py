from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm

def contact_form(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            message = form.cleaned_data["message"]


            full_message = (
                f"【名前】\n{name}\n\n"
                f"【メールアドレス】\n{email}\n\n"
                f"【お問い合わせ内容】\n{message}"
            )

            send_mail(
                subject=f"お問い合わせ from {name}",
                message=full_message,   
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,
            )

            return redirect("contact:done")

    else:
        form = ContactForm()

    return render(request, "contact/form.html", {"form": form})

def contact_done(request):
    return render(request, "contact/done.html")
