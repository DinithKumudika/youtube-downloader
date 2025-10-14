import customtkinter as ctk
from .base_component import BaseComponent

class InfoSection(BaseComponent):
     def create(self):
          self.frame = ctk.CTkFrame(
               self.parent,
               fg_color=self.colors.BACKGROUND,
               corner_radius=12,
               border_width=1,
               border_color=self.colors.BORDER,
               height=80
          )
          self.frame.pack(fill="x", padx=40, pady=(20, 0))
          self.frame.pack_propagate(False)

          self.status_label = ctk.CTkLabel(
               self.frame,
               text="Not started yet",
               font=("Segoe UI", 14),
               text_color=self.colors.TEXT_SECONDARY
          )
          self.status_label.pack(expand=True)

          # label for video title
          self.video_title_label = ctk.CTkLabel(
               self.frame,
               text="",  # Initially empty
               font=("Segoe UI", 16, "bold"),
               text_color=self.colors.TEXT_PRIMARY
          )
          self.video_title_label.pack_forget()

          # Bind to the frame's resize event
          self.frame.bind("<Configure>", self._update_wraplength)
          
          return self.frame

     def _update_wraplength(self, event):
          """Callback to update wraplength when the frame's size changes."""
          # Get the frame's current width from the event
          frame_width = event.width
          # Set the label's wraplength, with some padding
          self.video_title_label.configure(wraplength=frame_width - 40)

     def update_status(self, message, color=None):
          if color is None:
               color = self.colors.TEXT_SECONDARY
          self.status_label.configure(text=message, text_color=color)

     def display_video_info(self, title: str):
          """Displays the video title and hides the generic status."""
          self.status_label.pack_forget()
          self.video_title_label.configure(text=title)
          self.video_title_label.pack(expand=True, padx=10, pady=5)