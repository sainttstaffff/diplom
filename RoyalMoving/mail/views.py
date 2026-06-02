from django.shortcuts import render
from .models import MailMessage

# Create your views here.
def messages(request):
    messages = MailMessage.objects.filter(accepted=None)
    return render(request, 'messages.html', {'messages': messages})

def mes_info(request, id_mes):
    message = MailMessage.objects.get(id=id_mes)
    return render(request, 'message_info.html', {'message': message})