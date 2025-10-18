from io import BytesIO
from yt_dlp import YoutubeDL
import requests
from PIL import Image

from . import get_logger

logger = get_logger(__name__)

class YTDownloader:
     def __init__(self, video_url: str):
          self._video_url = video_url
          self.video = None
          self._video_title = None
          self.video_description = None
          self._video_thumbnail = None
          self._video_duration = None
          self.video_info = None
          self._resolutions = []

     def get_info(self):
          """Extracts video information using yt-dlp."""
          try:
               ydl_opts = {
                    "quiet": True,
                    "skip_download": True,
               }
               logger.info(f"Extracting video info for URL: {self._video_url}")

               with YoutubeDL(ydl_opts) as ydl:
                    self.video_info = ydl.extract_info(self._video_url, download=False)
                    self._video_title = self.video_info.get("title")
               
                    formats = self.video_info.get("formats", [])
                    resolutions = set()

                    for f in formats:
                         # Filter for video formats that have both video and audio
                         if f.get("vcodec") != "none" and f.get("acodec") != "none" and f.get("height"):
                              resolutions.add(f'{f.get("height")}p')

                    # Sort resolutions numerically
                    self._resolutions = sorted(list(resolutions), key=lambda r: int(r.replace("p", "")))
                    logger.info(f"Available resolutions: {self._resolutions}")
                    
          except Exception as e:
               logger.error(f"Failed to get video info for URL: {self._video_url}", exc_info=True)
               raise e

     def get_title(self):
          return self._video_title
     
     def get_thumbnail(self):
          """Downloads and returns the video thumbnail as a PIL Image."""
          try:
               if not self.video_info:
                    logger.warning("get_info() must be called before get_thumbnail().")
                    self.get_info()

               thumbnail_url = self.video_info.get("thumbnail")

               if not thumbnail_url:
                    logger.warning("No thumbnail URL found in video info.")
                    return None

               logger.info(f"Downloading thumbnail from: {thumbnail_url}")

               # Get the thumbnail URL
               # response = requests.get(self.video.thumbnail_url)

               response = requests.get(thumbnail_url)
               img_data = BytesIO(response.content)
               pil_img = Image.open(img_data)

               # Resize the image
               pil_img = pil_img.resize((480, 270), Image.Resampling.LANCZOS)
               self._video_thumbnail = pil_img
               return self._video_thumbnail

          except Exception as e:
               logger.error("Failed to load thumbnail", exc_info=True)
               raise e
