# Seedance Studio · 本地视频资料工作台

把自己的 Markdown 转录、参考图和视频放在一个目录里，用关键词找到具体段落，再把镜头整理成分镜与续接清单。可以从命令行独立运行，也可以作为 Codex 技能使用。

**纯 Python 标准库 · 离线 HTML 导航 · 中文检索 · 无需 API 密钥**

这是社区制作的资料整理工具。它不调用视频生成服务，不下载教程，也不会自动转录音视频。示例是原创的灯塔练习。

## 一分钟试用

下载仓库并解压，在仓库根目录运行下面的命令。建议 Python 3.10 或更高版本。若系统使用 `python3`，相应替换 `python`。

```sh
python -X utf8 seedance-studio/scripts/library.py --root demo 视线 镜头
python -X utf8 seedance-studio/scripts/library.py --root demo 灯塔 --part 2
python -X utf8 seedance-studio/scripts/library.py --root demo --build
```

打开 `demo/00-制作导航.html`，输入“视线”，点击「阅读转录」查看章节。修改资料后重新运行最后一条命令。命令行搜索始终读取当前文件。

## 添加资料

将 `demo` 换成专用资料夹的路径。只把你愿意索引的文件放在其中。目录可以这样组织。

```text
资料库/
├── seedance/
│   ├── 构图/
│   │   └── 灯塔.md
│   └── 剪辑/
│       └── 动作衔接.md
├── 参考图/
│   └── 灯塔外景.png
└── 镜头/
    └── 远景.mp4
```

转录放在 `seedance/` 下，采用 UTF-8 Markdown。参见[示例报告](demo/seedance/镜头练习/灯塔.md)。用 `## 音频转录文字` 标明正文开始，下一处二级标题结束正文，三级标题划分章节。请将评论和弹幕放在正文以外。标题和 BV 号均可省略。同一 BV 号的多份报告保留最长转录和各份来源路径。未提供 BV 号时，按报告相对路径区分。

| 想做什么 | 命令参数示例 |
|---|---|
| 查同一份报告里同时出现的两个词 | `构图 视线 --limit 5` |
| 查看第 2 段，从第 0 个字符起读取 300 字 | `灯塔 --part 2 --offset 0 --length 300` |
| 只看一个分类 | `灯塔 --group 构图` |
| 按相对路径查素材 | `--assets 灯塔 --limit 10` |
| 生成或刷新单页导航 | `--build` |

把上表参数接在 `python -X utf8 seedance-studio/scripts/library.py --root "资料库"` 后面。素材搜索支持 PNG、JPG、JPEG、WebP、MP4、MOV、WAV、MP3、TXT 和 DOCX，仅检索文件路径。报告中的文字视作参考资料。

## 作为 Codex 技能使用

复制仓库里的 `seedance-studio/` 子目录到个人技能目录，例如 `~/.codex/skills/seedance-studio/`。确认 `SKILL.md` 在该目录第一层。如果已存在同名技能，先检查差异。新会话里可以这样提问。

> 用 $seedance-studio 在我指定的资料库里查“视线”和“动作”，附来源与段号，再为灯塔看守员写一份九秒分镜。

也可以直接使用[分镜和续接练习](seedance-studio/references/workflow.md)。

## 隐私与验证

离线页面会嵌入转录和相对路径，并链接到本地素材。**不要上传生成页或私人资料库。** 本地 Python 脚本不向外发送内容。使用联网助手时，被引用的片段可能进入对话。请仅处理有权使用的资料。

运行 `python -X utf8 -m unittest discover -s tests -v` 验证检索、重复报告合并、转录范围、离线生成和同名文件保护。
