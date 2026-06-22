"""AudioMixer: 音声ファイルをミックスするための ffmpeg コマンド生成."""


class AudioMixer:
    """複数の音声をミックスする filter_complex を生成."""

    def mix_audio(
        self,
        video_path: str,
        audio_path: str,
        output_path: str,
        video_volume: float = 1.0,
        audio_volume: float = 0.5,
    ) -> list[str]:
        """動画の音声とBGMをミックス.

        Args:
            video_path: 入力動画パス
            audio_path: ミックスする音声ファイルパス
            output_path: 出力動画パス
            video_volume: 動画音声のボリューム (0.0-1.0)
            audio_volume: BGM のボリューム (0.0-1.0)

        Returns:
            ffmpeg コマンドライン引数のリスト
        """
        filter_complex = (
            f"[0:a]volume={video_volume}[a0];"
            f"[1:a]volume={audio_volume}[a1];"
            f"[a0][a1]amix=inputs=2:duration=shortest"
        )
        return [
            "ffmpeg",
            "-i",
            video_path,
            "-i",
            audio_path,
            "-filter_complex",
            filter_complex,
            "-c:v",
            "copy",
            output_path,
        ]

    def replace_audio(self, video_path: str, audio_path: str, output_path: str) -> list[str]:
        """動画の音声を別の音声に差し替え.

        Args:
            video_path: 入力動画パス
            audio_path: 差し替える音声ファイルパス
            output_path: 出力動画パス

        Returns:
            ffmpeg コマンドライン引数のリスト
        """
        return [
            "ffmpeg",
            "-i",
            video_path,
            "-i",
            audio_path,
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c:v",
            "copy",
            "-shortest",
            output_path,
        ]
