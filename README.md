# ffmpeg Vertical Video Recipes

[![CI](https://github.com/itoshota9029/sterriar-sample-ffmpeg-vertical-video-recipes/actions/workflows/ci.yml/badge.svg)](https://github.com/itoshota9029/sterriar-sample-ffmpeg-vertical-video-recipes/actions/workflows/ci.yml)

**9:16 縦動画生成のための ffmpeg レシピ集**

字幕焼き込み・音声合成・サイズ変換など、縦型動画 (1080x1920) を生成するための ffmpeg コマンドライン引数を簡単に構築できる Python ライブラリです。

## Features

- **AspectConverter**: 横動画を 9:16 縦動画に変換（黒帯追加またはクロップ）
- **SubtitleBurner**: SRT/ASS 字幕ファイルの焼き込みコマンド生成
- **AudioMixer**: 音声ファイルの合成・ミックスコマンド生成
- **CommandBuilder**: 複数フィルタを組み合わせて最終的な ffmpeg コマンドラインを構築

## Installation

```bash
git clone https://github.com/itoshota9029/sterriar-sample-ffmpeg-vertical-video-recipes.git
cd sterriar-sample-ffmpeg-vertical-video-recipes
pip install -e .
```

## Usage

### 横動画を縦動画に変換（黒帯追加）

```python
from src.converter import AspectConverter

converter = AspectConverter(output_width=1080, output_height=1920)
args = converter.to_vertical_with_padding("input.mp4", "output.mp4")
print(" ".join(args))
# ffmpeg -i input.mp4 -vf scale=1080:-1,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black ...
```

### 字幕を焼き込む

```python
from src.subtitle import SubtitleBurner

burner = SubtitleBurner()
filter_str = burner.build_filter("subtitles.srt")
print(filter_str)
# subtitles=subtitles.srt
```

### 音声をミックス

```python
from src.audio import AudioMixer

mixer = AudioMixer()
args = mixer.mix_audio("video.mp4", "bgm.mp3", "output.mp4", video_volume=1.0, audio_volume=0.3)
print(" ".join(args))
# ffmpeg -i video.mp4 -i bgm.mp3 -filter_complex [0:a]volume=1.0[a0];[1:a]volume=0.3[a1];[a0][a1]amix=inputs=2 ...
```

### 複数フィルタを統合

```python
from src.builder import CommandBuilder

builder = CommandBuilder()
builder.add_input("input.mp4")
builder.add_filter("scale=1080:1920")
builder.add_filter("subtitles=sub.srt")
builder.set_output("output.mp4")
args = builder.build()
print(" ".join(args))
# ffmpeg -i input.mp4 -vf scale=1080:1920,subtitles=sub.srt output.mp4
```

## Development

```bash
pip install -e ".[dev]"
ruff check
ruff format --check
pytest
```

## License

MIT
