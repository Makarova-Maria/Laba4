# adapter.py
class OldPlayer:
    def play_music(self):
        return "Playing old format music"

class NewPlayer:
    def play(self):
        pass

class PlayerAdapter(NewPlayer):
    def __init__(self):
        self.old_player = OldPlayer()
    
    def play(self):
        return self.old_player.play_music()

if __name__ == "__main__":
    player = PlayerAdapter()
    print(player.play())