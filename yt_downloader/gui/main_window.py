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
        self.geometry("800x600")
        self.resizable(False, False)
            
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
    # Create all UI components
        self.hero_section = HeroSection(self.main_frame, self.colors)
        self.hero_section.create()

        self.input_section = InputSection(
            self.main_frame, 
            self.colors, 
            self.on_pressed_start
        )
        self.input_section.create()

        self.status_section = InfoSection(self.main_frame, self.colors)
        self.status_section.create()

        self.features_section = FeaturesSection(self.main_frame, self.colors)
        self.features_section.create()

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
            downloader = YTDownloader(url)
            video_info = downloader.get_info()

            if downloader.video_title:
                self.after(0, self.status_section.display_video_info, downloader.video_title)
            else:
                self.after(0, self.status_section.update_status, "Failed to get video title.", self.colors.ERROR)

        except Exception as e:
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