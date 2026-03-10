import cv2
import os

class VideoProcessor:
    def __init__(self, upload_dir="uploads"):
        self.upload_dir = upload_dir
        if not os.path.exists(self.upload_dir):
            os.makedirs(self.upload_dir)

    def extract_frames(self, video_path, output_folder, frame_rate=1):
        """
        Extract frames from a video at a given frame rate (default: 1 frame per second).
        """
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)

        vidcap = cv2.VideoCapture(video_path)
        fps = vidcap.get(cv2.CAP_PROP_FPS)
        success, image = vidcap.read()
        count = 0
        extracted_count = 0

        while success:
            if count % int(fps / frame_rate) == 0:
                frame_filename = os.path.join(output_folder, f"frame_{extracted_count}.jpg")
                cv2.imwrite(frame_filename, image)
                extracted_count += 1
            success, image = vidcap.read()
            count += 1
        
        vidcap.release()
        return extracted_count

    def get_video_info(self, video_path):
        vidcap = cv2.VideoCapture(video_path)
        info = {
            "fps": vidcap.get(cv2.CAP_PROP_FPS),
            "frame_count": int(vidcap.get(cv2.CAP_PROP_FRAME_COUNT)),
            "width": int(vidcap.get(cv2.CAP_PROP_FRAME_WIDTH)),
            "height": int(vidcap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        }
        vidcap.release()
        return info
