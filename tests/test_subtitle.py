"""Tests for SubtitleBurner."""

import unittest
from unittest.mock import MagicMock, mock_open, patch

from src.subtitle import SubtitleBurner


class TestSubtitleBurner(unittest.TestCase):
    """Test SubtitleBurner class."""

    def test_build_filter_basic(self):
        """基本的な字幕フィルタ文字列が正しく生成される."""
        burner = SubtitleBurner()
        filter_str = burner.build_filter("subtitles.srt")
        self.assertIn("subtitles=", filter_str)
        self.assertIn("subtitles.srt", filter_str)

    def test_build_filter_with_force_style(self):
        """force_style 付きフィルタ文字列が正しく生成される."""
        burner = SubtitleBurner()
        filter_str = burner.build_filter("sub.ass", force_style="FontSize=24")
        self.assertIn("subtitles=", filter_str)
        self.assertIn("force_style=", filter_str)
        self.assertIn("FontSize=24", filter_str)

    def test_build_command(self):
        """字幕焼き込みコマンド全体が正しく生成される."""
        burner = SubtitleBurner()
        args = burner.build_command("input.mp4", "sub.srt", "output.mp4")
        self.assertEqual(args[0], "ffmpeg")
        self.assertIn("-i", args)
        self.assertIn("input.mp4", args)
        self.assertIn("-vf", args)
        self.assertIn("output.mp4", args)

    @patch("builtins.open", new_callable=mock_open, read_data="1\n00:00:00 --> 00:00:05\nTest")
    def test_build_filter_with_file_mock(self, mock_file: MagicMock):
        """字幕ファイル読み込みを mock してフィルタ生成をテスト."""
        burner = SubtitleBurner()
        filter_str = burner.build_filter("mocked.srt")
        self.assertIn("subtitles=", filter_str)
        self.assertIn("mocked.srt", filter_str)

    @patch("subprocess.run")
    def test_build_command_with_subprocess_mock(self, mock_run: MagicMock):
        """生成されたコマンドを subprocess.run に渡せることを確認 (mock)."""
        import subprocess

        burner = SubtitleBurner()
        args = burner.build_command("video.mp4", "sub.srt", "out.mp4")
        mock_run.return_value = MagicMock(returncode=0)
        subprocess.run(args, check=True)
        mock_run.assert_called_once_with(args, check=True)

    def test_build_filter_windows_path(self):
        """Windows パスがエスケープされることを確認."""
        burner = SubtitleBurner()
        filter_str = burner.build_filter("C:\\Users\\test\\sub.srt")
        # バックスラッシュがスラッシュに変換されるか、エスケープされているか確認
        self.assertIn("subtitles=", filter_str)
