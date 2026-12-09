from db import engine
from db import metadata
import sqlalchemy
import csv

def import_csv(table_name, path):
    table = metadata.tables[table_name]
    with open(path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        lines = list(reader)
    if not lines:
        return
    with engine.begin() as conn:
        conn.execute(sqlalchemy.insert(table), lines)

#import_csv("artists", "data/artists.csv")
#import_csv("genres", "data/genres.csv")
#import_csv("playlists", "data/playlists.csv")
#import_csv("albums", "data/albums.csv")
#import_csv("tracks", "data/tracks.csv")
#import_csv("playlist_track", "data/playlist_track.csv")
import_csv("invoice_line", "data/invoice_line.csv")
