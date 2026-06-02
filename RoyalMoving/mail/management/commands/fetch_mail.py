from django.core.management.base import BaseCommand
from dotenv import load_dotenv
import os
import openrouteservice
from staticmap import StaticMap, Line, CircleMarker
import imaplib
import email

from mail.models import MailMessage, MailParser, parse_form

class Command(BaseCommand):
    help = "Fetch new emails"

    def handle(self, *args, **kwargs):
        imap = imaplib.IMAP4_SSL("imap.gmail.com")
        load_dotenv()
        imap.login(
            os.getenv("EMAIL_LOGIN"),
            os.getenv("EMAIL_PASSWORD")
        )

        imap.select("INBOX", readonly=True)

        last_uid = MailMessage.get_last_uid()

        #status, messages = imap.uid("search", None, "ALL")
        status, messages = imap.uid("search", None, f'(UID {last_uid+1}:* HEADER Subject "New order")')
        uids = messages[0].split()

        for uid in uids:
            id = int(uid)

            if id <= last_uid:
                continue

            status, data = imap.uid("fetch", str(id), "(RFC822)")
            msg = email.message_from_bytes(data[0][1])
            body = ''
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    body = part.get_payload(decode=True).decode(errors="ignore")

            data = parse_form(body)

            mes = MailMessage.objects.create(
                uid=id,
                sender=msg["From"],
                subject=msg["Subject"],
                body=body,
                Address1=data.get("Address1"),
                Address1_latitude = float(data.get("Address1_latitude")) if data.get("Address1_latitude") else None,
                Address1_longitude = float(data.get("Address1_longitude")) if data.get("Address1_longitude") else None,
                Address2=data.get("Address2"),
                Address2_latitude = float(data.get("Address2_latitude")) if data.get("Address2_latitude") else None,
                Address2_longitude = float(data.get("Address2_longitude")) if data.get("Address2_longitude") else None,
                MoveSize=data.get("MoveSize"),
                ChooseData=data.get("ChooseData"),
                YourName=data.get("YourName"),
                YourEmail=data.get("YourEmail"),
                PhoneNumber=data.get("PhoneNumber"),
                HowFindUs=data.get("HowFindUs"),
                UtmSource=data.get("UtmSource"),
                UtmMedium=data.get("UtmMedium")
            )

            if mes.Address1_longitude and mes.Address1_latitude and mes.Address2_longitude and mes.Address2_latitude:
                API_KEY = os.getenv("ORS_API_KEY")
                client = openrouteservice.Client(key=API_KEY)
                start = (mes.Address1_longitude, mes.Address1_latitude)
                end = (mes.Address2_longitude, mes.Address2_latitude)
            
                route = client.directions(
                    coordinates=[start, end],
                    profile='driving-car',
                    format='geojson'
                )

                coords = route['features'][0]['geometry']['coordinates']
                m = StaticMap(800, 600)
                # линия маршрута
                line = Line(coords, 'blue', 4)
                m.add_line(line)
                # маркеры
                m.add_marker(CircleMarker(start, 'green', 12))
                m.add_marker(CircleMarker(end, 'red', 12))
                
                image = m.render()
                map = image.save(f'media/maps/mes_{mes.id}.png')
                mes.map = f'maps/mes_{mes.id}.png'
                mes.save()

            #imap.uid("store", uid, "+FLAGS", "\\Seen")
            last_uid = id

        imap.logout()