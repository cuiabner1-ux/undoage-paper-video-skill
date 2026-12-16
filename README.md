# UndoAge Paper Video Skill · 营养工厂论文解读

独立的论文解读视频制作规范，与莓姨人物混剪 Skill 分开维护。

## 使用方法
将本仓库作为独立 Skill 目录，或让支持 Skill 的 AI 阅读 [SKILL.md](SKILL.md)；先读取主规范，再按任务查看对应参考文件。

- [SKILL.md](SKILL.md)：论文核查、口播、动画、字幕、合成与交付主流程。
- [视觉及质检规范](references/PAPER_VIDEO_STYLE.md)：从历次审片沉淀的画面、精确图表、卡片、产品及认证硬约束。
- [素材筛选规范](references/asset-criteria.md)：语义、素材权利、镜头选择。
- [分镜示例](examples/omega3-timeline.tsv)：历史示例，不是固定模板。
- `scripts/check_srt.py`：单行字幕格式与时间检查。
- `scripts/voice_demo.py`：离线试音和时长测试，不是正式配音。

```sh
python scripts/check_srt.py subtitles.srt --duration 84
python scripts/voice_demo.py subtitles.srt timing-demo.wav --duration 84
```

第二项依赖 eSpeak 和 FFmpeg。正式制作还需要实际论文、经授权的素材、品牌原图、配音与视频渲染工具。此仓库不包含原始音视频、产品图、品牌标志、报告、个人数据、密钥或账户资料；任何真实项目素材应另行安全管理。

## 版本
v3.2 · 2026-12-16：独立仓库初始化；继承视觉审片规则，新增三构型同源数据柱状图、英文论文出处层级、局部补录完整性与全片回归检查。

不将论文结论自动推广至品牌产品；商业发布前独立复核数据与素材权利。
