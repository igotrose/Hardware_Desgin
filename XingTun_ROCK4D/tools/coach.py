#!/usr/bin/env python3
"""从终端启动 ROCK 4D 电源板的只读原理图教练。"""

import argparse
import hashlib
import os
from pathlib import Path
import shlex
import shutil
import sys
import time


TOOLS = Path(__file__).resolve().parent
BOARD = TOOLS.parent / "power"
ROOT_SHEET = "power-v3.kicad_sch"
MAC_CODEX = "/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex"
MAC_KICAD = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"


def fingerprint(board):
    digest = hashlib.sha256()
    sheets = sorted(board.glob("*.kicad_sch"))
    if board / ROOT_SHEET not in sheets:
        raise FileNotFoundError(board / ROOT_SHEET)
    for sheet in sheets:
        if sheet.name.startswith((".", "~", "_autosave-")):
            continue
        digest.update(os.fsencode(sheet.name))
        digest.update(b"\0")
        digest.update(hashlib.sha256(sheet.read_bytes()).digest())
    return digest.hexdigest()


def wait_for_save(board, previous):
    candidate = None
    while True:
        try:
            current = fingerprint(board)
            if current != previous and current == candidate:
                return current
            candidate = current
        except OSError:
            candidate = None
        time.sleep(1.2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode")
    wait = commands.add_parser("wait", help="等待下一次原理图内容变更")
    wait.add_argument("previous", metavar="SHA256")
    args = parser.parse_args()
    if args.mode == "wait":
        print(wait_for_save(BOARD, args.previous), flush=True)
        return

    codex = shutil.which("codex") or shutil.which(MAC_CODEX)
    kicad = shutil.which("kicad-cli") or shutil.which(MAC_KICAD)
    if not codex or not kicad:
        parser.exit(1, "请确认本机已安装 Codex CLI 和 KiCad。\n")
    try:
        initial = fingerprint(BOARD)
        rules = (TOOLS / "电源板绘图指导.md").read_text(encoding="utf-8")
    except OSError as error:
        parser.exit(1, f"读取工程失败，请确认工程盘已连接。\n{error}\n")

    helper = shlex.join([sys.executable, str(TOOLS / "coach.py"), "wait"])
    netlist = shlex.join([kicad, "sch", "export", "netlist", "--format", "kicadxml",
                          "-o", "/dev/stdout", ROOT_SHEET])
    prompt = (f"{rules}\n本次启动的指纹为 {initial}。\n"
              f"等待命令为 {helper} <上次指纹>，执行时用实际指纹替换占位符。\n"
              f"从当前工作目录读取网表的命令为 {netlist}。")
    os.chdir(BOARD)
    os.execv(codex, [codex, "-C", str(BOARD), "-s", "read-only", prompt])


if __name__ == "__main__":
    main()
