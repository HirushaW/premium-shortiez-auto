"""Fetches the free Kokoro voice and adds the word-timing output that voice.py needs.  python tools/get_voice.py [folder]
Files are checked against known fingerprints, so a changed download is refused."""
import hashlib, os, sys, urllib.request
import onnx
from onnx import helper, TensorProto

BASE = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
FILES = {
    'kokoro-q8.onnx': ('kokoro-v1.0.int8.onnx', '6e742170d309016e5891a994e1ce1559c702a2ccd0075e67ef7157974f6406cb'),
    'voices.bin': ('voices-v1.0.bin', 'bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d'),
}
D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'voice-model')
os.makedirs(D, exist_ok=True)
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
for name, (remote, want) in FILES.items():
    p = f'{D}/{name}'
    if not os.path.exists(p) or sha(p) != want:
        urllib.request.urlretrieve(BASE + remote, p)
    if sha(p) != want:
        sys.exit(f'{name} is not the file we know. Use the copy in this repo\'s release "tools" instead.')
m = onnx.load(f'{D}/kokoro-q8.onnx')
m.graph.node.append(helper.make_node('Cast', ['/encoder/Clip_output_0'], ['duration'], to=TensorProto.INT64))
m.graph.output.append(helper.make_empty_tensor_value_info('duration'))
m.graph.output[-1].type.tensor_type.elem_type = TensorProto.INT64
onnx.save(m, f'{D}/kokoro-q8-timed.onnx')
print('voice ready in', D)
