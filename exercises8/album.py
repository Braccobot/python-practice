def make_album(artist_name, album_name, songs_number = None):
    if songs_number:
        album = {'title' : album_name.title(),
                'artist' : artist_name.title(),
                'tracks' : songs_number}
    else:
        album = {'title' : album_name.title(),
                'artist' : artist_name.title()}
    return album

album = make_album('my chemical romance', 'the black parade')
print(album)
album = make_album('michael mechanical', 'black pardon')
print(album)
album = make_album('john ligma', 'sugondese nuts')
print(album)
album = make_album('my chemical romance', 'the black parade', 13)
print(album)