import sys
import os
from tkinter import *
from playsound import playsound
root=Tk()
def play_note(filename):
    base_path = os.path.abspath(".")
    sound_file_path=os.path.join(base_path,filename+".wav")
    playsound(sound_file_path, False)
key_bindings = {
'a': 'c',
's': 'd',
'd': 'e',
'f': 'f',
'g': 'g',
'h': 'a',
'j': 'b',
'k': 'c1',
'l': 'd1',
';': 'e1',
"'": 'f1',
'w': 'cs',
'e': 'ds',
'r': 'fs',
't': 'gs',
'y': 'bb',
'u': 'cs1',
'i': 'ds1',
}
for key, note in key_bindings.items():
    root.bind(key, lambda event, n=note: play_note(n))
root.mainloop()
