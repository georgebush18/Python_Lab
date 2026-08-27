import cv2

# Store the lines drawn by the mouse
lines = []

# Track whether the mouse button is pressed
drawing = False

# Store the starting point of the current line
start_point = None


def draw_line(event, x, y, flags, param):
    global drawing, start_point, lines

    # Left mouse button pressed
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        start_point = (x, y)

    # Mouse moved while left button is pressed
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            # Add current line to the list
            lines.append((start_point, (x, y)))

    # Left mouse button released
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        lines.append((start_point, (x, y)))
        start_point = None


def main():

    # Open webcam using DirectShow
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Instructions:")
    print(" - Click and drag with the left mouse button to draw a line")
    print(" - Press 'c' to clear all lines")
    print(" - Press 'q' to quit")

    # Create window
    cv2.namedWindow("Webcam - Draw Lines")

    # Set mouse callback
    cv2.setMouseCallback("Webcam - Draw Lines", draw_line)

    while True:

        # Read webcam frame
        ret, frame = cap.read()

        if not ret:
            print("Error: Failed to grab frame from webcam.")
            break

        # Draw all stored lines
        for start, end in lines:
            cv2.line(
                frame,
                start,
                end,
                (0, 255, 0),
                3
            )

        # Show webcam
        cv2.imshow("Webcam - Draw Lines", frame)

        # Keyboard controls
        key = cv2.waitKey(1) & 0xFF

        # Clear all lines
        if key == ord("c"):
            lines.clear()

        # Quit
        elif key == ord("q"):
            break

    # Release webcam
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()