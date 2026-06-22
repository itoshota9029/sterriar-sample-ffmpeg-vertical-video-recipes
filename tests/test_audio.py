"""Tests for AudioMixer."""

import unittest
from unittest.mock import MagicMock, patch

from src.audio import AudioMixer


class TestAudioMixer(unittest.TestCase):
    """Test AudioMixer class."""

    def test_mix_audio_default_volumes(self):
        """デフォルトボリュームで音声ミックスコマンドが正しく生成される."""
        mixer = AudioMixer()
        args = mixer.mix_audio("video.mp4", "bgm.mp3", "output.mp4")
        self.assertEqual(args[0], "ffmpeg")
        self.assertIn("-i", args)
        self.assertIn("video.mp4", args)
        self.assertIn("bgm.mp3", args)
        self.assertIn("-filter_complex", args)
        fc_idx = args.index("-filter_complex")
        fc_value = args[fc_idx + 1]
        self.assertIn("volume=1.0", fc_value)
        self.assertIn("volume=0.5", fc_value)
        self.assertIn("amix=inputs=2", fc_value)

    def test_mix_audio_custom_volumes(self):
        """カスタムボリュームで音声ミックスコマンドが正しく生成される."""
        mixer = AudioMixer()
        args = mixer.mix_audio(
            "vid.mp4", "audio.mp3", "out.mp4", video_volume=0.8, audio_volume=0.3
        )
        fc_idx = args.index("-filter_complex")
        fc_value = args[fc_idx + 1]
        self.assertIn("volume=0.8", fc_value)
        self.assertIn("volume=0.3", fc_value)

    def test_replace_audio(self):
        """音声差し替えコマンドが正しく生成される."""
        mixer = AudioMixer()
        args = mixer.replace_audio("video.mp4", "new_audio.mp3", "output.mp4")
        self.assertIn("-map", args)
        self.assertIn("0:v", args)
        self.assertIn("1:a", args)
        self.assertIn("-shortest", args)
        self.assertIn("output.mp4", args)

    @patch("subprocess.run")
    def test_mix_audio_with_subprocess_mock(self, mock_run: MagicMock):
        """生成されたミックスコマンドを subprocess.run に渡せることを確認 (mock)."""
        import subprocess

        mixer = AudioMixer()
        args = mixer.mix_audio("video.mp4", "bgm.mp3", "mixed.mp4")
        mock_run.return_value = MagicMock(returncode=0)
        subprocess.run(args, check=True)
        mock_run.assert_called_once_with(args, check=True)

    @patch("builtins.open", create=True)
    def test_replace_audio_with_file_mock(self, mock_open_func: MagicMock):
        """ファイル読み込みを mock して音声差し替えコマンド生成をテスト."""
        mock_open_func.return_value.__enter__.return_value.read.return_value = b"fake_audio_data"
        mixer = AudioMixer()
        args = mixer.replace_audio("fake.mp4", "fake_audio.mp3", "fake_out.mp4")
        self.assertIn("fake.mp4", args)
        self.assertIn("fake_audio.mp3", args)
        self.assertIn("fake_out.mp4", args)

    def test_mix_audio_zero_volumes(self):
        """ボリューム 0.0 でミックスコマンドが生成される."""
        mixer = AudioMixer()
        args = mixer.mix_audio(
            "video.mp4", "bgm.mp3", "output.mp4", video_volume=0.0, audio_volume=0.0
        )
        fc_idx = args.index("-filter_complex")
        fc_value = args[fc_idx + 1]
        self.assertIn("volume=0.0", fc_value)
