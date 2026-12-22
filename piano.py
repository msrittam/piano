import sys
import os
from tkinter import *
from playsound import playsound
root=Tk()
def play_note(filename):
    base_path = os.path.abspath(".")
    sound_file_path=os.path.join(base_path,filename+".wav")
    playsound(sound_file_path, False)
key_bindings = {"h":"a","j":"b"}
for key, note in key_bindings.items():
    root.bind(key, lambda event, n=note: play_note(n))
root.mainloop()
