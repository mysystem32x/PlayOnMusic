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
        }]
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
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(
            f"ytsearch10:{msg.text}",
            download=False
        )

    songs = info["entries"]

    req_song.clear()
    req_song.extend(songs)

    await msg.answer(
        "Выберите трек",
        reply_markup=builder_buttons_songs(
            [song["title"] for song in songs]
        )
    )
@search_music_yt.callback_query(lambda c: c.data.startswith("song_"))
async def callback_song_button(call: CallbackQuery):
    song_index = int(call.data.split("_")[1])

    songs = req_song[song_index]

    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl: 
        info = ydl.extract_info(songs['webpage_url'], download=True)
        
        song_title = req_song[song_index]['title']
        print(f"Downloading {song_title}...")

        song_file_path = info["requested_downloads"][0]["filepath"]
        await call.message.answer_audio(audio=FSInputFile(song_file_path), caption=f"Вот ваш трек: {song_title}")


        # Удаляем файл после отправки
        os.remove(song_file_path)