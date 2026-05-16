import cv2
img=cv2.imread('test.png')


face_cascade=cv2.CascadeClassifier('harrascade_frontface_default.xml')

img=cv2.imread('test.png')
cap=cv2.VideoCapture('test.mp4')

while cap.isOpened():
    _,img=cap.read()

gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
faces=face_cascade.detectMultiScale(gray,1.1,4)

for (x,y,w,h) in faces:
    cv2.rectangle(img,(x,y), (x+w,y+h),(255,0,0),3)
    


    cv2.imshow('img',img)
    if cv2.waitKey(1) & OxFF==ord('q'):
        break

cap.release()
