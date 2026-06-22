"""CommandBuilder: 複数のフィルタを組み合わせて ffmpeg コマンドを構築."""


class CommandBuilder:
    """ffmpeg コマンドを段階的に構築するビルダークラス."""

    def __init__(self):
        """初期化."""
        self.inputs: list[str] = []
        self.filters: list[str] = []
        self.output: str = ""
        self.codec_options: list[str] = []

    def add_input(self, input_path: str) -> "CommandBuilder":
        """入力ファイルを追加.

        Args:
            input_path: 入力ファイルパス

        Returns:
            self (メソッドチェーン用)
        """
        self.inputs.append(input_path)
        return self

    def add_filter(self, filter_str: str) -> "CommandBuilder":
        """ビデオフィルタを追加.

        Args:
            filter_str: フィルタ文字列 (例: "scale=1080:1920")

        Returns:
            self (メソッドチェーン用)
        """
        self.filters.append(filter_str)
        return self

    def set_output(self, output_path: str) -> "CommandBuilder":
        """出力ファイルパスを設定.

        Args:
            output_path: 出力ファイルパス

        Returns:
            self (メソッドチェーン用)
        """
        self.output = output_path
        return self

    def add_codec_option(self, option: str, value: str) -> "CommandBuilder":
        """コーデックオプションを追加.

        Args:
            option: オプション名 (例: "-c:v")
            value: オプション値 (例: "libx264")

        Returns:
            self (メソッドチェーン用)
        """
        self.codec_options.extend([option, value])
        return self

    def build(self) -> list[str]:
        """最終的な ffmpeg コマンド引数リストを生成.

        Returns:
            ffmpeg コマンドライン引数のリスト
        """
        args = ["ffmpeg"]
        for inp in self.inputs:
            args.extend(["-i", inp])
        if self.filters:
            args.extend(["-vf", ",".join(self.filters)])
        args.extend(self.codec_options)
        if self.output:
            args.append(self.output)
        return args
