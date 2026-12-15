<p align="center">
  <strong>简体中文</strong> · <a href="./README.en.md">English</a>
</p>

<!-- bela-skills-migration -->
> **最新维护入口**：本 Skill 已收录至 [Bela Skills](https://github.com/belalee-ai/bela-skills) 统一维护，推荐使用 `npx skills add belalee-ai/bela-skills --skill bela-videoframe-art` 一键安装。
>
> 合集直达目录：[`skills/bela-videoframe-art`](https://github.com/belalee-ai/bela-skills/tree/main/skills/bela-videoframe-art)。本独立仓库保留完整示例图、旧版安装器与提交历史。

# Bela VideoFrame Art · 视频帧艺术化

把视频里的一帧，或一张现成图片，转成**可追溯原帧、经人工确认风格**的编辑部级艺术图。

支持 **Claude Code、Codex、Cursor、Antigravity、Gemini CLI** 等主流支持 Skill 的 Agent。视频探测、智能抽帧、风格推荐与提示词整理可在本地直接运行；最终出图需要当前 Agent 具备「读取本地参考图并编辑」的能力。

## 先看懂它怎么工作

```mermaid
flowchart LR
    A["上传视频或图片"] --> B["AI 检查素材"]
    B --> C["视频生成候选帧"]
    C --> D["你确认帧和风格"]
    B --> D
    D --> E["确认图片比例"]
    E --> F{"当前环境能编辑参考图吗？"}
    F -->|能| G["生成并人工验收"]
    F -->|不能| H["交付选中帧和完整提示词"]
```

它不会默默替你选帧，也不会在缺少生图工具时假装已经生成。

## 快速安装

### 方式一：Skills CLI 一键安装（推荐）

```bash
npx skills add belalee-ai/bela-skills --skill bela-videoframe-art
```

### 方式二：一句话让 AI 助手帮你安装
把下面这段发给支持终端的 AI 助手（Claude Code、Codex、Cursor、Antigravity、Gemini CLI 等）：

```text
请从 https://github.com/belalee-ai/bela-skills 安装 bela-videoframe-art Skill 到当前项目
（优先运行 npx skills add belalee-ai/bela-skills --skill bela-videoframe-art），
装好后帮我运行 scripts/check_environment.py 检查 Python、FFmpeg 和 Pillow 是否就绪。
```

<details>
<summary><strong>方式三：使用本独立仓库自带的 Python 安装脚本（离线 / 手动备用）</strong></summary>

下面这条命令默认同时安装到 Codex 和 Claude Code：

```bash
git clone https://github.com/belalee-ai/bela-videoframe-art.git
cd bela-videoframe-art
python3 install.py --target both
```

Windows 把最后一行改成：

```powershell
py install.py --target both
```

这段命令只做一件事：把仓库里的 Skill 文件夹复制到两个工具会读取的位置。

```mermaid
flowchart TD
    A["运行 install.py"] --> B{"选择安装目标"}
    B -->|Codex| C["~/.codex/skills/bela-videoframe-art"]
    B -->|Claude Code| D["~/.claude/skills/bela-videoframe-art"]
    B -->|both| C
    B -->|both| D
    C --> E["重新打开工具"]
    D --> E
```

只装一个工具：

```bash
# 只装 Codex
python3 install.py --target codex

# 只装 Claude Code
python3 install.py --target claude
```

更新已经装过的版本：

```bash
python3 install.py --target both --replace
```

加上 `--replace` 后，旧版本会先改名备份，不会直接删除。

### 安装位置一眼看懂

| 使用方式 | Skill 放在哪里 | 适合谁 |
| --- | --- | --- |
| Codex 个人使用 | `~/.codex/skills/bela-videoframe-art` | 自己电脑上的 Codex |
| Claude Code 个人使用 | `~/.claude/skills/bela-videoframe-art` | 自己电脑上的所有 Claude Code 项目 |
| Claude Code 项目内使用 | `项目目录/.claude/skills/bela-videoframe-art` | 只想给某个项目或团队使用 |

把 Skill 装进某个 Claude Code 项目：

```bash
python3 install.py --target claude --claude-project /path/to/your-project
```

想先看看会装到哪里，不复制文件：

```bash
python3 install.py --target both --dry-run
```

</details>

## 装好后怎么说

在 Codex 中输入：

```text
用 $bela-videoframe-art，14 + 视频
```

在 Claude Code 中输入：

```text
/bela-videoframe-art 14 + 视频
```

`14` 的意思是“我不清楚选哪种风格，让 AI 看完素材后推荐”。你也可以直接说：

```text
05 + 视频
07 + 图片
```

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

## Codex 和 Claude 的支持范围

| 能力 | Codex | Claude Code |
| --- | --- | --- |
| 读取 `SKILL.md` | 支持 | 支持 |
| 检查视频、抽帧、做联系表 | 支持 | 支持 |
| 分析画面并推荐风格 | 支持 | 支持 |
| 整理参考图生图提示词 | 支持 | 支持 |
| 直接生成最终艺术图 | 当前环境有本地参考图编辑工具时支持 | 配置了支持本地参考图的 MCP、插件或 API 时支持 |

Claude Code 使用的是同一个 `SKILL.md` 和同一套脚本。目录里的 `agents/openai.yaml` 只给 Codex 提供展示信息；Claude Code 不需要它，Skill 主流程仍由 `SKILL.md` 驱动。

如果 Claude Code 没有可用的参考图编辑工具，Skill 会停在这一步：

- 已选好的原尺寸帧；
- 已确认的艺术风格和比例；
- 可复制到其他生图工具的完整提示词；
- 状态写为 `图片生成工具待配置`。

这表示前期准备完成，不表示最终图片已经生成。

Claude Code 的 Skill 路径和调用方式可查看 [Anthropic 官方 Skills 文档](https://code.claude.com/docs/en/slash-commands)。

## 还需要哪些软件

- Python 3.9 或更高版本；
- FFmpeg，并且命令行能找到 `ffmpeg` 和 `ffprobe`；
- Pillow 9.0 或更高版本；
- 如需直接生图，还要有支持本地参考图编辑的工具。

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

检查视频选帧环境：

```bash
# Codex
python3 ~/.codex/skills/bela-videoframe-art/scripts/check_environment.py

# Claude Code
python3 ~/.claude/skills/bela-videoframe-art/scripts/check_environment.py
```

看到 `"ok": true` 表示视频选帧依赖已经齐全。这个结果不代表当前 AI 工具一定能编辑参考图。

当前完整实测环境为 macOS、Python 3.11、FFmpeg 8.1、Pillow 12.2。Windows 和 Linux 的完整生图链路尚未验证，欢迎提交可复现的 issue。

## 一次完整使用流程

### 路线 A：让 AI 推荐风格

1. 输入 `14 + 视频`，再上传视频或提供本地路径。
2. Skill 检查视频并生成带编号、时间码的候选帧联系表。
3. AI 最多推荐 3 组“帧 + 风格”，并说明构图改动和风险。
4. 你回复类似 `选 07，让 AI 帮我选风格`。
5. 生成前确认图片比例；暂时不选时默认 `1:1`，不会照搬视频比例。
6. 生成后检查人脸、手、文字、标志、动作和识别锚点，再决定是否验收。

### 路线 B：先选风格

1. 输入 `05 + 视频`，或 `07 + 图片`。
2. Skill 记住这个选择，再检查素材是否合适。
3. 如果适配较弱，它会说明画面冲突，但不会自己换风格。
4. 视频模式回复类似 `选 03，沿用风格 05`；图片模式确认素材后进入比例确认。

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

`extract_candidates.py` 要求 `--output-dir` 是空目录，避免新旧候选图混在一起。

## 输出和状态

一次完整运行最多保留：

- `selected-frame.png`：已经确认的原尺寸帧；
- `art-final.png`：当前已经接受的最终图；
- `run.json`：来源、时间、风格、比例、识别锚点、生图方式和状态。

生成成功不等于验收通过，验收通过也不等于已经发布。建议使用 `选帧已确认`、`图片生成工具待配置`、`图片已生成待验收`、`最终图已验收` 等明确状态。

[`examples/run.example.json`](examples/run.example.json) 是一份不含本机用户名和私人路径的公开示例。

## 隐私和公开分享

- 不要把用户原视频、真人脸、聊天界面、二维码、完整 URL、账号信息或客户资料提交到公开仓库。
- 本地 `run.json` 可以保留绝对路径；公开分享时要替换成相对示例路径。
- 人脸、手、文字、商标和文化细节属于高风险区，不承诺完美还原身份。
- `马蒂斯式剪纸色域` 是对剪纸机制的方向描述，不要求复刻具体作品。

## 目录结构

```text
.
├── README.md                 # 你正在看的教程
├── install.py               # Codex / Claude Code 安装器
├── examples/                # 公开示例图和 run.json
└── bela-videoframe-art/     # 真正被安装的 Skill
    ├── SKILL.md
    ├── agents/openai.yaml   # Codex 展示信息
    ├── scripts/
    └── references/
```

仓库教程和示例放在根目录；安装器只复制运行所需的 `bela-videoframe-art` 目录。

## 本地验证

发布包已完成：

- Skill YAML 与目录命名校验；
- 所有 Markdown 相对链接检查；
- Python 脚本语法编译和命令入口检查；
- 10 秒、1080 × 1440、H.264 + AAC 视频的完整预处理链路；
- 6 张候选帧、联系表和 1080 × 1440 原尺寸精确选帧回读。

这些检查覆盖视频预处理。不同图片生成模型对参考图、人脸和风格的稳定性仍有差异，所以 Skill 保留人工验收门。

## 增加新风格

1. 在 `references/` 新增 `style-<id>.md`，保持现有风格文件结构。
2. 同步更新 `references/style-index.md`、`references/intake-guide.md` 和 `SKILL.md` 的风格路由。
3. 使用同一选中帧做前后测试，确认改变的是构图语法和材质，不只是换色或加纹理。
4. 更新 `references/quality-gates.md` 的风格区分检查，再重新运行本地验证。

## 已知边界

- 自动分数只过滤部分技术失败，不判断故事价值、表情、隐私或审美。
- 10 分钟以上的视频不做全片场景变化扫描，只保留时间覆盖选点。
- HDR 视频会被检测，但当前脚本不做自动色调映射；候选图可能偏灰或过曝。
- 自动重新构图时，小脸、手部、小字和完整商标仍可能失真。

## 更新记录

- **2026-12-14**：新增英文版 [README.en.md](./README.en.md) 与顶部语言切换，升级为 `npx skills add` 与 AI 一句话安装首选，修复指向 `bela-skills/skills/bela-videoframe-art` 的合集入口。
- **2026-11-10**：接入 [Bela Skills](https://github.com/belalee-ai/bela-skills) 统一合集分发。
- **2026-08-18**：新增可视安装脚本与 Claude Code / Codex 双端支持及 13 种艺术风格图谱。

## License

此发布包尚未添加开源协议。仓库可以公开查看，但如果希望别人可以明确地复制、修改和再发布，需要由仓库所有者选择并添加许可协议。
