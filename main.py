import webview
import threading
import time

def start_server():
    pass

if __name__ == '__main__':

    window = webview.create_window('My Notes App', 'http://localhost:3000')
    
    # Launch the native window
    webview.start(debug=True)