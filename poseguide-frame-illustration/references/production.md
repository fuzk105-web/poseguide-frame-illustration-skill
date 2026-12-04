# 协同、清单与清理

## 并行创作

只有当前任务允许时才使用子智能体。分配互不重叠的照片编号和独立目录；参考学习、统一审美把关不能只凭子智能体的完成声明代替。主任务负责最终整体检查。

新设计前读取所有任务的最新登记；只写自己的登记，原子替换避免半份 JSON。登记后再次读取其他任务，发现碰撞修改新设计，不覆盖别人的图案或成品。

每条登记至少包括：photoId、构图、独占完整图案、interactionFamily、cause、contact、reaction、followThrough、recovery、参考编号、当前修订与状态。相似互动手法最多三张的规则按全项目计数，包括已有作品；仅更名或更换 interactionFamily 字符串不改变语义重复。

共享登记不可用时记录离线状态，合并前再检查全局重复。不声称离线工作已经保证全局不重复。

## 交付结构

每张默认一套，保留原编号。示意：

```text
delivery/
  photo-id/
    decoration.webp
    contour.png
  manifest.json
```

不强制上面的英文文件名。清单记录相对路径、照片编号、画布尺寸、动画时长、源曝光数、解码帧数、文件大小、版本与真实验证状态；需要时记录校验和。示意条目：

```json
{
  "photoId": "sample-001",
  "decoration": "sample-001/decoration.webp",
  "contour": "sample-001/contour.png",
  "canvas": [768, 1024],
  "verification": {
    "allFramesViewed": false,
    "loopViewed": false,
    "phoneSizeViewed": false,
    "layersViewed": false,
    "deviceValidated": false,
    "userAccepted": false
  }
}
```

尺寸只是示例，不是验收阈值。照片与参考只在用户要求交接资料时另行打包；普通成品包不重复附带。

## 减少磁盘浪费

优先保留当前修订、源模块、所有自写依赖、时间表、必要审查记录与最终成品。不要每次渲染都复制一份原图，不把多套编码试验留进交付目录。

用户授权清理后，可删除明确废弃且可再生的帧、浏览器临时配置、重复检查截图、压缩试验和打包 staging。先确认成品可解码、分层文件存在、源模块及依赖可用。路径必须解析到当前任务根目录以内；跳过链接和重解析点，不删除共享输入、其他任务目录或通用浏览器配置。

清理不需要额外制造庞大的全盘清单或重复备份。只核对明确目标，报告实际删除情况和大致释放空间；不把磁盘整体变化精确归因于本任务，因为其他进程也可能写盘。
