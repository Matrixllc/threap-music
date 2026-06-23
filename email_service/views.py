from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
from django.conf import settings
from django.core.mail import EmailMessage
from django.core.mail import send_mail


# def send_email(subject, body, email):
# try:
#     email_msg = EmailMessage(subject, body, settings.EMAIL_HOST_USER, [settings.EMAIL_HOST_USER], reply_to=[email])
#     email_msg.send()
#     print("Message sent :)")
#     return "Message sent :)"
# except:
#     print("Message failed, try again later :(")
#     return "Message failed, try again later :("


def send_test(request):
    if not settings.TEST_EMAIL_RECIPIENTS:
        return HttpResponse("Set TEST_EMAIL_RECIPIENTS before sending a test email.", status=400)

    return HttpResponse(send_mail(
        "SOJO Support Test",
        "test-body",
        settings.DEFAULT_FROM_EMAIL,
        settings.TEST_EMAIL_RECIPIENTS,
        auth_user=settings.EMAIL_HOST_USER,
        auth_password=settings.EMAIL_HOST_PASSWORD,
        fail_silently=False,
    ))
