# Utiliser le depth de la caméra :

https://huggingface.co/docs/lerobot/v0.6.0/en/video_encoding_parameters#depth-streams

Les données de profondeurs sont reçu sur 16 bits entiers ou des float 32 bits. C'est bien trop lours pour une IA qui doit les lire en 8bits. On concatene ces données sous cette forme :
![depthSteam](../../../media/pictures/depth_stream.png)

Certains paramètres sont personnalisables et on chacun un rôle :
| Parameter | Type | Default | Description |
| --------------- | ------- | ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `vcodec` | `str` | `"hevc"` | HEVC Main 12 (a 12-bit-capable codec, MP4-compatible). |
| `extra_options` | `dict` | `{"x265-params": "lossless=1"}` | **Depth defaults to lossless** (exact round-trip); `crf` is ignored. Pass `extra_options={}` and set `crf` for a smaller lossy stream. |
| `pix_fmt` | `str` | `"gray12le"` | Single-channel 12-bit pixel format used to carry the quantized codes. |
| `depth_min` | `float` | `0.01` | Depth in metres mapped to quantum `0`. Values below are clipped on decode. |
| `depth_max` | `float` | `10.0` | Depth in metres mapped to quantum `4095`. Values above are clipped on decode. |
| `shift` | `float` | `3.5` | Pre-log offset (metres) used in logarithmic quantization for numerical stability near zero. Must satisfy `depth_min + shift > 0`. |
| `use_log` | `bool` | `True` | If `true`, quantize in log-space (recommended for typical depth sensors). Set to `false` for uniform/linear quantization. |

Dans `info.json` on retrouve toutes les infos du _rgb_encoder_ (les infos de la caméras donc dont les infos depth) et toutes ces infos font référence à la première capture faite dans la dataset. Donc même si on change par la suite les paramètres de l'encoder cela conservera ces données dans ce .json.
