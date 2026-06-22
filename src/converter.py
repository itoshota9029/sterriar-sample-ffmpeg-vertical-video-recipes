"""AspectConverter: 動画のアスペクト比を変換するための ffmpeg コマンド生成."""


class AspectConverter:
    """横動画を縦動画 (9:16) に変換するコマンド引数を生成."""

    def __init__(self, output_width: int = 1080, output_height: int = 1920):
        """初期化.

        Args:
            output_width: 出力動画の幅 (default: 1080)
            output_height: 出力動画の高さ (default: 1920)
        """
        self.output_width = output_width
        self.output_height = output_height

    def to_vertical_with_padding(self, input_path: str, output_path: str) -> list[str]:
        """横動画を縦動画に変換（上下または左右に黒帯追加）.

        Args:
            input_path: 入力動画パス
            output_path: 出力動画パス

        Returns:
            ffmpeg コマンドライン引数のリスト
        """
        scale_filter = f"scale={self.output_width}:-1"
        pad_filter = f"pad={self.output_width}:{self.output_height}:(ow-iw)/2:(oh-ih)/2:black"
        vf = f"{scale_filter},{pad_filter}"
        return [
            "ffmpeg",
            "-i",
            input_path,
            "-vf",
            vf,
            "-c:a",
            "copy",
            output_path,
        ]

    def to_vertical_with_crop(self, input_path: str, output_path: str) -> list[str]:
        """横動画を縦動画に変換（中央クロップ）.

        Args:
            input_path: 入力動画パス
            output_path: 出力動画パス

        Returns:
            ffmpeg コマンドライン引数のリスト
        """
        crop_filter = f"crop={self.output_width}:{self.output_height}"
        return [
            "ffmpeg",
            "-i",
            input_path,
            "-vf",
            crop_filter,
            "-c:a",
            "copy",
            output_path,
        ]
