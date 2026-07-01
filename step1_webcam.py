import cv2

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        print("Could not access camera")
        break

    # Mirror effect
    frame = cv2.flip(frame, 1)

    cv2.imshow("AI Air Canvas", frame)

    # Press q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()