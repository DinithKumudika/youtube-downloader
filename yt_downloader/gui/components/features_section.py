import customtkinter as ctk
from .base_component import BaseComponent

class FeaturesSection(BaseComponent):
     def create(self):
          self.frame = ctk.CTkFrame(
               self.parent,
               fg_color="transparent",
               height=120
          )

          features = [
               ("🎥", "High Quality", "Download videos in HD"),
               ("⚡", "Fast Speed", "Quick and efficient downloads"),
               ("🔒", "Safe & Secure", "No malware or ads")
          ]

          for i, (icon, title, desc) in enumerate(features):
               feature_frame = ctk.CTkFrame(
                    self.frame,
                    fg_color=self.colors.BACKGROUND,
                    corner_radius=8,
                    border_width=1,
                    border_color=self.colors.BORDER
               )
               feature_frame.pack(side="left", fill="both", expand=True, 
                              padx=(0 if i == 0 else 5, 0))

               # Configure grid for both horizontal and vertical centering
               feature_frame.grid_columnconfigure(0, weight=1)
               feature_frame.grid_rowconfigure(0, weight=1)
               feature_frame.grid_rowconfigure(3, weight=1)

               
               icon_label = ctk.CTkLabel(
                    feature_frame,
                    text=icon,
                    font=("Segoe UI", 20)
               )
               # Place the icon in the first row
               icon_label.grid(row=1, column=0, pady=(10, 5))

               title_label = ctk.CTkLabel(
                    feature_frame,
                    text=title,
                    font=("Segoe UI", 12, "bold"),
                    text_color=self.colors.TEXT_PRIMARY
               )
               # Place the title in the second row
               title_label.grid(row=2, column=0, pady=(0, 10))
               
               desc_label = ctk.CTkLabel(
                    feature_frame,
                    text=desc,
                    font=("Segoe UI", 10),
                    text_color=self.colors.TEXT_SECONDARY
               )
               # Place the description in the third row
               desc_label.grid(row=3, column=0, pady=(2, 15))
               
          return self.frame