from aiogram.types import Message
from aiogram.methods import SendAudio
from aiogram import Router
import subprocess
import yt_dlp,os
from aiogram.types import FSInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardMarkup

search_music_yt = Router()


# builder buttons

@search_music_yt.message()
async def search_music_handler(msg: Message):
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

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch1:{msg.text}", download=True)



    with open('m.txt', 'w', encoding='utf-8') as f:
        f.write(info)


    audio_path = info["entries"][0]["requested_downloads"][0]["filepath"]

    await msg.answer_audio(FSInputFile(audio_path))
    os.remove(audio_path)