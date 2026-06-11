from app.models import Task


IMAGE_TYPES = [
    "主图",
    "痛点图",
    "使用场景图",
    "卖点图",
    "细节图",
    "对比图",
    "人群图",
    "规格图",
    "总结图",
]


class MockAIClient:
    def generate_product_analysis(self, task: Task) -> dict:
        points = split_text(task.selling_points) or ["使用方便", "适配多场景", "提升收纳效率", "日常使用省心"]
        audience = split_text(task.target_audience) or ["经常做饭的家庭用户", "租房人群", "小户型家庭", "注重整洁的用户"]
        scenes = task.usage_scene or "厨房、卫生间、办公室"
        return {
            "positioning": f"{task.product_name}是一款适合{scenes}使用的实用型带货产品，主打{points[0]}。",
            "coreSellingPoints": points[:4],
            "targetAudience": audience[:4],
            "painPoints": [
                "日常使用场景中收纳或操作不够顺手",
                "传统方案占空间、清洁和维护成本偏高",
                "用户需要更轻量、低门槛的解决方案",
                "购买前需要快速理解产品价值",
            ],
            "contentDirection": "建议采用“真实痛点 + 使用对比 + 场景演示 + 轻 CTA”的视频号种草结构。",
            "recommendedStyle": task.style or "视频号爆款风",
            "conversionReasons": [
                "卖点直观，适合短视频前 3 秒快速展示",
                "使用场景具体，用户容易代入",
                "价格信息清晰时更利于冲动决策",
            ],
            "riskWarnings": ["避免使用最强、第一、永久等绝对化词汇", "不要虚构销量、评价、认证或检测报告"],
        }

    def generate_image_plan(self, task: Task, analysis: dict) -> dict:
        points = analysis["coreSellingPoints"]
        images = []
        for index, image_type in enumerate(IMAGE_TYPES, start=1):
            point = points[(index - 1) % len(points)]
            images.append(
                {
                    "imageIndex": index,
                    "imageType": image_type,
                    "mainTitle": task.product_name if index == 1 else f"{image_type}：{point}",
                    "subTitle": "把产品价值讲清楚，让用户一眼知道为什么需要它",
                    "visualDescription": f"竖版 9:16 画面，围绕“{task.product_name}”展示{image_type}，背景干净，主体清晰。",
                    "sellingPoints": points,
                    "layoutSuggestion": "产品主体居中或偏右，左侧放主标题，底部用 3 个短标签强化卖点。",
                    "copywriting": f"{task.product_name}｜{point}｜适合{task.usage_scene or '日常家庭场景'}",
                    "notes": "避免绝对化表达，不虚构产品没有的信息；缺少参数时标注建议补充。",
                }
            )
        return {"taskId": task.id, "images": images}

    def generate_video_scripts(self, task: Task, analysis: dict) -> list[dict]:
        script_types = ["痛点种草型", "测评体验型", "对比转化型"]
        hooks = [
            f"你有没有发现，{task.usage_scene or '日常使用'}里最麻烦的不是没有工具，而是不顺手？",
            f"今天用 30 秒测一下，{task.product_name}到底适不适合普通家庭。",
            f"用过普通方案再看这个，差别主要在这几个细节。",
        ]
        scripts = []
        for index, script_type in enumerate(script_types):
            scripts.append(
                {
                    "scriptTitle": f"{task.product_name}视频号带货脚本 {index + 1}",
                    "scriptType": script_type,
                    "duration": "30-45 秒",
                    "hook": hooks[index],
                    "sceneList": [
                        {
                            "time": "0-3 秒",
                            "visual": "展示用户痛点或使用前的杂乱状态",
                            "voiceover": hooks[index],
                            "subtitle": "这个小问题，很多家庭都会遇到",
                        },
                        {
                            "time": "4-12 秒",
                            "visual": f"展示{task.product_name}的安装或使用过程",
                            "voiceover": f"换成{task.product_name}后，核心变化是使用更顺手。",
                            "subtitle": "顺手、省空间、容易理解",
                        },
                        {
                            "time": "13-28 秒",
                            "visual": "连续展示核心卖点、细节和真实使用场景",
                            "voiceover": f"它的亮点是{task.selling_points}，适合{task.target_audience or '日常家庭用户'}。",
                            "subtitle": task.selling_points,
                        },
                        {
                            "time": "29-45 秒",
                            "visual": "回到完整产品画面，展示使用后的整洁效果",
                            "voiceover": "如果你也有类似场景，可以把这类产品加入备选清单。",
                            "subtitle": "按需选择，适合自己的才重要",
                        },
                    ],
                    "endingCTA": "适合你的使用场景，再考虑入手会更稳。",
                    "editingSuggestion": "节奏保持轻快，前 3 秒给痛点，10 秒内出现产品主体。",
                    "bgmSuggestion": "轻快生活感 BGM，音量低于口播。",
                }
            )
        return scripts

    def check_compliance(self, content: str) -> dict:
        risky_words = ["最强", "第一", "永久", "100%", "全网最低", "治愈"]
        found = [word for word in risky_words if word in content]
        return {
            "riskLevel": "中" if found else "低",
            "riskWords": found,
            "riskReasons": ["存在可能被平台限制的绝对化或功效表达"] if found else ["未发现明确高风险词"],
            "suggestions": ["替换为更稳妥的描述，例如“更适合”“更省心”“有助于提升体验”"],
            "safeExpression": "建议使用事实描述和场景化表达，避免绝对承诺。",
        }


def split_text(value: str) -> list[str]:
    return [item.strip() for item in value.replace("，", ",").replace("、", ",").split(",") if item.strip()]
