import cv2
import numpy as np
import time
import pyautogui
import HandTrackingModule as htm

pyautogui.FAILSAFE = False  # stops pyautogui from panicking if hand moves to a screen corner

# ---------- Settings you can play with ----------
wCam, hCam = 640, 480       # webcam window size
frameR = 100                 # frame reduction (the "active zone" border, in pixels)
smoothening = 5              # higher = smoother but slightly slower cursor
# --------------------------------------------------

pTime = 0
plocX, plocY = 0, 0   # previous cursor location
clocX, clocY = 0, 0   # current cursor location

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

detector = htm.HandDetector(maxHands=1)
wScr, hScr = pyautogui.size()   # your actual screen resolution

print("Virtual Mouse started. Press 'q' in the camera window to quit.")

while True:
    success, img = cap.read()
    if not success:
        print("Could not read from webcam.")
        break

    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img)

    if len(lmList) != 0:
        x1, y1 = lmList[8][1:]    # index finger tip
        x2, y2 = lmList[12][1:]   # middle finger tip

        fingers = detector.fingersUp()

        # draw the active zone rectangle
        cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)

        # MOVING MODE: only index finger up
        if fingers and fingers[1] == 1 and fingers[2] == 0:
            x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
            y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))

            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening

            pyautogui.moveTo(wScr - clocX, clocY)  # mirrored because webcam is mirrored
            cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
            plocX, plocY = clocX, clocY

        # CLICKING MODE: index AND middle finger up, then pinch them together
        if fingers and fingers[1] == 1 and fingers[2] == 1:
            length, img, lineInfo = detector.findDistance(8, 12, img)
            if length < 40:
                cv2.circle(img, (lineInfo[4], lineInfo[5]), 15, (0, 255, 0), cv2.FILLED)
                pyautogui.click()

    cTime = time.time()
    fps = 1 / (cTime - pTime) if cTime != pTime else 0
    pTime = cTime
    cv2.putText(img, f'FPS: {int(fps)}', (20, 50), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

    cv2.imshow("Virtual Mouse", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
