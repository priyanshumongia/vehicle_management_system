from django.core.mail import send_mail
from django.contrib.auth import get_user_model

User = get_user_model()

def send_daily_email():
    users = User.objects.all()

    for user in users:
        send_mail(
            "Cron Test Email (Every Minute)",
            "This email is sent every minute using Django cron.",
            "yourgmail@gmail.com",
            [user.email],
            fail_silently=False,
        )
    
    print("Email sent to all users!")
