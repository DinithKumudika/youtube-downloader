from yt_downloader.gui.main_window import App
from yt_downloader.core.logger import get_logger

logger = get_logger(__name__)

def main():
    """The main entry point for the application."""

    logger.info("Application starting...")
    try:
        app = App()
        app.mainloop()
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}", exc_info=True)

    logger.info("Application shutting down.")


if __name__ == "__main__":
    main()
