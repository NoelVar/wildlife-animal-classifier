import cv2
from PIL import Image
from megadetector.detection import run_detector
from pathlib import Path

 # ! CONSTANTS --------------------------------------------------------
VIDEO_PATH = Path('../../videos/IMG_0027.MP4')
MODEL = 'MDV5A'
CATEGORY_NAMES = {'1': 'animal', '2': 'person', '3': 'vehicle'}
CONFIDENCE_THRESHOLD = 0.4
STOPPING_CONFIDENCE_THRESHOLD = 0.6
SAMPLES_PER_SECOND = 5

# ! FUNCTIONS --------------------------------------------------------
class WildlifeVideoClassifier:
    def __init__(self, show):
        self.show = show

    def open_video(self, video_path):
        video_capture = cv2.VideoCapture(str(video_path))

        if not video_capture.isOpened():
            raise FileNotFoundError(f'Could not open video file: {video_path}')

        return video_capture

    def get_frame_step(self, video_capture, samples_per_second):
        fps = video_capture.get(cv2.CAP_PROP_FPS) or 60.0
        return max(1, round(fps / samples_per_second))

    def apply_model_and_detect(self, model, frame, threshold):
        h, w = frame.shape[:2]
        image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        result = model.generate_detections_one_image(image)

        detections = []
        for detection in result['detections']:
            if detection['conf'] < threshold:
                continue
            x, y, box_w, box_h = detection['bbox']
            box = (
                max(0, int(x * w)),
                max(0, int(y * h)),
                max(0, int((x + box_w) * w)),
                max(0, int((y + box_h) * h)),
            )
            name = CATEGORY_NAMES[detection['category']]
            detections.append({
                "label": name,
                "conf": detection['conf'],
                "box": box,
            })

        return detections

    def draw_detections(self, frame, detections):
        colour = 60, 20, 200
        for detection in detections:
            x1, y1, x2, y2 = detection["box"]
            cv2.rectangle(frame, (x1, y1), (x2, y2), colour, 2)
            cv2.putText(
                frame, 
                f"{detection['label']} {detection['conf']:.2f}",
                (x1, max(y1 -10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                colour,
                2
            )

    def play_video(self, model, video_path, threshold, samples_per_second):
        video_capture = self.open_video(video_path)
        frame_index = 0
        frame_step = self.get_frame_step(video_capture, samples_per_second)
        last_detections = []
        history = []

        try:
            while True:
                flag, frame = video_capture.read()
                if not flag:
                    break

                if frame_index % frame_step == 0:
                    last_detections = self.apply_model_and_detect(model, frame, threshold)
                    history.append(last_detections)
                    # TODO: the history has a format of [[{'label': 'animal', 'conf': 0.912, 'box': (1122, 992, 1375, 1234)}], [{...}], ...]
                    # TODO: check if the 'conf' has been > than STOPPING_CONF... and set a counter to check how many times this has happened.
                    # TODO: If this is met x times than break the run
                    # TODO: Ensure there is a hierarchy between the classes so if there is an animal on the video prioritise that over person or vehicle, also handle empty UNK cases
                    

                if self.show:
                    self.draw_detections(frame, last_detections)
                    cv2.imshow('MegaDetector', frame)
                    if cv2.waitKey(1) & 0xFF == ord('q'):
                        break
                
                frame_index += 1
        finally:
            video_capture.release()
            cv2.destroyAllWindows()

        return history

# ! MAIN --------------------------------------------------------
if __name__ == "__main__":
    model = run_detector.load_detector(MODEL)
    analyser = WildlifeVideoClassifier(show=True)
    history = analyser.play_video(model, VIDEO_PATH, CONFIDENCE_THRESHOLD, SAMPLES_PER_SECOND)
    print(history)