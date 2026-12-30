<p align="center">
  <img src="docs/images/cover.jpg" width="100%" alt="Seedance Studio · 本地视频资料工作台。暮色中的灯塔照亮海面。">
</p>

<p align="center">
  <strong>在自己的视频资料里找到一句话、一张图，接着写出下一个镜头。</strong>
</p>

<p align="center">
  <a href="https://github.com/Aurora-Nox/seedance-studio/archive/refs/heads/main.zip"><strong>下载 ZIP</strong></a>　·　
  <a href="#start">快速上手</a>　·　
  <a href="#story">九秒分镜</a>　·　
  <a href="#library">接入资料库</a>　·　
  <a href="#skill">Codex 技能</a>
</p>

---

**Seedance Studio** 把 Markdown 转录、参考图和视频整理成可搜索的离线网页。你可以独立使用 Python 脚本，也可以在 Codex 里按来源和段号查资料、规划镜头。

| 转录检索 | 素材查找 | 离线导航 |
| :--- | :--- | :--- |
| 组合关键词，定位到章节和原报告 | 按目录和文件名找图、视频与音频 | 在浏览器中筛选分类、阅读转录、查看原图 |

这是社区制作的资料整理工具。它只用 Python 标准库，无需 API 密钥。请自备转录和素材，工具不下载教程、不转录音频，也不调用视频生成服务。

<a id="start"></a>

## 一分钟上手

[下载并解压仓库](https://github.com/Aurora-Nox/seedance-studio/archive/refs/heads/main.zip)，在包含 `README.md` 的目录打开终端。建议使用 Python 3.10 或更高版本。系统使用 `python3` 时，替换命令开头的 `python` 即可。

```sh
python -X utf8 seedance-studio/scripts/library.py --root demo --build
```

用浏览器打开生成的 **`demo/00-制作导航.html`**，搜索 **视线**，点击「阅读转录」。你会看到[灯塔练习](demo/seedance/镜头练习/灯塔.md)的第一段。

> 先让看守员看向画面右边，再切到窗外的海面。窗框的位置能帮助观众确定方向。

<details>
<summary><strong>更喜欢命令行？直接查一段转录</strong></summary>

```sh
python -X utf8 seedance-studio/scripts/library.py --root demo 视线 镜头
python -X utf8 seedance-studio/scripts/library.py --root demo 灯塔 --part 2
```

第一条找同时包含两个词的报告，第二条读取灯塔练习的第 2 段。命令行每次读取当前文件。离线页面需要重新运行 `--build` 才会更新。

</details>

<a id="story"></a>

## 九秒分镜 · 灯塔看守员

![三格分镜示意。前三秒提灯，中间三秒走向窗前，最后三秒把灯放上窗台。](docs/images/sequence.jpg)

**镜头怎么接？** 看守员从左向右走。第二镜结束时，灯还在手中。第三镜从灯底接触窗台开始，手指随后松开。这样，观众只会看到一次完整的落灯动作。

[查看分镜脚本、参考图分工与续接检查清单 →](seedance-studio/references/workflow.md)

<a id="library"></a>

## 接入自己的资料库

把命令里的 `demo` 换成专用资料夹的路径。转录统一放在 `seedance/` 下，其他素材按自己的习惯归类。

```text
资料库/
├── seedance/
│   ├── 构图/灯塔.md
│   └── 剪辑/动作衔接.md
├── 参考图/灯塔外景.png
└── 镜头/远景.mp4
```

<details>
<summary><strong>转录格式 · 展开复制 Markdown 模板</strong></summary>

```markdown
- **标题**：灯塔练习

## 音频转录文字

### 第一镜
看守员提起桌上的灯。

### 第二镜
他向窗户走去。

## 备注
这部分不会进入转录索引。
```

使用 UTF-8 编码。`## 音频转录文字` 标记正文开始，下一个二级标题标记结束。三级标题划分章节。请把评论和弹幕放在正文以外。

标题和 BV 号均可省略。同一 BV 号的多份报告会合并为一个条目，保留最长转录和全部来源路径。没有 BV 号时按相对路径区分。

</details>

<details>
<summary><strong>检索命令 · 关键词、分类、分段与素材类型</strong></summary>

将下表参数接在 `python -X utf8 seedance-studio/scripts/library.py --root "资料库"` 后面。

| 目标 | 参数 |
| :--- | :--- |
| 找同时包含两个词的报告 | `构图 视线 --limit 5` |
| 读取第 2 段前 300 字 | `灯塔 --part 2 --offset 0 --length 300` |
| 只看构图分类 | `灯塔 --group 构图` |
| 按相对路径查素材 | `--assets 灯塔 --limit 10` |
| 生成或刷新导航页 | `--build` |

素材搜索支持 PNG、JPG、JPEG、WebP、MP4、MOV、WAV、MP3、TXT 和 DOCX。检索依据是文件路径，文件内容不会进入素材搜索。

</details>

<a id="skill"></a>

## 在 Codex 里使用

将仓库里的 [`seedance-studio/` 子目录](seedance-studio/) 复制到个人技能目录，确认文件位置为 `~/.codex/skills/seedance-studio/SKILL.md`。已有同名技能时先检查差异。在新会话中指定资料夹，然后试试这条指令。

> 用 $seedance-studio 查找“视线”和“动作”相关的转录，附上来源和段号。再为灯塔看守员写一份九秒分镜，标清人物方位、道具和镜头接点。

> [!IMPORTANT]
> **请勿公开生成的导航页或私人资料库。** 导航页包含转录和相对路径。本地脚本不对外发送内容。使用联网助手时，被引用的片段可能进入对话。只处理你有权使用的资料。

<details>
<summary><strong>运行项目测试</strong></summary>

```sh
python -X utf8 -m unittest discover -s tests -v
```

覆盖中文检索、素材匹配、重复报告合并、转录范围、离线生成及同名文件保护。

</details>

---

<p align="center">
  <a href="demo/seedance/镜头练习/灯塔.md">示例转录</a>　·　
  <a href="seedance-studio/SKILL.md">技能说明</a>　·　
  <a href="https://github.com/Aurora-Nox/seedance-studio/issues">反馈问题</a>
</p>
