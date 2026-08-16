import os
import webview
import threading

from utils.discord_presence import show_presence
from utils.set_window_icon import set_window_icon
from utils.updater import check_for_updates, show_update_notification

class Application:
    def __init__(self):
        self.window = None
        self.running = True
        
        # Save data WebView2
        self.storage_path = os.path.join(
            os.environ["LOCALAPPDATA"],
            "SoundCloud Desktop",
            "webview_data"
            )

    def create_window(self):
        # Window Config
        self.window = webview.create_window(
            title='SoundCloud Desktop',
            url='https://soundcloud.com/',
            width=1500,
            height=1000,
            resizable=True,
            fullscreen=False,
            min_size=(800, 600)
        )

    def run_discord_presence(self):
        client_id = "1534703428716986388"  # Client ID
        show_presence(client_id, self)

    def run(self):
        # Init Discord thread
        discord_thread = threading.Thread(
            target=self.run_discord_presence, 
            daemon=True
            )
        discord_thread.start()

        # Launch WebApp
        self.create_window()
        webview.start(set_window_icon,
                      self.window,
                      debug=False,
                      storage_path=self.storage_path,
                      private_mode=False,
                      )

        self.running = False

if __name__ == '__main__':
    app = Application()
    app.run()
