import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator

# Translate function
def translate_text():

    text = input_text.get("1.0", tk.END).strip()

    source_lang = source_combo.get()
    target_lang = target_combo.get()

    # Translate text
    translated = GoogleTranslator(
        source=source_lang,
        target=target_lang
    ).translate(text)

    # Show translated text
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, translated)

# Main window
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("600x400")

# Languages
languages = {
    "English": "en",
    "Urdu": "ur",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Hindi": "hi"
}

# Source language
tk.Label(root, text="Source Language").pack()

source_combo = ttk.Combobox(root, values=list(languages.values()))
source_combo.pack()
source_combo.set("en")

# Target language
tk.Label(root, text="Target Language").pack()

target_combo = ttk.Combobox(root, values=list(languages.values()))
target_combo.pack()
target_combo.set("ur")

# Input text
tk.Label(root, text="Enter Text").pack()

input_text = tk.Text(root, height=5)
input_text.pack()

# Translate button
translate_button = tk.Button(
    root,
    text="Translate",
    command=translate_text
)
translate_button.pack(pady=10)

# Output text
tk.Label(root, text="Translated Text").pack()

output_text = tk.Text(root, height=5)
output_text.pack()

# Run application
root.mainloop()