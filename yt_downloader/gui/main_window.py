import threading
import customtkinter as ctk

from CTkMessagebox import CTkMessagebox

from yt_downloader.core import get_logger, YTDownloader
from yt_downloader.gui.styles.colors import Colors

from yt_downloader.gui.components import (
    HeroSection,
    InputSection,
    InfoSection,
    FeaturesSection
)

logger = get_logger(__name__)

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Initialize
        self.colors = Colors()
        self._setup_window()
        self._create_components()
        
    def _setup_window(self):
        self.title("YouTube Downloader")
        # self.geometry("900x650")
        self.state("zoomed")
        self.resizable(True, True)
            
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
            
        self.configure(fg_color=self.colors.BACKGROUND)

        # Main container
        self.main_frame = ctk.CTkFrame(
            self,
            fg_color=self.colors.SURFACE,
            corner_radius=20,
            border_width=1,
            border_color=self.colors.BORDER
        )
        self.main_frame.pack(expand=True, fill="both", padx=30, pady=30)

        self.protocol("WM_DELETE_WINDOW", self._on_closing)
            
    def _create_components(self):
        # Configure the grid layout for the main frame
        # Make column 0 expand horizontally
        self.main_frame.grid_columnconfigure(0, weight=1)
        # Make row 2 (where InfoSection will be) expand vertically
        self.main_frame.grid_rowconfigure(2, weight=1)

        self.hero_section = HeroSection(self.main_frame, self.colors)
        self.hero_section.create()
        self.hero_section.frame.grid(row=0, column=0, sticky="ew", padx=40, pady=(40, 20))

        self.input_section = InputSection(self.main_frame, self.colors, self.on_pressed_start)
        self.input_section.create()
        self.input_section.frame.grid(row=1, column=0, sticky="ew", padx=40, pady=20)

        self.status_section = InfoSection(self.main_frame, self.colors)
        self.status_section.create()
        # Use sticky="nsew" to make it expand in all directions
        self.status_section.frame.grid(row=2, column=0, sticky="nsew", padx=40, pady=(20, 0))

        self.features_section = FeaturesSection(self.main_frame, self.colors)
        self.features_section.create()
        self.features_section.frame.grid(row=3, column=0, sticky="ew", padx=40, pady=(20, 40))

    def on_pressed_start(self, url):
        
        if not url:
            self.status_section.update_status(
                "Please enter a YouTube URL", 
                self.colors.ACCENT
            )
            return
        
        self.status_section.update_status(
            "In Progress...",
            self.colors.PRIMARY
        )
        self.input_section.set_button_state("Downloading...", False)

        # Create and start a new thread
        download_thread = threading.Thread(
            target= self._start_download_task,
            args=(url,)
        )

        download_thread.start()

    def _start_download_task(self, url: str):
        """This function runs in a separate thread."""
        try:
            self.after(0, self.status_section.update_status, "In Progress...", self.colors.PRIMARY)
            downloader = YTDownloader(url)
            downloader.get_info()
            title = downloader.get_title()
            thumbnail_image = downloader.get_thumbnail()

            logger.info(f"getting information for youtube video titled {title}")

            if title:
                self.after(0, self.status_section.update_status, "", self.colors.PRIMARY)
                self.after(
                    0,
                    self.status_section.display_video_info,
                    title,
                    thumbnail_image
                )
            else:
                self.after(0, self.status_section.update_status, "Failed to get video details.", self.colors.ERROR)

        except Exception as e:
            logger.error(f"Error in download task for URL {url}: {e}", exc_info=True)
            # Safely update the UI from the main thread
            self.after(0, self.status_section.update_status, f"Error: {str(e)}", self.colors.ERROR)

        finally:
            # Re-enable the button once the task is done
            self.after(0, self.input_section.set_button_state, "Download", True)

    def _on_closing(self):
        """Called when the user tries to close the window."""
        msg = CTkMessagebox(
            title="Exit Confirmation",
            message="Are you sure you want to exit?",
            icon="question",
            options=["Exit", "Cancel"]
        )

        response = msg.get()

        if response == "Exit":
            self.destroy()