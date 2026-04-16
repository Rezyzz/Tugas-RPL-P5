MAX_SONGS_PER_PLAYLIST = 50

def calculate_playlist_duration(playlist):
    """Menghitung total durasi seluruh lagu di dalam playlist."""
    return sum(song.duration for song in playlist.songs)

def add_song_to_playlist(playlist, song):
    """
    Menambahkan lagu ke playlist.
    Terdapat batasan jumlah lagu untuk menjaga efisiensi query database 
    dan kecepatan waktu muat (load time) di sisi pengguna.
    """
    if len(playlist.songs) >= MAX_SONGS_PER_PLAYLIST:
        raise ValueError("Gagal: Playlist sudah mencapai batas maksimal lagu.")
        
    playlist.songs.append(song)
    playlist.total_duration = calculate_playlist_duration(playlist)
    playlist.save()
    
    return True