CREATE TABLE albums (
    album_id INT PRIMARY KEY,
    title VARCHAR(100),
    artist_id INT,
    CONSTRAINT fk_albums_artist
        FOREIGN KEY (artist_id) REFERENCES artists(artist_id)
);

CREATE TABLE artists (
    artist_id INT PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE genre (
    genre_id INT PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE playlists (
    playlist_id INT PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE tracks (
    track_id INT PRIMARY KEY,
    name VARCHAR(100),
    album_id INT,
    CONSTRAINT fk_tracks_albums
        FOREIGN KEY (album_id) REFERENCES albums(album_id),
    genre_id INT,
    CONSTRAINT fk_tracks_genre
        FOREIGN KEY (genre_id) REFERENCES genre(genre_id),
    composer VARCHAR(100),
    milliseconds INT,
    unit_price DECIMAL(10, 2)
)

CREATE TABLE playlist_track (
    playlist_id INT,
    CONSTRAINT fk_playlist_tracks_playlists
        FOREIGN KEY (playlist_id) REFERENCES playlists(playlist_id),
    track_id INT,
    CONSTRAINT fk_playlist_tracks_tracks
        FOREIGN KEY (track_id) REFERENCES tracks(track_id)
);

CREATE TABLE invoice_line (
    invoice_line_id INT PRIMARY KEY,
    invoice_id INT,
    track_id INT,
    CONSTRAINT fk_invoice_line_tracks
        FOREIGN KEY (track_id) REFERENCES tracks(track_id),
    unit_price DECIMAL(10, 2),
    quantity INT
)