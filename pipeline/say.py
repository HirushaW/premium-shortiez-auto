import sys,soundfile as sf
from kokoro_onnx import Kokoro
D='/tmp/claude-0/-home-user/a3d54266-28fa-5333-b88e-cd7c7d514032/scratchpad/tts/'
k=Kokoro(D+'kokoro-q8.onnx',D+'voices.bin')
text=open(sys.argv[1]).read(); voice=sys.argv[3] if len(sys.argv)>3 else 'am_michael'
spd=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
s,sr=k.create(text,voice=voice,speed=spd,lang='en-us'); sf.write(sys.argv[2],s,sr); print(len(s)/sr)
