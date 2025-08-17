# -*- coding: utf-8 -*-

from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

class SendEmail:
    def sendmail(To):
         From = 'graduationproject896@gmail.com'

         msg = MIMEMultipart()
         msg['Subject'] = 'GP project'
         msg['From'] = From
         msg['To'] = To
         from getlocationClass import GetLocation
         location=GetLocation.getLocation()
         msg.attach(MIMEText(location))
         fp = open('C:/Users/Shrooq/Desktop/GP/gp2/dataset0.jpg','rb')
         msgImage = MIMEImage(fp.read())
         fp.close()
         msg.attach(msgImage)
         import smtplib
         server = smtplib.SMTP('smtp.gmail.com',587)
         server.starttls()
         server.login('graduationproject896@gmail.com', '19192019')
         server.sendmail(From, To, msg.as_string())
         server.quit()
         
        