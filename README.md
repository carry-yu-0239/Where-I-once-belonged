# 原住址 · Where I Once Belonged

《原住址》是配合华晨宇《温暖的房子》创作的动画 MV。影片以虚构女孩玛丽亚姆的两行住址，讲述加沙平民在战争中失去家园的经历。全部画面由程序绘制，通过 Cairo 和 GLSL 呈现手绘线条与油画质感。

| 版本 | 说明 |
| --- | --- |
| 原版 | [工程与构建说明](film/README.md) |
| 精修版 | [工程与构建说明](V2/film/README.md)，调整了写字、牵手、拿钥匙、人物表情及镜头衔接 |

[分镜脚本](《原住址》-《温暖的房子》MV分镜脚本V2.md)

## 渲染

工程在 Windows 上使用 Python 3.14、OpenGL 3.3、支持 NVENC 的 FFmpeg 和项目说明中列出的字体。将自备音轨命名为 `华晨宇 - 温暖的房子.mp3`，放在所选版本的 `film/` 旁。渲染精修版时，从仓库根目录运行以下命令。

```powershell
Set-Location V2
python -m pip install --target work/libs -r film/requirements.txt
python film/build.py
```

成片保存在对应版本的 `outputs/`。仓库收录渲染源码、分镜和已分析的节拍数据。原曲、成片和渲染缓存存放在本地。
