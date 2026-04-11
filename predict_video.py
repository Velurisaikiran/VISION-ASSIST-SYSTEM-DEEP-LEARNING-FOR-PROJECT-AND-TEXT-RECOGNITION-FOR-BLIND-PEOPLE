
import cv2 as cv

import easyocr


import win32com.client as wincl
speak = wincl.Dispatch("SAPI.SpVoice")
import re

if __name__ == '__main__':


    font = cv.FONT_HERSHEY_SIMPLEX
    reader = easyocr.Reader(['en'])

    cap = cv.VideoCapture(0)


    frame_count = 0
    while(cap.isOpened()):
        hasFrame, frame = cap.read()
        if hasFrame:
            frame_count += 1
            print(frame_count)
            if frame_count % 5 == 0: # process every other frame to save time
                img = frame
                result = reader.readtext(img)

                #spacer = 100

                for detection in result:
                    text = detection[1]
                    print(text)
                    speak.Speak(text)














            if cv.waitKey(1) & 0xFF == ord('q'):
                break

            cv.imshow('frame', frame)
        else:
            break

    cv.destroyAllWindows()
    cap.release()
    #out.release()
