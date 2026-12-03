# gui.py
# Window version of "Your Adventure Awaits", built with Tkinter.
# Run this file instead of game.py to play with clickable buttons.
# Uses the same story.py and scores.py as the terminal version.

import tkinter as tk
from tkinter import ttk

import story
import scores

# Colors for a dark "cave" look
BG        = "#1e1b24"
PANEL     = "#2a2633"
TEXT      = "#e8e4ef"
MUTED     = "#a49cb3"
ACCENT    = "#9b6fd1"
WARNING   = "#ff8a80"


class AdventureApp:
    """Holds the game state and draws the window."""

    def __init__(self, root):
        self.root = root
        self.root.title("Your Adventure Awaits")
        self.root.geometry("720x620")
        self.root.configure(bg=BG)

        self.player_name = ""
        self.health = 100
        self.inventory = []
        self.current_scene = "start"
        self.scene_data = None

        self.Build_name_screen()

    # ------------------------------------------
    # SCREENS
    # ------------------------------------------

    def Clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def Build_name_screen(self):
        """First screen: title and a box for the player's name."""
        self.Clear_window()
        frame = tk.Frame(self.root, bg=BG)
        frame.pack(expand=True)

        tk.Label(frame, text="YOUR ADVENTURE AWAITS", font=("Helvetica", 24, "bold"),
                 fg=ACCENT, bg=BG).pack(pady=(0, 10))

        best = scores.Load_high_score()
        if best:
            tk.Label(frame, text=f"High score: {best['score']} by {best['name']}",
                     font=("Helvetica", 12), fg=MUTED, bg=BG).pack(pady=(0, 20))

        tk.Label(frame, text="Enter your name, adventurer:", font=("Helvetica", 13),
                 fg=TEXT, bg=BG).pack()
        self.name_entry = tk.Entry(frame, font=("Helvetica", 14), justify="center", width=22)
        self.name_entry.pack(pady=8)
        self.name_entry.focus_set()
        self.name_entry.bind("<Return>", lambda event: self.Start_from_name())

        self.name_error = tk.Label(frame, text="", fg=WARNING, bg=BG, font=("Helvetica", 11))
        self.name_error.pack()

        self.Make_button(frame, "Start", self.Start_from_name).pack(pady=10)

    def Start_from_name(self):
        name = self.name_entry.get().strip()
        if not name:
            self.name_error.config(text="Please enter a name to continue.")
            return
        self.player_name = name
        self.Build_game_screen()
        self.New_game()

    def Build_game_screen(self):
        """Main screen: stats at the top, story text, then choice buttons."""
        self.Clear_window()

        stats = tk.Frame(self.root, bg=PANEL, padx=14, pady=10)
        stats.pack(fill="x")

        tk.Label(stats, text="Health", fg=MUTED, bg=PANEL,
                 font=("Helvetica", 11)).grid(row=0, column=0, sticky="w")
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Health.Horizontal.TProgressbar",
                        troughcolor=BG, background=ACCENT, thickness=14)
        self.health_bar = ttk.Progressbar(stats, length=260, maximum=100,
                                          style="Health.Horizontal.TProgressbar")
        self.health_bar.grid(row=0, column=1, padx=8)
        self.health_label = tk.Label(stats, text="", fg=TEXT, bg=PANEL,
                                     font=("Helvetica", 11, "bold"))
        self.health_label.grid(row=0, column=2, sticky="w")

        self.inventory_label = tk.Label(stats, text="", fg=TEXT, bg=PANEL,
                                        font=("Helvetica", 11), wraplength=660,
                                        justify="left")
        self.inventory_label.grid(row=1, column=0, columnspan=3, sticky="w", pady=(6, 0))

        self.story_text = tk.Text(self.root, wrap="word", bg=BG, fg=TEXT, bd=0,
                                  font=("Georgia", 13), padx=18, pady=14,
                                  height=12, highlightthickness=0)
        self.story_text.pack(fill="both", expand=True)

        self.message_label = tk.Label(self.root, text="", fg=WARNING, bg=BG,
                                      font=("Helvetica", 11, "bold"))
        self.message_label.pack()

        self.button_frame = tk.Frame(self.root, bg=BG)
        self.button_frame.pack(fill="x", padx=18, pady=(4, 16))

    # ------------------------------------------
    # GAME FLOW
    # ------------------------------------------

    def New_game(self):
        self.health = 100
        self.inventory = []
        self.Go_to_scene("start", intro=story.Retrieve_intro(self.player_name))

    def Go_to_scene(self, scene_name, intro=""):
        """Enters a scene (damage, items, lose check) and redraws the screen."""
        self.current_scene, self.scene_data, self.health, self.inventory = \
            story.Enter_scene(scene_name, self.health, self.inventory)
        self.message_label.config(text="")

        if self.scene_data is None:
            self.Show_text(f"[ERROR] Scene '{scene_name}' not found.")
            return

        self.Update_stats()
        text = (intro + "\n\n" if intro else "") + self.scene_data["text"]

        if story.Is_ending(self.current_scene):
            self.Show_ending(text)
        else:
            self.Show_text(text)
            self.Show_choices()

    def Choose(self, choice_index):
        """Called when the player clicks a choice button."""
        allowed, message = story.Check_item_requirement(
            self.current_scene, choice_index, self.inventory
        )
        if not allowed:
            # Stay in the same scene; don't apply damage again
            self.message_label.config(text=message.strip() + "  Choose a different option.")
            return
        self.Go_to_scene(self.scene_data["next_scenes"][choice_index])

    def Show_ending(self, text):
        score = story.Calculate_score(self.current_scene, self.health, self.inventory)
        new_best = scores.Save_if_high_score(self.player_name, score)
        best = scores.Load_high_score()

        text += "\n\n" + story.Retrieve_ending_message(self.current_scene)
        text += f"\n\nFinal score: {score}"
        if new_best:
            text += "\n*** New high score! ***"
        else:
            text += f"\nHigh score: {best['score']} by {best['name']}"
        self.Show_text(text)

        self.Clear_buttons()
        self.Make_button(self.button_frame, "Play again", self.New_game).pack(fill="x", pady=3)
        self.Make_button(self.button_frame, "Quit", self.root.destroy).pack(fill="x", pady=3)

    # ------------------------------------------
    # DRAWING HELPERS
    # ------------------------------------------

    def Update_stats(self):
        self.health_bar["value"] = self.health
        self.health_label.config(text=f"{self.health}/100")
        items = ", ".join(self.inventory) if self.inventory else "(empty)"
        self.inventory_label.config(text=f"Inventory: {items}")

    def Show_text(self, text):
        self.story_text.config(state="normal")
        self.story_text.delete("1.0", "end")
        self.story_text.insert("1.0", text)
        self.story_text.config(state="disabled")

    def Clear_buttons(self):
        for widget in self.button_frame.winfo_children():
            widget.destroy()

    def Show_choices(self):
        self.Clear_buttons()
        for i, option in enumerate(self.scene_data["options"]):
            button = self.Make_button(self.button_frame, f"{i + 1}. {option}",
                                      lambda index=i: self.Choose(index))
            button.pack(fill="x", pady=3)

    def Make_button(self, parent, text, command):
        # A Label acting as a button, because macOS ignores button colors.
        button = tk.Label(parent, text=text, font=("Helvetica", 12), bg=PANEL, fg=TEXT,
                          anchor="w", padx=12, pady=8, cursor="hand2")
        button.bind("<Button-1>", lambda event: command())
        button.bind("<Enter>", lambda event: button.config(bg=ACCENT))
        button.bind("<Leave>", lambda event: button.config(bg=PANEL))
        return button


def Main():
    root = tk.Tk()
    AdventureApp(root)
    root.mainloop()


if __name__ == "__main__":
    Main()
