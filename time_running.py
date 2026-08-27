import cv2
from datetime import datetime


def main():
    # Open webcam using DirectShow
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    while True:
        # Read camera frame
        ret, frame = cap.read()

        if not ret:
            print("Error: Failed to grab frame.")
            break

        # Get current time
        current_time = datetime.now().strftime("%H:%M:%S")

        # Display time on the video
        cv2.putText(
            frame,
            "Time: " + current_time,
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # Show webcam
        cv2.imshow("Running Time", frame)

        # Press q to quit
        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            break

    # Release camera
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()