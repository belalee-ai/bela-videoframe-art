# Bela VideoFrame Art

Turn one video frame or still image into a traceable art image with a human selection gate.

这是一个面向 Codex 的中文 Skill。它先从视频中提取可用候选帧，再根据主体轮廓、留白、线条节奏、空间层次和材质，推荐 13 种艺术转译方向。生成前保留人工确认，不会默认替用户决定帧和风格。

## 它能做什么

- 检查 MP4、MOV 及其他 FFmpeg 可解码视频的时长、尺寸、方向、帧率、HDR 信息和音轨。
- 结合时间覆盖、场景变化和局部清晰度提取 6–16 张候选帧。
- 生成带编号和时间码的联系表，再人工检查闭眼、模糊、遮挡、字幕和隐私风险。
- 支持直接上传原图或已导出视频帧。
- 推荐帧与风格组合，并说明构图改动程度和可见风险。
- 记录选帧、风格、比例、识别锚点、生成方式和验收状态。

命令行脚本只负责视频检查和选帧。最终图片需要当前 Codex 环境支持“用本地图片作为参考进行编辑”。如果客户端没有这项能力，Skill 应在选帧后停止，不会假装已经生成。

## 效果示例

以下原图和效果图都是 AI 生成的模拟素材，只用于说明风格区分能力，不是真实摄影或事实证据。

| 模拟原图 | 01 · 撕纸解构拼贴 |
| --- | --- |
| ![层叠街巷模拟原图](examples/01-source.png) | ![撕纸解构拼贴效果](examples/01-result-torn-paper-collage.png) |

| 模拟原图 | 07 · 瑞日留白编辑风 |
| --- | --- |
| ![白墙蓝门红椅模拟原图](examples/07-source.png) | ![瑞日留白编辑风效果](examples/07-result-swiss-japanese-editorial.png) |

### 13 种风格总览

| 模拟原图组 | 风格转译结果 |
| --- | --- |
| ![13张模拟原图](examples/source-atlas.png) | ![13种风格结果](examples/result-atlas.png) |

图片按从左到右、从上到下排列：

1. 撕纸解构拼贴
2. 极简木刻版画
3. 柔性包豪斯几何
4. 地理抽象拼贴
5. Riso 孔版叠印拼贴
6. 马蒂斯式剪纸色域
7. 瑞日留白编辑风
8. 单版压印绘画
9. 日照留白摄影
10. 当代线性构成
11. 色域地景绘画
12. 诗性水墨叙事
13. 大地色氛围绘画

## 安装

### 1. 准备依赖

- Python 3.9+
- FFmpeg，且 `ffmpeg` 和 `ffprobe` 都能从命令行调用
- Pillow 9.0+
- 支持 Skills 和本地参考图编辑的 Codex 环境

macOS：

```bash
brew install ffmpeg
python3 -m pip install "Pillow>=9.0"
```

Ubuntu / Debian：

```bash
sudo apt-get update
sudo apt-get install -y ffmpeg python3-pip
python3 -m pip install "Pillow>=9.0"
```

Windows 可从 [FFmpeg 官方下载页](https://ffmpeg.org/download.html) 安装 FFmpeg，再执行：

```powershell
py -m pip install "Pillow>=9.0"
```

当前完整实测环境为 macOS、Python 3.11、FFmpeg 8.1、Pillow 12.2。Windows 和 Linux 的完整生图链路尚未验证，欢迎提交可复现的 issue。

### 2. 安装 Skill

克隆仓库后，把仓库中的 `bela-videoframe-art` 目录复制到 Codex Skills 目录。

macOS / Linux：

```bash
git clone https://github.com/belalee-ai/bela-videoframe-art.git
mkdir -p ~/.codex/skills
cp -R bela-videoframe-art/bela-videoframe-art ~/.codex/skills/
```

Windows PowerShell：

```powershell
git clone https://github.com/belalee-ai/bela-videoframe-art.git
New-Item -ItemType Directory -Force "$HOME/.codex/skills" | Out-Null
Copy-Item -Recurse -Force "bela-videoframe-art/bela-videoframe-art" "$HOME/.codex/skills/"
```

若 Codex 已打开，安装后重新启动一次，让它重新扫描 Skills。

### 3. 检查环境

```bash
python3 ~/.codex/skills/bela-videoframe-art/scripts/check_environment.py
```

看到 `"ok": true` 表示视频选帧依赖已经齐全。这个检查不代表客户端一定支持参考图生成；生图能力由运行环境提供。

## 使用教程

### 路线 A：让 AI 推荐风格

1. 在 Codex 中输入：`用 $bela-videoframe-art，14 + 视频`。
2. 上传视频，或提供本地视频路径。
3. Skill 检查视频并生成候选联系表。
4. 根据画面选择，例如：`选 07，让 AI 帮我选风格`。
5. 生成前回答图片比例。暂时不选时默认 `1:1`；`3:4` 只在明确确认时使用。
6. 检查人脸、手、文字、标志、动作和识别锚点，通过后再标记为 `最终图已验收`。

### 路线 B：先选风格

1. 输入：`用 $bela-videoframe-art，05 + 视频`，或 `07 + 图片`。
2. Skill 保留这个选择，再检查素材是否适合。
3. 如果适配弱，它会说明可见冲突，但不会擅自更换风格。
4. 视频模式回复类似 `选 03，沿用风格 05`；图片模式确认素材和风格后，直接进入比例确认。

### 路线 C：只使用选帧脚本

```bash
SKILL_DIR="$HOME/.codex/skills/bela-videoframe-art"
VIDEO="/path/to/video.mov"
WORK_DIR="/path/to/empty-work-dir"

python3 "$SKILL_DIR/scripts/probe_video.py" "$VIDEO" --output "$WORK_DIR/video-probe.json"
python3 "$SKILL_DIR/scripts/extract_candidates.py" "$VIDEO" --output-dir "$WORK_DIR/candidates" --count 12
python3 "$SKILL_DIR/scripts/build_contact_sheet.py" "$WORK_DIR/candidates/candidates.json" --output "$WORK_DIR/contact-sheet.jpg"
```

确认候选帧后，从 `candidates.json` 读取 `timestamp_seconds`，再提取原尺寸图片：

```bash
python3 "$SKILL_DIR/scripts/extract_exact_frame.py" "$VIDEO" --time 7.8 --output "$WORK_DIR/selected-frame.png"
```

`extract_candidates.py` 要求 `--output-dir` 为空目录，防止新旧候选图混在一起。

## 输出和状态

一次完整运行最多保留：

- `selected-frame.png`：已确认的原尺寸帧；
- `art-final.png`：当前已接受的最终图；
- `run.json`：来源、时间、风格、比例、识别锚点、生成方式和状态。

生成成功不等于验收通过，验收通过也不等于已发布。建议使用 `选帧已确认`、`图片已生成待验收`、`最终图已验收` 等明确状态。

[`examples/run.example.json`](examples/run.example.json) 是一份不含本机用户名和私人路径的公开示例。

## 隐私和发布边界

- 不要把用户原视频、真人脸、聊天界面、二维码、完整 URL、账号信息或客户资料提交到公开仓库。
- 本地 `run.json` 可以为了追溯性保留绝对路径；公开分享时必须替换成相对示例路径。
- 人脸、手、文字、商标和文化细节是高风险区，不承诺完美还原身份。
- `马蒂斯式剪纸色域` 是对剪纸机制的方向描述，不要求复刻具体作品。

## 目录结构

```text
.
├── README.md
├── examples/
│   ├── source-atlas.png
│   ├── result-atlas.png
│   └── run.example.json
└── bela-videoframe-art/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── scripts/
    └── references/
```

仓库教程和示例放在根目录；真正安装到 Codex 的 `bela-videoframe-art` 目录只保留运行所需内容。

## 本地验证

发布包已完成：

- Skill YAML 与目录命名校验；
- 所有 Markdown 相对链接检查；
- Python 脚本语法编译和命令入口检查；
- 10 秒、1080 × 1440、H.264 + AAC 视频的完整预处理链路；
- 6 张候选帧、联系表和 1080 × 1440 原尺寸精确选帧回读。

这些检查覆盖视频预处理。不同图片生成模型对参考图、人脸和风格的稳定性仍有差异，所以 Skill 保留人工验收门。

## 增加新风格

1. 在 `references/` 新增 `style-<id>.md`，保持 `North star / Best for / Subject fit / Preserve / Delete and transform / Composition contract / Color and material / Avoid / Quality gate` 结构。
2. 同步更新 `references/style-index.md`、`references/intake-guide.md` 和 `SKILL.md` 中的风格路由。
3. 使用同一选中帧做前后测试，确认它改变的是构图语法和材质，不只是换色或加纹理。
4. 更新 `references/quality-gates.md` 的风格区分检查，再重新运行本地验证。

## 已知边界

- 自动分数只过滤部分技术失败，不判断故事价值、表情、隐私或审美。
- 10 分钟以上的视频不做全片场景变化扫描，只保留时间覆盖选点。
- HDR 视频会被检测，但当前脚本不做自动色调映射；候选图可能偏灰或过曝。
- 自动重新构图时，小脸、手部、小字和完整商标仍可能失真。

## License

此发布包尚未添加开源协议。公开上传前，需要由仓库所有者决定代码 / Skill 文本和示例图的许可方式。
