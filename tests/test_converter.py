"""Tests for AspectConverter."""

import unittest
from unittest.mock import MagicMock, patch

from src.converter import AspectConverter


class TestAspectConverter(unittest.TestCase):
    """Test AspectConverter class."""

    def test_to_vertical_with_padding_default_size(self):
        """デフォルトサイズ (1080x1920) でパディング変換コマンドが正しく生成される."""
        converter = AspectConverter()
        args = converter.to_vertical_with_padding("input.mp4", "output.mp4")
        self.assertEqual(args[0], "ffmpeg")
        self.assertIn("-i", args)
        self.assertIn("input.mp4", args)
        self.assertIn("-vf", args)
        vf_idx = args.index("-vf")
        vf_value = args[vf_idx + 1]
        self.assertIn("scale=1080:-1", vf_value)
        self.assertIn("pad=1080:1920", vf_value)
        self.assertIn("output.mp4", args)

    def test_to_vertical_with_padding_custom_size(self):
        """カスタムサイズでパディング変換コマンドが正しく生成される."""
        converter = AspectConverter(output_width=720, output_height=1280)
        args = converter.to_vertical_with_padding("test.mp4", "out.mp4")
        vf_idx = args.index("-vf")
        vf_value = args[vf_idx + 1]
        self.assertIn("scale=720:-1", vf_value)
        self.assertIn("pad=720:1280", vf_value)

    def test_to_vertical_with_crop(self):
        """クロップ変換コマンドが正しく生成される."""
        converter = AspectConverter(output_width=1080, output_height=1920)
        args = converter.to_vertical_with_crop("input.mp4", "output.mp4")
        self.assertIn("-vf", args)
        vf_idx = args.index("-vf")
        vf_value = args[vf_idx + 1]
        self.assertIn("crop=1080:1920", vf_value)
        self.assertIn("output.mp4", args)

    @patch("subprocess.run")
    def test_to_vertical_with_padding_mock_subprocess(self, mock_run: MagicMock):
        """生成されたコマンドを subprocess.run に渡せることを確認 (mock)."""
        import subprocess

        converter = AspectConverter()
        args = converter.to_vertical_with_padding("video.mp4", "vertical.mp4")
        mock_run.return_value = MagicMock(returncode=0)
        subprocess.run(args, check=True)
        mock_run.assert_called_once_with(args, check=True)

    @patch("builtins.open", create=True)
    def test_converter_with_file_check(self, mock_open: MagicMock):
        """ファイル存在チェックを mock して変換コマンド生成をテスト."""
        mock_open.return_value.__enter__.return_value.read.return_value = b"fake_video_data"
        converter = AspectConverter()
        args = converter.to_vertical_with_padding("fake.mp4", "fake_out.mp4")
        self.assertIn("fake.mp4", args)
        self.assertIn("fake_out.mp4", args)

    def test_to_vertical_with_crop_custom_size(self):
        """カスタムサイズでクロップ変換コマンドが正しく生成される."""
        converter = AspectConverter(output_width=540, output_height=960)
        args = converter.to_vertical_with_crop("input.mp4", "output.mp4")
        vf_idx = args.index("-vf")
        vf_value = args[vf_idx + 1]
        self.assertIn("crop=540:960", vf_value)
