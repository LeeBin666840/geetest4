# 离线图片匹配工具

在一张本地图片中查找另一张图片的精确裁剪位置。工具只读取本地文件，不联网，也不提交验证码。仓库包含 [Python 脚本](solve_image.py) 和[依赖清单](requirements.txt)。

## 安装与运行

在仓库目录中打开终端，建议用 Python 3.12 和独立虚拟环境：

```bash
python -m pip install -r requirements.txt
```

用自己制作的背景图 `background.png`，裁出一块不透明的区域另存为 `crop.png`。不要缩放裁剪图，也不要以有损格式重新保存。运行：

```bash
python solve_image.py background.png crop.png
```

匹配成功会打印 `{"found": true, "x": 12, "y": 8}` 这样的 JSON，坐标以背景图左上角为原点，单位是像素。若出现多处相同区域，返回从上到下、从左到右的第一处。

找不到匹配时，打印 `{"found": false}` 并以状态码 `1` 退出。图片无法读取或裁剪图含透明像素时，以状态码 `2` 退出并显示错误。脚本不会写入图片或生成运行凭据。
