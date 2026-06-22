"""SubtitleBurner: 字幕焼き込みフィルタを生成."""


class SubtitleBurner:
    """SRT/ASS 字幕を動画に焼き込むためのフィルタ文字列を生成."""

    def build_filter(self, subtitle_path: str, force_style: str | None = None) -> str:
        """字幕焼き込みフィルタ文字列を生成.

        Args:
            subtitle_path: 字幕ファイルのパス (.srt, .ass など)
            force_style: ASS スタイル上書き文字列 (例: "FontSize=24,PrimaryColour=&H00FFFF")

        Returns:
            ffmpeg の -vf に渡すフィルタ文字列 (例: "subtitles=sub.srt")
        """
        # Windows パス対策: バックスラッシュをエスケープ
        escaped_path = subtitle_path.replace("\\", "/").replace(":", r"\\:")
        if force_style:
            return f"subtitles={escaped_path}:force_style='{force_style}'"
        return f"subtitles={escaped_path}"

    def build_command(self, input_path: str, subtitle_path: str, output_path: str) -> list[str]:
        """字幕焼き込み全体コマンドを生成.

        Args:
            input_path: 入力動画パス
            subtitle_path: 字幕ファイルパス
            output_path: 出力動画パス

        Returns:
            ffmpeg コマンドライン引数のリスト
        """
        filter_str = self.build_filter(subtitle_path)
        return ["ffmpeg", "-i", input_path, "-vf", filter_str, output_path]
