import os
import json
from dotenv import load_dotenv
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential

load_dotenv()

endpoint = os.getenv("VISION_ENDPOINT")
key = os.getenv("VISION_KEY")

if not endpoint or not key:
    raise ValueError("VISION_ENDPOINT または VISION_KEY が .env にありません。")

client = ImageAnalysisClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(key)
)

with open("test.png", "rb") as f:
    image_data = f.read()

result = client.analyze(
    image_data=image_data,
    visual_features=[
        VisualFeatures.CAPTION,
        VisualFeatures.TAGS,
        VisualFeatures.OBJECTS
    ]
)

print("=== Caption ===")
if result.caption:
    print(result.caption.text)
    print(f"confidence: {result.caption.confidence:.4f}")
else:
    print("caption なし")

print("\n=== Tags ===")
if result.tags:
    for tag in result.tags.list:
        print(f"{tag.name} ({tag.confidence:.4f})")
else:
    print("tags なし")

print("=== Objects to see just name and confidence in tags ===")
if result.objects:
    for obj in result.objects.list:
        print(f"{obj.tags[0].name} ({obj.tags[0].confidence:.4f})")
else:
    print("objects なし")

print("=== Objects to see all results in json and to see objects structure ===")
print(json.dumps(result.as_dict(), indent=4))

print("\n=== Objects3 to see just name and confidence in tags with bounding box ===")
if result.objects:
    for obj in result.objects.list:
        print(f"name: {obj.tags[0].name}")
        print(f"confidence: {obj.tags[0].confidence:.4f}")
        print(
            f"bounding box: "
            f"x={obj.bounding_box.x}, "
            f"y={obj.bounding_box.y}, "
            f"w={obj.bounding_box.width}, "
            f"h={obj.bounding_box.height}"
        )
        print("-" * 30)
else:
    print("objects なし")