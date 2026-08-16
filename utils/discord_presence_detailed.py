import time
from pypresence import Presence


def show_presence(client_id:str):
    try:
        RPC = Presence(client_id)
        RPC.connect()

        print("Advanced Rich Presence active.")

        RPC.update(
            state="Listening Music",
            #details="Ranked Matchmaking",
            start=int(time.time()),


            # Image asset keys mapped from your Discord Developer Portal

            #large_image="logo_large",
            #large_text="My Awesome Game v1.0",  # Hover text for large image
            #small_image="rank_gold",
            #small_text="Gold Tier",  # Hover text for small image

            # You can add up to two clickable buttons

            #buttons=[
            #    {"label": "Visit Website", "url": "https://example.com"},
            #    {"label": "Join Discord", "url": "https://discord.gg"}
            #]
        )
        
    except Exception as e:
        print(f"Discord Presence Error: {e}")
        
    except KeyboardInterrupt:
        print("Shutting down Rich Presence...")
        RPC.clear()  # Clears your status cleanly upon exit
