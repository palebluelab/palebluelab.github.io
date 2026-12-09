#!/usr/bin/env python3
"""Video pins: slow zoom/pan over own cover/pin images (ffmpeg). Output 1000x1500 H.264 mp4, 8 s.
Usage: python3 tools/video_pins.py   (writes video/<name>.mp4)"""
import subprocess, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, SEC = 1000, 1500, 30, 8
N = FPS * SEC
# name, source image, mode
VIDEOS = [
    ("geminids-guide", "img/geminids-meteor-shower-stargazing-gear.png", "zoom_in"),
    ("star-projectors-guide", "img/star-projectors-and-moon-lamps-for-kids.png", "pan_down"),
]
def vf(mode):
    # upscale 2x first so zoompan is smooth (no jitter)
    pre = f"scale={W*2}:{H*2},"
    if mode == "zoom_in":
        z = f"zoompan=z='1+0.06*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={W}x{H}:fps={FPS}"
    else:  # pan_down at fixed 1.18 zoom
        z = f"zoompan=z='1.08':x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*on/{N}':d={N}:s={W}x{H}:fps={FPS}"
    return pre + z + ",fade=t=in:st=0:d=0.4,fade=t=out:st=%s:d=0.4,format=yuv420p" % (SEC-0.4)
for name, src, mode in VIDEOS:
    out = os.path.join(ROOT, "video", name + ".mp4")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-loop","1","-i",os.path.join(ROOT,src),
        "-vf",vf(mode),"-t",str(SEC),"-r",str(FPS),"-c:v","libx264","-preset","medium","-crf","20",
        "-movflags","+faststart","-an",out],check=True)
    print("wrote", out)
