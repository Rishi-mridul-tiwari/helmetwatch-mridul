import cv2 as cv

video_path = "helmetwatch-mridul/dog.mp4"
capture = cv.VideoCapture(video_path)

while True:
    isTrue, frame = capture.read()
    cv.rectangle(frame, (10,10), (1270,710), thickness=2, color=(0,255,0))
    cv.putText(frame, f"Time = {int(capture.get(0))}ms\nFrame = {int(capture.get(1))}", 
               (20,650), fontFace=cv.FONT_HERSHEY_TRIPLEX, fontScale=1.0, 
               color=(255,0,0), thickness=2)
    cv.imshow("Video", frame)

    if cv.waitKey(20) & 0XFF==ord('d'):
        break

capture.release()
cv.destroyAllWindows()
