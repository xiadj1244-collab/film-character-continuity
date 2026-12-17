# 影视人物连续性 · 0.1.0
[English](README.md) · [验收方法](tests/visual.md)

换装只借衣服，不借模特的脸。给同一个角色分别出全身和头肩提示词，一张出错只返修那一张。适用于已有母版的虚构影视角色，无需购买接口。它不会独立修图、检测人脸或保证生成结果一致。

## 不写代码也能试
将仓库里 skills 下的 film-character-continuity 文件夹完整复制到项目的 .agents/skills/ 下，重新打开项目。也可让助手直接读取 [入口](skills/film-character-continuity/SKILL.md) 和相邻参考文件。试说：

> 用 $film-character-continuity。图1锁脸和头发，图2到4只取墨绿围裙，图5只取身材。分别写9:16全身与3:4头肩两条提示词，先不出图。

后续可以说：“3:4 已通过，只修 9:16 变窄的下颌，保持肤色与亮度。” 实际生成需要另有可用的图片工具；没有图时只能按描述拟稿。

## 批量出单
从仓库根目录运行，Python 3.9+，无第三方依赖：

    python3 skills/film-character-continuity/scripts/brief.py examples/dual.json
    python3 -B -m unittest discover -s tests -v

复制 [双画幅示例](examples/dual.json) 后替换虚构设定；[字段说明及纠偏](skills/film-character-continuity/references/controls.md)。工具只校验分工与字段，不分析图像和自然语言冲突。私有素材放在仓库之外。提交问题时请使用虚构文字复现，不附未授权素材。

## 许可证

本项目代码和文档采用 [MIT 许可证](LICENSE)。上游资料仍适用各自的许可证。
