from aiogram.types import Message, CallbackQuery
from aiogram.methods import SendAudio
from aiogram import Router
import subprocess
import yt_dlp,os
from aiogram.types import FSInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardMarkup

search_music_yt = Router()


ydl_opts = {
    "format": "m4a",
    "cookiefile": "youtube_dl/cookies.txt",
    "remote_components": ["ejs:github"],
    # ℹ️ See help(yt_dlp.postprocessor) for a list of available Postprocessors and their arguments
    'postprocessors': [{  # Extract audio using ffmpeg
    'key': 'FFmpegExtractAudio',
        'preferredcodec': 'm4a',

        }],
    'extract_flat': True,      
    'quiet': True,            
    'no_warnings': True,       
    'ignoreerrors': True,      
    }



req_song = []

# builder buttons

def builder_buttons_songs(
    songs: list[str],
) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for i, song in enumerate(songs):
        builder.button(text=song, callback_data="song_" + str(i))
    builder.adjust(2)

    return builder.as_markup()

@search_music_yt.message()
async def search_music_handler(msg: Message):
    
    del req_song[:10]

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(
            f"ytsearch10:{msg.text}",
            download=False
        )
    

    songs = info["entries"]

    for song in songs:
        req_song.append(song.get('url'))


    print(f"Количество найденных треков: {len(songs)}\nСсылки: {req_song}")
    await msg.answer(
        "Выберите трек",
        reply_markup=builder_buttons_songs(
            [song["title"] for song in songs]
        )
    )

@search_music_yt.callback_query(lambda c: c.data.startswith("song_"))
async def callback_song_button(call: CallbackQuery):
    song_index = int(call.data.split("_")[1])

    song_url = req_song[song_index]
    print(f"Выбран трек: {song_url}")
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl: 
        
        info = ydl.extract_info(song_url, download=True)
        
        song_file_path = info["requested_downloads"][0]["filepath"]
        await call.message.answer_audio(audio=FSInputFile(song_file_path))

        # Удаляем файл после отправки
        os.remove(song_file_path)