from django.db import models

# письмо
class MailMessage(models.Model):
    uid = models.PositiveBigIntegerField(unique=True)
    sender = models.EmailField()
    subject = models.CharField(max_length=1000)
    body = models.TextField()
    Address1 = models.CharField(max_length=1000)
    Address1_latitude = models.FloatField(null=True, default=None)
    Address1_longitude = models.FloatField(null=True, default=None)
    Address2 = models.CharField(max_length=1000)
    Address2_latitude = models.FloatField(null=True, default=None)
    Address2_longitude = models.FloatField(null=True, default=None)
    MoveSize = models.CharField(max_length=1000)
    ChooseData = models.DateField()
    YourName = models.CharField(max_length=1000)
    YourEmail = models.EmailField()
    PhoneNumber = models.CharField(max_length=1000)
    HowFindUs = models.CharField(max_length=1000)
    UtmSource = models.CharField(max_length=1000)
    UtmMedium = models.CharField(max_length=1000)
    accepted = models.DateField(null=True, default=None)
    map = models.ImageField(null=True, default=None)


    #def __init__(self, *args, **kwargs):
    #    super().__init__(*args, **kwargs)

    def __str__(self):
        return f'({self.uid}) {self.subject}'

    def parse(self):
        if len(self.body) < 10:
            return
        print(self.body)

    @classmethod
    def get_last_uid(cls):
        last_mail = cls.objects.order_by('-uid').first()
        if last_mail:
            return last_mail.uid
        return 0  # если писем ещё нет

def parse_form(text):
    result = {}
    for line in text.strip().splitlines():
        if ':' in line:
            key, value = line.split(':', 1)  # только по первому :
            result[key.strip()] = value.strip()
    result['YourEmail'] = result['YourEmail'].split(' ')[0]  # убираем возможные дополнительные слова после email
    return result

class MailParser():
    def __init__(self, uid, subject, sender, body):
        self.uid = uid
        self.subject = subject
        self.sender = sender
        self.body = body.strip()

        mail = MailMessage()
        print(body)
        print('*'*20)