"""Tests for CommandBuilder."""

import unittest
from unittest.mock import MagicMock, patch

from src.builder import CommandBuilder


class TestCommandBuilder(unittest.TestCase):
    """Test CommandBuilder class."""

    def test_build_simple_command(self):
        """シンプルなコマンドが正しく構築される."""
        builder = CommandBuilder()
        builder.add_input("input.mp4").set_output("output.mp4")
        args = builder.build()
        self.assertEqual(args[0], "ffmpeg")
        self.assertIn("-i", args)
        self.assertIn("input.mp4", args)
        self.assertIn("output.mp4", args)

    def test_build_with_filters(self):
        """フィルタ付きコマンドが正しく構築される."""
        builder = CommandBuilder()
        builder.add_input("input.mp4")
        builder.add_filter("scale=1080:1920")
        builder.add_filter("subtitles=sub.srt")
        builder.set_output("output.mp4")
        args = builder.build()
        self.assertIn("-vf", args)
        vf_idx = args.index("-vf")
        vf_value = args[vf_idx + 1]
        self.assertIn("scale=1080:1920", vf_value)
        self.assertIn("subtitles=sub.srt", vf_value)
        self.assertIn(",", vf_value)

    def test_build_with_codec_options(self):
        """コーデックオプション付きコマンドが正しく構築される."""
        builder = CommandBuilder()
        builder.add_input("input.mp4")
        builder.add_codec_option("-c:v", "libx264")
        builder.add_codec_option("-preset", "fast")
        builder.set_output("output.mp4")
        args = builder.build()
        self.assertIn("-c:v", args)
        self.assertIn("libx264", args)
        self.assertIn("-preset", args)
        self.assertIn("fast", args)

    def test_build_multiple_inputs(self):
        """複数入力のコマンドが正しく構築される."""
        builder = CommandBuilder()
        builder.add_input("video.mp4")
        builder.add_input("audio.mp3")
        builder.set_output("output.mp4")
        args = builder.build()
        i_indices = [i for i, arg in enumerate(args) if arg == "-i"]
        self.assertEqual(len(i_indices), 2)
        self.assertIn("video.mp4", args)
        self.assertIn("audio.mp3", args)

    @patch("subprocess.run")
    def test_build_with_subprocess_mock(self, mock_run: MagicMock):
        """構築されたコマンドを subprocess.run に渡せることを確認 (mock)."""
        import subprocess

        builder = CommandBuilder()
        builder.add_input("input.mp4")
        builder.add_filter("scale=720:1280")
        builder.set_output("output.mp4")
        args = builder.build()
        mock_run.return_value = MagicMock(returncode=0)
        subprocess.run(args, check=True)
        mock_run.assert_called_once_with(args, check=True)

    def test_method_chaining(self):
        """メソッドチェーンが正しく動作する."""
        builder = (
            CommandBuilder()
            .add_input("input.mp4")
            .add_filter("fps=30")
            .add_codec_option("-c:a", "aac")
            .set_output("output.mp4")
        )
        args = builder.build()
        self.assertIn("input.mp4", args)
        self.assertIn("-vf", args)
        self.assertIn("fps=30", args)
        self.assertIn("-c:a", args)
        self.assertIn("aac", args)
        self.assertIn("output.mp4", args)
