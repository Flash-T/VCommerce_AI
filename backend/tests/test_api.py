from pathlib import Path

from fastapi.testclient import TestClient

from app.main import create_app


def make_client(tmp_path: Path) -> TestClient:
    app = create_app(
        database_url=f"sqlite:///{tmp_path / 'test.db'}",
        uploads_dir=tmp_path / "uploads",
        exports_dir=tmp_path / "exports",
    )
    return TestClient(app)


def test_full_task_generation_and_markdown_export(tmp_path: Path):
    client = make_client(tmp_path)

    create_response = client.post(
        "/api/tasks",
        json={
            "productName": "挂式厨房垃圾桶",
            "sellingPoints": "免打孔、大容量、可折叠",
            "priceRange": "19.9-29.9",
            "targetAudience": "家庭主妇、租房人群、小户型家庭",
            "usageScene": "厨房、卫生间、办公室",
            "style": "视频号爆款风",
        },
    )

    assert create_response.status_code == 200
    task_id = create_response.json()["data"]["taskId"]

    upload_response = client.post(
        f"/api/tasks/{task_id}/images",
        files={
            "files": (
                "product.png",
                b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR",
                "image/png",
            )
        },
    )

    assert upload_response.status_code == 200
    assert upload_response.json()["data"]["imageUrls"][0].endswith("/image_1.png")

    generate_response = client.post(f"/api/tasks/{task_id}/generate")

    assert generate_response.status_code == 200
    assert generate_response.json()["data"]["status"] == "completed"

    detail_response = client.get(f"/api/tasks/{task_id}")
    detail = detail_response.json()["data"]

    assert detail_response.status_code == 200
    assert detail["task"]["productName"] == "挂式厨房垃圾桶"
    assert detail["analysis"]["positioning"]
    assert len(detail["imagePlan"]["images"]) == 9
    assert len(detail["videoScripts"]) == 3
    assert detail["complianceWarnings"]["riskLevel"] in ["低", "中", "高"]

    export_response = client.get(f"/api/tasks/{task_id}/export/markdown")

    assert export_response.status_code == 200
    markdown = export_response.json()["data"]["markdownContent"]
    assert "# VCommerce AI 素材方案" in markdown
    assert "挂式厨房垃圾桶" in markdown
    assert "## 三、主图和 8 张副图方案" in markdown
    assert "## 四、视频号带货脚本" in markdown
    assert Path(export_response.json()["data"]["filePath"]).exists()


def test_create_task_requires_product_name_and_selling_points(tmp_path: Path):
    client = make_client(tmp_path)

    response = client.post(
        "/api/tasks",
        json={"productName": "", "sellingPoints": ""},
    )

    assert response.status_code == 422


def test_upload_rejects_more_than_five_images(tmp_path: Path):
    client = make_client(tmp_path)
    task_id = client.post(
        "/api/tasks",
        json={"productName": "收纳盒", "sellingPoints": "透明可叠放"},
    ).json()["data"]["taskId"]

    files = [
        ("files", (f"image_{index}.png", b"image-bytes", "image/png"))
        for index in range(6)
    ]
    response = client.post(f"/api/tasks/{task_id}/images", files=files)

    assert response.status_code == 400
    assert "最多上传 5 张图片" in response.json()["detail"]
