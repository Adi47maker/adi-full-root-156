# TUNEL 12 VIDEO qp = 1
import os
qp = 1
SCENES = [
    "tunel12_tabela_dokaza.png",
    "tunel12_kingston_vs_fez_nadogradjen.png",
]
AUDIO = "naracija.mp3"
IZLAZ = "tunel12.mp4"
for ime in SCENES:
    print("[PROMATRAJ]", ime, os.path.exists(ime), os.path.getsize(ime) if os.path.exists(ime) else 0)
    assert os.path.exists(ime) and os.path.getsize(ime) > 0, ime
print("[PROMATRAJ]", AUDIO, os.path.exists(AUDIO))
try:
    from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips
except ModuleNotFoundError:
    from moviepy import ImageClip, AudioFileClip, concatenate_videoclips
if os.path.exists(AUDIO) and os.path.getsize(AUDIO) > 0:
    audio = AudioFileClip(AUDIO)
    trajanje = audio.duration / len(SCENES)
else:
    audio = None
    trajanje = 8
klipovi = [ImageClip(ime).with_duration(trajanje).resized((1920, 1080)) if hasattr(ImageClip(SCENES[0]), "with_duration") else ImageClip(ime).set_duration(trajanje).resize((1920, 1080)) for ime in SCENES]
video = concatenate_videoclips(klipovi, method="compose")
if audio:
    video = video.with_audio(audio) if hasattr(video, "with_audio") else video.set_audio(audio)
video.write_videofile(IZLAZ, fps=24, codec="libx264", audio_codec="aac")
print("[IZVJESTI]", IZLAZ, "gotov qp =", qp)
