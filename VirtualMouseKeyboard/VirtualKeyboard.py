import cv2
from pynput.keyboard import Controller, Key
import HandTrackingModule as htm

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

# lower detectionCon = easier/more sensitive hand detection
detector = htm.HandDetector(detectionCon=0.7, trackCon=0.7)

keys = [["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
        ["A", "S", "D", "F", "G", "H", "J", "K", "L", ";"],
        ["Z", "X", "C", "V", "B", "N", "M", ",", ".", "/"]]

finalText = ""
keyboard = Controller()

wasPinching = False  # tracks pinch state so one squeeze = one letter
PINCH_THRESHOLD = 45  # bigger number = easier to trigger a pinch


class Button:
    def __init__(self, pos, text, size=(85, 85)):
        self.pos = pos
        self.size = size
        self.text = text


buttonList = []
for i in range(len(keys)):
    for j, key in enumerate(keys[i]):
        buttonList.append(Button([100 * j + 50, 100 * i + 50], key))

# extra keys: DEL (backspace one letter) and CLEAR (erase everything)
delButton = Button([1150, 250], "DEL", size=(160, 85))
clearButton = Button([1150, 350], "CLEAR", size=(160, 85))
buttonList.append(delButton)
buttonList.append(clearButton)


def drawAll(img, buttonList):
    for button in buttonList:
        x, y = button.pos
        w, h = button.size
        if button.text == "DEL":
            color = (0, 0, 200)
        elif button.text == "CLEAR":
            color = (0, 100, 200)
        else:
            color = (255, 0, 255)
        cv2.rectangle(img, button.pos, (x + w, y + h), color, cv2.FILLED)
        fontScale = 2 if button.text in ("DEL", "CLEAR") else 4
        cv2.putText(img, button.text, (x + 10, y + 55),
                    cv2.FONT_HERSHEY_PLAIN, fontScale, (255, 255, 255), 3)
    return img


print("Virtual Keyboard started.")
print("Hover your index finger over a key, then pinch index + middle finger to press it.")
print("DEL erases the last letter. CLEAR erases everything. Press 'q' to quit.")

while True:
    success, img = cap.read()
    if not success:
        print("Could not read from webcam.")
        break

    img = detector.findHands(img)
    lmList, bboxInfo = detector.findPosition(img)
    img = drawAll(img, buttonList)

    isPinchingNow = False

    if lmList and len(lmList) > 12:
        fingers = detector.fingersUp()

        # only consider a pinch if index AND middle finger are actually held up
        fingersReady = len(fingers) >= 3 and fingers[1] == 1 and fingers[2] == 1

        for button in buttonList:
            x, y = button.pos
            w, h = button.size

            # is the index finger tip hovering over this key?
            if x < lmList[8][1] < x + w and y < lmList[8][2] < y + h:
                if button.text == "DEL":
                    highlightColor = (0, 100, 255)
                elif button.text == "CLEAR":
                    highlightColor = (0, 180, 255)
                else:
                    highlightColor = (175, 0, 175)

                cv2.rectangle(img, button.pos, (x + w, y + h), highlightColor, cv2.FILLED)
                fontScale = 2 if button.text in ("DEL", "CLEAR") else 4
                cv2.putText(img, button.text, (x + 10, y + 55),
                            cv2.FONT_HERSHEY_PLAIN, fontScale, (255, 255, 255), 3)

                if fingersReady:
                    length, img, _ = detector.findDistance(8, 12, img, draw=False)

                    if length < PINCH_THRESHOLD:
                        isPinchingNow = True
                        cv2.rectangle(img, button.pos, (x + w, y + h), (0, 255, 0), cv2.FILLED)
                        cv2.putText(img, button.text, (x + 10, y + 55),
                                    cv2.FONT_HERSHEY_PLAIN, fontScale, (255, 255, 255), 3)

                        # only act once per pinch (on the moment fingers come together)
                        if not wasPinching:
                            if button.text == "DEL":
                                if len(finalText) > 0:
                                    finalText = finalText[:-1]
                                keyboard.press(Key.backspace)
                            elif button.text == "CLEAR":
                                for _ in range(len(finalText)):
                                    keyboard.press(Key.backspace)
                                finalText = ""
                            else:
                                keyboard.press(button.text)
                                finalText += button.text
                break

    wasPinching = isPinchingNow

    cv2.rectangle(img, (50, 350), (1050, 450), (175, 0, 175), cv2.FILLED)
    cv2.putText(img, finalText, (60, 430), cv2.FONT_HERSHEY_PLAIN, 5, (255, 255, 255), 5)

    cv2.imshow("Virtual Keyboard", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
