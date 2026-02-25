import spritePro as s
import scene_manger 
import multiplyer

def multiplayer_main(net:s.NetClient,role:str):
    s.multiplayer.init_context(net,role)
    s.get_screen((1000, 1000), "пьяница", "icon.jpg")
    s.audio_manager.play_music("sounds\elevator-music-vanoss-gaming-background-music.mp3")
    scene_manger.create_scenes()
    # s.enable_debug(True)
    while True:
        s.update(fill_color=(85, 89, 145))
        multiplyer.poll()
    

if __name__ == "__main__":
    s.networking.run(use_lobby=True)