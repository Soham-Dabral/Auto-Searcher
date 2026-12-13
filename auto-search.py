import keyboard
import pyautogui
import webbrowser

"""
`auto_search()` Function

Currently, is able to perform automated searches, and capable of performing searches in new windows if required.
But the main function lacks that capability (I am too lazy right now)
That feature will be utilized in the very next feature
"""
def auto_search(query, new_window=False, autoraise=True):
    if autoraise == True:
        if new_window == True:
            webbrowser.open("https://www.google.com", new=0, autoraise=True)
            keyboard.send("ctrl+l")
            pyautogui.typewrite(query)
            keyboard.send("enter")
            print(f"Searching {query}...")
        else:
            mew_tab = webbrowser.open("about:blank", new=1, autoraise=True)
            keyboard.send("ctrl+l")
            pyautogui.typewrite(query)
            keyboard.send("enter")
            print(f"Searching {query}...")
    else:
        if new_window == True:
            new_tab = webbrowser.open("about:blank", new=1, autoraise=False)
            keyboard.send("ctrl+l")
            pyautogui.typewrite(query)
            keyboard.send("enter")
            print(f"Searching {query}...")
            
        else:
            new_tab = webbrowser.open("about:blank", new=0, autoraise=False)
            keyboard.send("ctrl+l")
            pyautogui.typewrite(query)
            keyboard.send("enter")
            print(f"Searching {query}...")
    

"""Main Function for terminal based running for current version"""
def main():
    query = input("What do you want to search? \n>>  ")
    auto_search(query, new_window=True, autoraise=True)

if __name__ == "__main__":
    main()
