import threading
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.core.mail import EmailMultiAlternatives

class SendEmailThread(threading.Thread):
    def __init__(self, email):
        self.email = email
        threading.Thread.__init__(self)

    def run(self):  
        self.email.send()


def send_activation_email(recipient_email, activation_url):
    subject = "Activate your account"
    from_email = 'theprince2552@gmail.com'
    to_email = [recipient_email]

    html_content = render_to_string(
        'account/activation_email.html',
        {
            'activation_url': activation_url
        }
    )

    text_content = strip_tags(html_content)

    email = EmailMultiAlternatives(subject, text_content, from_email, to_email)
    email.attach_alternative(html_content, 'text/html')
    email.send()

def send_reset_email(user, reset_link):
    subject = "Reset your password - " + settings.SITE_NAME
    from_email = settings.DEFAULT_FROM_EMAIL
    to_email = [user.email]

    html_content = render_to_string(
        'account/reset_password_email.html',
        {
            'user': user,
            'reset_link': reset_link
        }
    )

    text_content = strip_tags(html_content)

    email = EmailMultiAlternatives(subject, text_content, from_email, to_email)
    email.attach_alternative(html_content, 'text/html')

    SendEmailThread(email).start()