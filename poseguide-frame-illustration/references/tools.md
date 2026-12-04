# 通用直接绘制工具

需要 Python 3.10+、Pillow、NumPy：`python -m pip install -r requirements.txt`。在仓库根目录运行安装命令；以下 `SKILL` 代表本技能目录。工具仅处理显式输入输出，不访问历史项目或私人照片路径。

## 绘制模块

将 `SKILL/scripts` 放在 Python 导入路径中，使用 `from draw_surface import Surface`，或者使用项目已有的直接绘制画布。

模块提供 `FRAME_COUNT`、`DURATION`（毫秒）或等长的 `durations` 列表，以及 `render(i)`，返回同尺寸的 Pillow RGBA 纯装饰帧。人物轮廓用独立绘制函数导出 PNG，并采用相同画布与坐标变换。

`Surface.path` 支持 M/L/C/Z；填充多个子路径不自动实现偶奇孔洞。孔隙用明确蒙版处理。半透明叠色先画独立图层再 `composite`。`finish(longedge=...)` 改变输出长边，轮廓也必须一致变换。`paint=True` 的固定纹理是基础工具，不代替艺术笔触。

## 命令

```sh
python SKILL/scripts/sequence_tools.py render artwork.py work/revision-01
python SKILL/scripts/sequence_tools.py review work/revision-01 photo.jpg work/review-01
python SKILL/scripts/sequence_tools.py export work/revision-01 delivery/decoration.webp --lossless
python SKILL/scripts/sequence_tools.py audit delivery/decoration.webp
python SKILL/scripts/check_layers.py delivery/decoration.webp delivery/contour.png
```

输出路径已存在时，渲染、检查页与导出命令拒绝覆盖；使用新的明确修订路径。`review` 生成全部帧的叠图联系表、代表帧的浅深底检查与差分数据，但不会播放动画；仍需另行实际播放并查看每页。

渲染快照只保存入口模块，另存自写依赖和必要数据才能复现。`check_layers.py` 检查解码、尺寸一致、透明背景和非空画面，不判断装饰是否误含轮廓、是否对齐照片或是否美观；这些必须实看。

该工具只实现 WebP 编码。若选择 GIF，应使用单独的 GIF 编码工具并完成透明边缘和时序复核。不规定统一帧数、帧率、时长、长边或文件体积。
