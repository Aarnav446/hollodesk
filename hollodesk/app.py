from flask import Flask, render_template, Response
import cv2
import mediapipe as mp
import numpy as np

app = Flask(__name__)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# Canvas setup
canvas = None
prev_x, prev_y = 0, 0
draw_color = (0, 255, 0)

def gen_frames():
    global canvas, prev_x, prev_y

    cap = cv2.VideoCapture(0)

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)
        h, w, c = frame.shape
        if canvas is None:
            canvas = np.zeros_like(frame)

        # Convert BGR to RGB for MediaPipe
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                index_finger_tip = hand_landmarks.landmark[8]
                x, y = int(index_finger_tip.x * w), int(index_finger_tip.y * h)

                # Simple drawing logic (index finger)
                if prev_x == 0 and prev_y == 0:
                    prev_x, prev_y = x, y
                else:
                    cv2.line(canvas, (prev_x, prev_y), (x, y), draw_color, 5)
                    prev_x, prev_y = x, y

        else:
            prev_x, prev_y = 0, 0

        # Combine camera feed and canvas
        combined = cv2.addWeighted(frame, 0.5, canvas, 0.5, 0)

        ret, buffer = cv2.imencode('.jpg', combined)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True)
