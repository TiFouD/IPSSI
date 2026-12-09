# models.py
from decimal import Decimal
from sqlalchemy import ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Artist(Base):
    __tablename__ = "artists"

    artist_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(String(100))


class Album(Base):
    __tablename__ = "albums"

    album_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str | None] = mapped_column(String(100))
    artist_id: Mapped[int | None] = mapped_column(ForeignKey("artists.artist_id"))


class Genre(Base):
    __tablename__ = "genres"

    genre_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(String(100))


class Playlist(Base):
    __tablename__ = "playlists"

    playlist_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(String(100))


class Track(Base):
    __tablename__ = "tracks"

    track_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(String(100))
    album_id: Mapped[int | None] = mapped_column(ForeignKey("albums.album_id"))
    genre_id: Mapped[int | None] = mapped_column(ForeignKey("genre.genre_id"))
    composer: Mapped[str | None] = mapped_column(String(100))
    milliseconds: Mapped[int | None] = mapped_column(Integer)
    unit_price: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))


class PlaylistTrack(Base):
    __tablename__ = "playlist_track"

    playlist_id: Mapped[int] = mapped_column(
        ForeignKey("playlists.playlist_id"), primary_key=True
    )
    track_id: Mapped[int] = mapped_column(
        ForeignKey("tracks.track_id"), primary_key=True
    )


class InvoiceLine(Base):
    __tablename__ = "invoice_line"

    invoice_line_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    invoice_id: Mapped[int | None] = mapped_column(Integer)
    track_id: Mapped[int | None] = mapped_column(ForeignKey("tracks.track_id"))
    unit_price: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    quantity: Mapped[int | None] = mapped_column(Integer)
