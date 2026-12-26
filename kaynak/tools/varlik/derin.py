# Tek fotoğraftan derinlik: Depth Anything V2 Small (Apache-2.0), onnx-community dönüşümü.
import requests
r=requests.get('https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model_quantized.onnx',timeout=300);r.raise_for_status()
open('/tmp/v/model_quantized.onnx','wb').write(r.content);print(len(r.content))
