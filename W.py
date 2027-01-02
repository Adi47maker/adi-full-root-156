# TUNEL 12 VIDEO qp = 1
import os
qp = 1
SCENES = [
    "tunel12_tabela_dokaza.png",
    "tunel12_kingston_vs_fez_nadogradjen.png",
]
AUDIO = "naracija.mp3"
IZLAZ = "tunel12.mp4"

for ime in SCENES + [AUDIO]:
    print("[PROMATRAJ]", ime, os.path.exists(ime), os.path.getsize(ime) if os.path.exists(ime) else 0)
    assert os.path.exists(ime) and os.path.getsize(ime) > 0, ime

from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips
audio = AudioFileClip(AUDIO)
trajanje = audio.duration / len(SCENES)
klipovi = []
for ime in SCENES:
    klip = ImageClip(ime).set_duration(trajanje).resize((1920, 1080))
    klipovi.append(klip)
video = concatenate_videoclips(klipovi, method="compose").set_audio(audio)
video.write_videofile(IZLAZ, fps=24, codec="libx264", audio_codec="aac")
print("[IZVJESTI]", IZLAZ, "gotov qp =", qp)
