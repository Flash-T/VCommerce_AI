from pydantic import BaseModel, ConfigDict, Field


class TaskCreate(BaseModel):
    product_name: str = Field(alias="productName", min_length=1)
    selling_points: str = Field(alias="sellingPoints", min_length=1)
    price_range: str = Field(default="", alias="priceRange")
    target_audience: str = Field(default="", alias="targetAudience")
    usage_scene: str = Field(default="", alias="usageScene")
    style: str = "视频号爆款风"

    model_config = ConfigDict(populate_by_name=True, str_strip_whitespace=True)
