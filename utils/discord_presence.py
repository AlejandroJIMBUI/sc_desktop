from discordrp import Presence
import time

def show_presence(client_id:str, app):
    try:
        with Presence(client_id) as presence:
            print("Discord Connected")

            start_time = int(time.time())

            while app.running:
                presence.set({
                    "state": "Listening to Music",
                    # "details": "SoundCloud Desktop",
                    "timestamps": {
                        "start": start_time
                    }
                })
                print("Presence updated")
                time.sleep(15)

    except Exception as e:
        print(f"Discord Presence Error: {e}")