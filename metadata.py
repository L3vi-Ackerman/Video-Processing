from argparse import Namespace
import argparse
from pymediainfo import MediaInfo


class Cli:
    def __init__(self, args: Namespace) -> None:
        self.args = args

    def start(self):
        self._execute()

    def _execute(self):
        media_info = MediaInfo.parse(args.videoPath, output="JSON")
        print(media_info)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-v", "--videoPath")

    args = parser.parse_args()

    Cli(args).start()
