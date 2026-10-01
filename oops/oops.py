class Playlist:
    def __init__(self,name):
        self.name=name
        self.song=[]
    def add_song(self,song):
        self.song.append(song)
        print(f"{song} is added to the playlist {self.name}")    

    def remove_song(self, song):
        if song in self.song:
          self.song.remove(song)
          print(f"Removed: {song}")   

    def show_songs(self):
        print(f"Playlist '{self.name}':")
        for song in self.song:
          print(f"- {song}")       

my_playlist = Playlist("Favorites")
my_playlist.add_song("Bohemian Rhapsody")
my_playlist.add_song("Stairway to Heaven")
my_playlist.show_songs()          