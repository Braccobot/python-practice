def make_album(artist_name, album_name, songs_number = None):
    if songs_number:
        album = {'title' : album_name.title(),
                'artist' : artist_name.title(),
                'tracks' : songs_number}
    else:
        album = {'title' : album_name.title(),
                'artist' : artist_name.title()}
    return album

while True:
    print("\nEnter the title of an album and the name of its artist")
    print("Enter 'q' at any moment to exit the program")
    title = input("Title: ")
    if title == 'q':
        break
    artist = input("Artist: ")
    if artist == 'q':
        break
    album = make_album(artist, title)
    print(album)