import cv2
import threading
import time

class Camera:
    def __init__(self):
        # 0 is usually the default webcam. Change to 1 if you have an external one.
        self.video = cv2.VideoCapture(0)
        self.current_frame = None
        self.is_running = True
        self.lock = threading.Lock()
        
        # Start a background thread to read frames constantly
        threading.Thread(target=self._update, daemon=True).start()

    def _update(self):
        while self.is_running:
            success, frame = self.video.read()
            if success:
                # Flip it so it looks like a mirror
                frame = cv2.flip(frame, 1)
                with self.lock:
                    self.current_frame = frame
            time.sleep(0.03) # Save CPU

    def get_frame_bytes(self):
        # This function gives the video stream to the web page
        with self.lock:
            if self.current_frame is None: return None
            # Compress to JPEG for the web
            ret, jpeg = cv2.imencode('.jpg', self.current_frame)
            return jpeg.tobytes()

    def capture_file(self, filename="capture.jpg"):
        # This function saves the current frame for Gemini to look at
        with self.lock:
            if self.current_frame is not None:
                cv2.imwrite(filename, self.current_frame)
                return filename
            return None
    
    def release(self):
        self.is_running = False
        self.video.release()

# Create one global camera object
cam = Camera()