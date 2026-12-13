### AUTO-SEARCH (v1)

Auto-search is a tool that is made to automate browsing (currently for Windows).
Currently it is a terminal based tool, but soon it will be able to automate browsing by detecting intents in your prompt.
There is a TTS that is also planned, with wake words.

This is the very first version, and starting of something new.


## HOW DOES IT WORK?

It uses python modules which are there in `requirements.txt`, and follows following sequence:
* Open `"google.com"` using `webbrowser` module
* Press `Ctrl + L` to access search bar
* Automatically types on the opened search bar by using `pyautogui` module