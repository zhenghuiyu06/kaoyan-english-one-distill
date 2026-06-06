# 考研英语一真题蒸馏 Skill

这是一个 Codex skill，用于基于考研英语一历年真题趋势生成仿真训练、答后解析、错因诊断、作文批改和冲刺计划。

## 能做什么

- 生成考研英语一阅读、完形、新题型、翻译、大小作文仿真训练
- 默认先让用户作答，再给答案和详细解析
- 标注错因类型，输出薄弱点和下一轮训练建议
- 批改作文，提供高分改写、表达替换和个性化模板

## 安装

把本目录复制到 Codex skills 目录：

```bash
cp -R kaoyan-english-one-distill ~/.codex/skills/
```

重启 Codex 后即可触发使用。

## 示例提示词

```text
用考研英语一蒸馏 skill 给我生成一篇阅读专项训练，先不要给答案。
```

```text
我做完了，帮我分析错因，并给下一轮训练建议。
```

## 本地真题资料

如果你有历年真题 PDF，可以用脚本检查文本可提取性：

```bash
python3 scripts/extract_exam_text.py ~/Documents/exam-papers/english-one --start-year 2010 --end-year 2025
```

扫描版 PDF 可能需要 OCR 后再做更细的蒸馏。
