# MediaConvert

MediaConvert est un package Python de conversion de fichiers
multimédias, actuellement en cours de développement.

## Installation

Depuis le dossier du projet :

```bash
pip install .
```

## Utilisation

La conversion nécessite FFmpeg.

```python
from MediaConvert import convert

convert("audio.wav", "audio.mp3")
```
