import webview
import threading
import time

def start_server():
    # In the future, this is where you can start a local Next.js server 
    # or serve the exported static HTML files.
    pass

if __name__ == '__main__':
    # Create the native desktop window pointing to our frontend
    # For development, we point it at the Next.js default local port
    window = webview.create_window('My Notes App', 'http://localhost:3000')
    
    # Launch the native window
    webview.start(debug=True)