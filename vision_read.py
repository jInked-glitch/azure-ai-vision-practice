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

with open("ocr_sample_generic_invoice.png", "rb") as f:
    image_data = f.read()

result = client.analyze(
    image_data=image_data,
    visual_features=[
        VisualFeatures.READ
    ]
)

# # to show all contents in 1 line
# for line in result.read.blocks[0].lines:
#     print(line)
#
# # to show all contents in json list
# print(json.dumps(result.as_dict(), indent=4))

# # to pick up only the text lines
# for line in result.read.blocks[0].lines:
#     print(line.text)

# to check if data read and if blocks exists inside (not necessary)
if result.read and result.read.blocks:
    # to pick up only the text lines
    for line in result.read.blocks[0].lines:
        print(line.text)

