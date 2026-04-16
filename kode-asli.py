# Modul Playlist
def t(a, b):
    # mengecek limit lagu
    if len(a.songs) > 50:
        print("Penuh")
        return 0
    
    a.songs.append(b)
    
    # update durasi
    d = 0
    for i in a.songs:
        d = d + i.dur
        
    a.total_dur = d
    a.save()
    
    print("Berhasil tambah lagu " + b.title)
    return 1