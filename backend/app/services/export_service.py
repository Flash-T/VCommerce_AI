from app.models import Task


def build_markdown(task: Task, analysis: dict, image_plan: dict, video_scripts: list[dict], compliance: dict) -> str:
    lines = [
        "# VCommerce AI 素材方案",
        "",
        "## 一、产品信息",
        f"- 产品名称：{task.product_name}",
        f"- 产品卖点：{task.selling_points}",
        f"- 价格区间：{task.price_range or '未填写'}",
        f"- 目标人群：{task.target_audience or '未填写'}",
        f"- 使用场景：{task.usage_scene or '未填写'}",
        f"- 素材风格：{task.style or '未填写'}",
        "",
        "## 二、产品分析",
        f"### 1. 产品定位\n{analysis['positioning']}",
        "",
        "### 2. 核心卖点",
        *[f"- {item}" for item in analysis["coreSellingPoints"]],
        "",
        "### 3. 目标人群",
        *[f"- {item}" for item in analysis["targetAudience"]],
        "",
        "### 4. 用户痛点",
        *[f"- {item}" for item in analysis["painPoints"]],
        "",
        f"### 5. 内容方向\n{analysis['contentDirection']}",
        "",
        "## 三、主图和 8 张副图方案",
    ]

    for image in image_plan["images"]:
        lines.extend(
            [
                "",
                f"### 图 {image['imageIndex']}：{image['imageType']}",
                f"- 主标题：{image['mainTitle']}",
                f"- 副标题：{image['subTitle']}",
                f"- 画面描述：{image['visualDescription']}",
                f"- 卖点标签：{'、'.join(image['sellingPoints'])}",
                f"- 排版建议：{image['layoutSuggestion']}",
                f"- 图片文案：{image['copywriting']}",
                f"- 注意事项：{image['notes']}",
            ]
        )

    lines.extend(["", "## 四、视频号带货脚本"])
    for index, script in enumerate(video_scripts, start=1):
        lines.extend(
            [
                "",
                f"### 脚本 {index}：{script['scriptType']}",
                f"- 标题：{script['scriptTitle']}",
                f"- 建议时长：{script['duration']}",
                "",
                f"#### 前 3 秒钩子\n{script['hook']}",
                "",
                "#### 分镜脚本",
                "| 时间 | 画面 | 口播 | 字幕 |",
                "|---|---|---|---|",
            ]
        )
        for scene in script["sceneList"]:
            lines.append(f"| {scene['time']} | {scene['visual']} | {scene['voiceover']} | {scene['subtitle']} |")
        lines.extend(
            [
                "",
                f"#### 结尾转化话术\n{script['endingCTA']}",
                "",
                f"#### 剪辑建议\n{script['editingSuggestion']}",
                "",
                f"#### BGM 建议\n{script['bgmSuggestion']}",
            ]
        )

    lines.extend(
        [
            "",
            "## 五、合规检查",
            f"- 风险等级：{compliance['riskLevel']}",
            f"- 风险词：{'、'.join(compliance['riskWords']) if compliance['riskWords'] else '暂无'}",
            f"- 风险原因：{'；'.join(compliance['riskReasons'])}",
            f"- 修改建议：{'；'.join(compliance['suggestions'])}",
            f"- 安全表达：{compliance['safeExpression']}",
        ]
    )
    return "\n".join(lines) + "\n"
