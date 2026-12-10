class Song:
    def __init__(self, title, genre):
        self.title = title
        self.genre = genre

    def __str__(self):
        return f"{self.title} [{self.genre}]"


class ISongIterator:
    def has_next(self):
        raise NotImplementedError

    def next(self):
        raise NotImplementedError


class GenreSongIterator(ISongIterator):
    def __init__(self, songs, target_genre):
        self.songs = songs
        self.target_genre = target_genre
        self.position = 0

    def has_next(self):
        while self.position < len(self.songs):
            if self.songs[self.position].genre == self.target_genre:
                return True
            self.position += 1
        return False

    def next(self):
        if not self.has_next():
            raise StopIteration("нет этого жанра")

        song = self.songs[self.position]
        self.position += 1
        return song


class Playlist:
    def __init__(self):
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def create_genre_iterator(self, genre):
        return GenreSongIterator(self.songs, genre)