# 《原住址》

华晨宇《温暖的房子》动画 MV · 1920 × 1080 · 24 fps · 8,198 帧

玛丽亚姆知道自己今晚睡在哪儿，却不知道该把哪一行写进住址栏。

故事根据《原住址》分镜 V2 改编，以以色列在加沙的军事行动为背景。玛丽亚姆、萨尔玛、家人和两行地址都是为本片设计的虚构情节。片中没有指认具体袭击、军机型号或现实受害者。歌曲由华晨宇作曲、演唱，吕易秋作词，详见[歌曲发行页](https://www.youtube.com/watch?v=fLizhmEwO5w)。

[华晨宇谈这首歌的儿童视角](https://www.sina.cn/news/detail/5331784340607778.html)，以及[听众对枕头与父母手臂的联想](https://www.douyin.com/video/7545144285210168610)，给了动画两处动作的灵感。小狗会迎着女孩跑来，军车却让整队人绕行。后来她枕着卷起的外套，伸手拉住了妈妈的袖子。加沙这条叙事线来自本片的创作选择。

## 镜头索引

| 音乐位置 | 动作与对应关系 | 代码 |
| --- | --- | --- |
| 00:00 | 在住址上改楼层，推开窗，推远滚烫的牛奶 | movie.py 中的 act1 |
| 00:49 | 分面包，收证件，铅笔落进缺口 | act2.py |
| 01:38 | 关窗，拖走床垫，躲进走廊 | act3.py |
| 02:27 | 撤离，钥匙对着门帘，取水队伍绕行 | act4.py |
| 03:01 | 萨尔玛仰头，飞鸟和军机先后掠过 | act4.py |
| 03:17 | 短暂暗场，抓住同伴，母女隔帘相认 | act5.py |
| 03:52 | 回到同一机位，楼梯仍在，窗已消失 | act6.py |
| 04:31 | 共用铅笔，桌缝唤起床头的记忆 | act7.py 中的 school 和 pause |
| 05:17 | 写下两行住址，手指拉住袖口，纸页淡黑 | act7.py 中的 lastpage |

## 工程

所有人物、道具、阴影、建筑、织物和碎石均由程序绘制。Cairo 负责造型、逐帧运动和构图，ModernGL 运行 oil.glsl，依照局部明暗边缘控制笔触方向，叠加织纹和颜料颗粒。音轨起音强度和能量曲线存放在 beat.npy。FFmpeg 完成视频编码及音频复用。制作过程没有调用图像生成接口。

工程使用 Windows、Python 3.14、带有 ffprobe 和 h264_nvenc 的 FFmpeg、可用的 OpenGL 3.3 环境与 NVIDIA 显卡。字形来自系统字体目录里的 Amiri-Regular.ttf、STKAITI.TTF、simsun.ttc。阿拉伯文排版使用支持 libraqm 的 Pillow。

将 film 文件夹放在原始 MP3 旁边，保留文件名「华晨宇 - 温暖的房子.mp3」。在上一级文件夹打开 PowerShell 运行下列命令。完整渲染会覆盖工作目录内同名的分段和 1080p 成片。

```powershell
python -m pip install --target work/libs -r film/requirements.txt
python film/build.py
```

完整渲染会生成 work/parts 下的分段与 outputs 下的 MP4。运行 `python film/mobile.py` 还可导出 720p 轻量版。需要手动抽查关键帧时，以下命令按秒数生成测试画面。

```powershell
New-Item -ItemType Directory -Force work/test
python film/movie.py test 1280 16 101 192.7 229 246 323 338
```

如需重新计算音乐曲线，使用 `python film/build.py --analysis` 重新分析并渲染。已有所有分段时，可以用 `python film/build.py --mux` 仅合成。只修改了局部画面时，`python film/build.py --part 07c` 可重绘末段并重新合成。分段命名和时间边界见 build.py。

压缩包只含工程源文件和已分析的节拍数据。音乐、字体、渲染缓存和成片单独存放。
