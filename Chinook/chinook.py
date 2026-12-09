from db import engine
from db import SessionLocal
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from models import Artist, Track, Genre, Album, Playlist, PlaylistTrack, InvoiceLine

# 1
def get_artists_alphabetic():
    with SessionLocal() as session:
        request = select(Artist).order_by(Artist.name.asc())
        result = list(session.scalars(request).all())
        print([n.name for n in result])

# 2
def get_artists_a():
    with SessionLocal() as session:
        request = select(Artist).where(Artist.name.like("A%"))
        result = list(session.scalars(request).all())
        print([n.name for n in result])

# 3
def get_longest_tracks():
    minutes = (Track.milliseconds / 60000).label("minutes")
    with SessionLocal() as session:
        request = (
            select(Track.name, minutes)
            .order_by(Track.milliseconds.desc())
            .limit(10)
        )
        return session.execute(request).all()

# 4
def get_number_per_genre():
    nb_tracks = func.count(Track.track_id).label("nb_tracks")
    with SessionLocal() as session:
        request = (
            select(Genre.name, nb_tracks)
            .outerjoin(Track, Genre.genre_id == Track.genre_id)
            .group_by(Genre.genre_id, Genre.name)
            .order_by(nb_tracks.desc())
        )
        return session.execute(request).all()

# 5
def average_duration():
    avg_minutes = (func.avg(Track.milliseconds) / 60000).label("avg_minutes")
    with SessionLocal() as session:
        request = select(avg_minutes)
        return session.scalar(request)

# 6
def get_queen():
    with SessionLocal() as session:
        request = (
            select(Album.title)
            .join(Artist, Album.artist_id == Artist.artist_id)
            .where(Artist.name == "Queen")
        )
        return session.execute(request).all()

# 7
def get_nb_albums_per_artist():
    nb_albums = func.count(Album.album_id).label("nb_albums")
    with SessionLocal() as session:
        request = (
            select(Artist.name, nb_albums)
            .join(Album, Artist.artist_id == Album.artist_id)
            .group_by(Artist.name)
            .order_by(nb_albums.desc())
            .limit(10)
        )
        return session.execute(request).all()

# 8
def get_longest_albums():
    duration = (func.sum(Track.milliseconds) / 60000).label("duration")
    with SessionLocal() as session:
        request = (
            select(Album.title, duration)
            .join(Track, Album.album_id == Track.album_id)
            .group_by(Album.title)
            .order_by(duration.desc())
            .limit(5)
        )
        return session.execute(request).all()

# 9
def get_number_tracks_ironmaiden():
    nb_tracks = func.count(Track.track_id)
    with SessionLocal() as session:
        request = (
            select(nb_tracks)
            .join(Album, Album.album_id == Track.album_id)
            .join(Artist, Artist.artist_id == Album.artist_id)
            .where(Artist.name == "Iron Maiden")
        )
        return session.scalar(request)

# 10
def get_tracks_brazilian_music():
    with SessionLocal() as session:
        request = (
            select(Track.name)
            .join(PlaylistTrack, PlaylistTrack.track_id == Track.track_id)
            .join(Playlist, Playlist.playlist_id == PlaylistTrack.playlist_id)
            .where(Playlist.name == "Brazilian Music")
        )
        return session.execute(request).all()

# 11
def get_top_5_genres_revenue():
    revenue = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity).label("revenue")
    with SessionLocal() as session:
        stmt = (
            select(Genre.name, revenue)
            .join(Track, Genre.genre_id == Track.genre_id)
            .join(InvoiceLine, Track.track_id == InvoiceLine.track_id)
            .group_by(Genre.genre_id, Genre.name)
            .order_by(revenue.desc())
            .limit(5)
        )
        return session.execute(stmt).all()
# 12
def get_top_5_artists_revenue():
    revenue = func.sum(InvoiceLine.unit_price * InvoiceLine.quantity).label("revenue")
    with SessionLocal() as session:
        stmt = (
            select(Artist.name, revenue)
            .join(Album, Artist.artist_id == Album.artist_id)
            .join(Track, Album.album_id == Track.album_id)
            .join(InvoiceLine, Track.track_id == InvoiceLine.track_id)
            .group_by(Artist.artist_id, Artist.name)
            .order_by(revenue.desc())
            .limit(5)
        )
        return session.execute(stmt).all()