# -*- coding: utf-8 -*-

import cv2
import numpy as np
class facedetection:
    def face_extractor(img):
        face_classifier = cv2.CascadeClassifier('C:/ProgramData/Anaconda3/Library/etc/haarcascades/haarcascade_frontalface_default.xml')
        gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        faces = face_classifier.detectMultiScale(gray, 1.3, 5)
        if faces is ():
           return None
    
    
        for (x,y,w,h) in faces:
            cropped_face = img[y:y+h, x:x+w]
        return cropped_face

               

num=int(input("Enter no of user you want to add "))
user=1
 
cap = cv2.VideoCapture(0)

count = 0
print("Start Capturing the input Data Set  ")

while True:
    ret, frame = cap.read()
    a=facedetection
    b=a.face_extractor(frame)
    
    if b is not None:
        count += 1
        face = cv2.resize(b, (200, 200))
        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

        
        file_name_path = 'C:/Users/Shrooq/Desktop/GP/gp2/dataset/image' + str(count) + '.jpg'
        cv2.imwrite(file_name_path, face)

        
        cv2.putText(face, str(count), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0,255,0), 2)
        cv2.imshow('Face Cropper', face)
        
    else:
        print("Face not found")
        pass
    
    
    if(count%100)==0 and count!= num*100 and count!=0:
        print("Place the new user Signature")
        cv2.waitKey()
        
    
    if cv2.waitKey(1) == 13 or count == num*100: 
        break


cap.release()
cv2.destroyAllWindows()      
print("Collecting Samples Complete")
        
    

    
   
    
   