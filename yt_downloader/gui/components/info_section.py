import customtkinter as ctk
from PIL import Image

from .base_component import BaseComponent

class InfoSection(BaseComponent):
     def create(self):
          self.frame = ctk.CTkFrame(
               self.parent,
               fg_color=self.colors.BACKGROUND,
               corner_radius=12,
               border_width=1,
               border_color=self.colors.BORDER
          )

          self.pil_thumbnail = None
          self.ctk_thumbnail_image = None

          self.status_label = ctk.CTkLabel(
               self.frame,
               text="Not started yet",
               font=("Segoe UI", 14),
               text_color=self.colors.TEXT_SECONDARY
          )
          self.status_label.place(relx=0.5, rely=0.5, anchor="center")

          self.thumbnail_label = ctk.CTkLabel(self.frame, text="")
          self.video_title_label = ctk.CTkLabel(
               self.frame, text="", font=("Segoe UI", 16, "bold"),
               text_color=self.colors.TEXT_PRIMARY
          )

          # Bind the resize event
          self.frame.bind("<Configure>", self._on_resize)
          
          return self.frame

     def _on_resize(self, event):
          """Dynamically resize thumbnail and wrap title text on window resize."""

          frame_width = event.width
          # Update title wraplength
          self.video_title_label.configure(wraplength=frame_width - 40)

          # Update thumbnail size
          if self.pil_thumbnail:
               # Calculate new size maintaining 16:9 aspect ratio
               new_width = int(frame_width * 0.6)
               new_height = int(new_width * 9 / 16)

               self.ctk_thumbnail_image = ctk.CTkImage(
                    light_image=self.pil_thumbnail,
                    dark_image=self.pil_thumbnail,
                    size=(new_width, new_height)
               )
               self.thumbnail_label.configure(image=self.ctk_thumbnail_image)

     def update_status(self, message, color=None):
          """Shows a status message and hides the video info."""
          if color is None: color = self.colors.TEXT_SECONDARY

          self.thumbnail_label.pack_forget()
          self.video_title_label.pack_forget()

          self.status_label.place(relx=0.5, rely=0.5, anchor="center")
          self.status_label.configure(text=message, text_color=color)

     def display_video_info(self, title: str, thumbnail_image=Image.Image):
          """Displays the video information."""
          self.status_label.pack_forget()
          self.pil_thumbnail = thumbnail_image

          if self.pil_thumbnail:
               self.thumbnail_label.pack(pady=(20, 10))

          self.video_title_label.configure(text=title)
          self.video_title_label.pack(expand=True, padx=20, pady=(0, 20), fill="x")

          # Trigger a resize event manually to set the initial size correctly
          self.frame.event_generate("<Configure>")