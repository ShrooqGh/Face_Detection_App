# -*- coding: utf-8 -*-

import cv2
import numpy as np
import traindata


model=traindata.model
traindata.Training_Data.train('C:/Users/Shrooq/Desktop/GP/gp2/dataset/')
face_classifier = cv2.CascadeClassifier('C:/ProgramData/Anaconda3/Library/etc/haarcascades/haarcascade_frontalface_default.xml')
class FaceRecognizer:
    def face_detector(img, size=0.5):
        gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        faces = face_classifier.detectMultiScale(gray, 1.3, 5)
        if faces is ():
             return img, []
        for (x,y,w,h) in faces:
              cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,255),2)
              roi = img[y:y+h, x:x+w]
              roi = cv2.resize(roi, (200, 200))
              return img, roi
                       


cap = cv2.VideoCapture(0)
count=0
while True:
    
    ret, frame = cap.read()
    
    image, face = FaceRecognizer.face_detector(frame)

    try:
        
        
        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
        results = model.predict(face)
        
        if results[1] < 500:
            sucess = int( 100 * (1 - (results[1])/400) )
            display_string = str(sucess) + '% sucess Authorised User'
            
        cv2.putText(image, display_string, (100, 120), cv2.FONT_HERSHEY_COMPLEX, 1, (255,120,150), 2)

        if sucess > 85:
            cv2.putText(image, "Unlocked", (250, 450), cv2.FONT_HERSHEY_COMPLEX, 1, (0,255,0), 2)
            cv2.imshow('Face Recognition', image)
        else:
            cv2.putText(image, "Locked", (250, 450), cv2.FONT_HERSHEY_COMPLEX, 1, (0,0,255), 2)
            cv2.imshow('Face Recognition', image)
            gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
            faces = face_classifier.detectMultiScale(gray, 1.3, 5)
            file_name_path = 'C:/Users/Shrooq/Desktop/GP/gp2/dataset' +str(count)+ '.jpg'
            cv2.imwrite(file_name_path, face)        
            import SendEmail
            file = 'tempfile.temp'
            with open(file) as f:
                data = f.readlines() 
                TO = data[0].rstrip()
            SendEmail.SendEmail.sendmail(TO)
            

    except:
        cv2.putText(image, "No Face Found", (220, 120) , cv2.FONT_HERSHEY_COMPLEX, 1, (0,0,255), 2)
        cv2.putText(image, "Locked", (250, 450), cv2.FONT_HERSHEY_COMPLEX, 1, (0,0,255), 2)
        cv2.imshow('Face Recognition', image )
        pass
        
    if cv2.waitKey(1) == 13: 
        break

cap.release()
cv2.destroyAllWindows()     

       