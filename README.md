# Geetest v4 Pure Python

这是一个用 Python 研究极验 v4 滑块验证流程的实验项目。代码包含 HTTP 客户端和图片匹配脚本，不启动浏览器。本仓库仅发布使用手册。下面的命令需在已有项目源码的本地目录中运行；图片匹配示例使用合成图片，无需访问验证服务。

## 环境准备

在包含 `requirements.txt` 的本地项目目录中打开终端。开发环境使用 Python 3.12，建议在独立的虚拟环境中安装依赖：

```bash
python -m pip install -r requirements.txt
```

## 本地图片匹配

准备两张自己制作的 PNG 图片：一张背景图，以及从背景中截取的不透明局部图。把它们保存为 `background.png` 和 `slice.png`，然后运行：

```bash
python solve_image.py background.png slice.png
```

脚本将结果作为一行 JSON 打印到终端。`target_x`、`target_y` 是匹配坐标，`confidence` 是图片匹配的置信度，`slice_width` 是局部图宽度。匹配结果只反映本地图片处理情况，不能证明服务端验证成功。

## 代码入口

| 文件 | 用途 |
| --- | --- |
| `main.py` | 实验主入口，包含挑战交互、图片处理和服务端结果处理。 |
| `solve_image.py` | 读取两张本地图片，输出匹配结果。 |
| `fetch_and_solve.py` | 下载两张指定的图片并进行匹配，生成 `latest-bg.png` 和 `latest-slice.png`。 |
| `requirements.txt` | Python 依赖清单。 |

## 运行产物与 Git 提交

| 文件 | 何时写入 |
| --- | --- |
| `pure-bg.png`、`pure-slice.png` | 主脚本下载完当前挑战的两张图片后覆盖。 |
| `pure-validate.json` | 仅在主脚本收到验证成功结果后覆盖，可能保留上一次运行的数据。 |
| `latest-bg.png`、`latest-slice.png` | 下载辅助脚本将图片写到指定输出目录，默认是运行命令时所在的目录。 |

提交前检查暂存内容。`pure-validate.json` 包含运行时验证凭据，不要将它或含有同类数据的日志提交到 Git。虚拟环境和临时下载图片也无需提交。需要分享示例时，使用自行制作的合成图片。
