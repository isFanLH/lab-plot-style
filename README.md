# lab-plot-style

课题组统一的科研数据图规范，做成 AI 可以直接调用的 skill，支持 Python 和 Origin。

![示例](example.png)

（示例为演示数据）

## 使用

装好 skill 后，把数据发给 AI，说：

> 按课题组规范画图，横轴是第 1 列“时间 (s)”，纵轴是第 2 列“频率 (Hz)”，单栏图。

不用 AI 也可以：把 `skills/lab-plot-style/scripts/lab_style.py` 复制到自己的代码旁边，参考 `example.py`。需要 matplotlib 3.6 以上。

## 修改规范

| 要改什么 | 改哪里 |
|---|---|
| 字号、线宽、颜色 | `scripts/lab_style.py`，并同步 `SKILL.md` 和 `references/origin.md` |
| 画图要求 | `SKILL.md` |
| Origin 步骤 | `references/origin.md` |

以上路径都在 `skills/lab-plot-style/` 下。
