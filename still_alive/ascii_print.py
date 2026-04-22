import time




# reformats the time stamps from the .lrc fimes into a float with seconds, easier to deal with


def getlyrics(lyrics_filepath):

    split_lyrics = []

    # read lyrics from file
    lyrics = open(lyrics_filepath, 'r')

    split_lyrics = lyrics.read().split('\n')


    return split_lyrics


def decode_time(string):

    string.remove('[]')




    pass





lyrics_filepath = '/home/hampus/Documents/coding/still_alive/Portal_-_Still_Alive.lrc'

getlyrics(lyrics_filepath)