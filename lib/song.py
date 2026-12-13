class Song:
    """Represents a song in the MusicTech library with global tracking."""

    # Class attributes
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}
    artists_count = artist_count

    def __init__(self, name, artist, genre):
        """Initialize a song and update all class-level trackers."""
        self.name = name
        self.artist = artist
        self.genre = genre

        # Trigger class methods
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increment the total song count."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add a genre to the list if it doesn't already exist."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add an artist to the list if it doesn't already exist."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Increment the count for a genre, or add it if new."""
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Increment the count for an artist, or add it if new."""
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
        cls.artists_count = cls.artist_count
