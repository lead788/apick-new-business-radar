#!/usr/bin/env python3
"""신규 개업 사업체 레이더 — 신규 개업 사업체를 지역별로 모아 지난 실행과 비교해 새로 나타난 곳만 알려 줍니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
