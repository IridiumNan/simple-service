import re
import subprocess
from PIL import Image, ImageDraw, ImageFont


# ---------- 字体 ----------
def get_font(name: str, size: int):
    output = (
        subprocess.check_output(
            ["fc-match", "-f", "%{file}\n%{index}", name], text=True
        )
        .strip()
        .splitlines()
    )
    path = output[0]
    index = int(output[1]) if len(output) > 1 and output[1].isdigit() else 0
    return ImageFont.truetype(path, size, index=index)


# FONT_NAME = "0xProto Nerd Font Mono"
FONT_NAME = "Noto Sans Mono CJK SC"
mono = get_font(FONT_NAME, 17 + 5)
title_font = get_font(FONT_NAME, 15 + 5)
small_font = get_font(FONT_NAME, 13 + 5)

# ---------- 颜色定义 ----------
CMD_COLOR = "#4ade80"  # 绿色：最前面的命令
FLAG_COLOR = "#38bdf8"  # 蓝色：flag (-y, -w1, -vz 等)
ARG_COLOR = "#ffffff"  # 白色：其他位置参数
TEXT_COLOR = "#dbe5f0"  # 空格及默认文本颜色
COMMENT_COLOR = "#64748b"  # 灰蓝色：# 开头的注释


# ---------- 文本解析函数 ----------
def parse_content(raw_text: str):
    """
    直接解析终端脚本文本：
    - 保留代码块内部的空行
    - # 开头行及行内注释按注释上色
    - 其余非空行直接按命令行（命令、flag、参数）解析上色
    """
    parsed_lines = []

    # 仅去除分块首尾多余换行，保留内部空行
    for line in raw_text.strip("\r\n").splitlines():
        # 1. 保留空行
        if not line.strip():
            parsed_lines.append(("blank", []))
            continue

        stripped = line.lstrip()
        indent = line[: len(line) - len(stripped)]

        # 2. 整行注释
        if stripped.startswith("#"):
            parsed_lines.append(("comment", [(line, COMMENT_COLOR)]))
            continue

        # 3. 非注释行直接按命令行解析（兼容可选的 "$ " 前缀）
        segments = []
        if indent:
            segments.append((indent, TEXT_COLOR))

        cmd_body = stripped
        if cmd_body.startswith("$ "):
            segments.append(("$ ", TEXT_COLOR))
            cmd_body = cmd_body[2:]

        tokens = re.split(r"(\s+)", cmd_body)
        is_command = True
        in_comment = False

        for token in tokens:
            if not token:
                continue
            if in_comment:
                segments.append((token, COMMENT_COLOR))
            elif token.startswith("#"):
                in_comment = True
                segments.append((token, COMMENT_COLOR))
            elif token.isspace():
                segments.append((token, TEXT_COLOR))
            elif is_command:
                segments.append((token, CMD_COLOR))
                # is_command = False
                is_command = token == "sudo"
            elif token.startswith("-"):
                segments.append((token, FLAG_COLOR))
            else:
                segments.append((token, ARG_COLOR))

        parsed_lines.append(("command", segments))

    return parsed_lines


def generate_pic(idx: int, terminal_text: str):
    lines = parse_content(terminal_text)

    W = 1000
    line_height = 36
    blank_height = 22  # 空行高度

    content_height = sum(
        blank_height if kind == "blank" else line_height for kind, _ in lines
    )
    H = max(600, 85 + content_height + 45)

    img = Image.new("RGB", (W, H), "#0f172a")
    draw = ImageDraw.Draw(img)

    # ---------- 标题栏 ----------
    draw.rectangle((0, 0, W, 48), fill="#e8edf3")

    for x, color in [(22, "#ff5f57"), (48, "#febc2e"), (74, "#28c840")]:
        draw.ellipse((x, 16, x + 14, 30), fill=color)

    draw.text(
        (110, 15), "terminal - connectivity checks", fill="#475569", font=title_font
    )

    y = 85

    for kind, segments in lines:
        if kind == "blank":
            y += blank_height
            continue

        x = 45
        for text, color in segments:
            draw.text((x, y), text, font=mono, fill=color)
            x += draw.textlength(text, font=mono)

        y += line_height

    file_name = f"out/terminal_{idx}.png"
    img.save(file_name)
    print(f"图片生成成功：{file_name}")


with open("terminal.sh", "r", encoding="utf-8") as f:
    all_content = f.read()

for i, text in enumerate(re.split(r"(?m)^\s*# -\s*\r?\n?", all_content)):
    if not text.strip():
        continue
    generate_pic(i, text)
