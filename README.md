# AI102 Azure AI Vision Practice

This repository contains my practice files for learning Azure AI Vision as part of AI-102 study.

## Project purpose
This project is used to understand:

- how to run Azure AI Vision on image files
- how to use Caption, Tags, and Objects features
- how to use Read (OCR) feature
- how to read JSON-like response structures in Python
- how to access values such as `result.tags.list[0]`, `obj.tags[0].name`, and `result.read.blocks[0].lines`
- the difference between lists, objects, and attributes in Vision API results

## Files in this project

### `vision_read.py`
Python script for Azure AI Vision image analysis practice.

This script:
- loads `VISION_ENDPOINT` and `VISION_KEY` from `.env`
- creates an `ImageAnalysisClient`
- reads `test.png`
- runs image analysis with:
  - `VisualFeatures.CAPTION`
  - `VisualFeatures.TAGS`
  - `VisualFeatures.OBJECTS`
- prints caption, tags, object names, confidence values, and bounding boxes
- prints the full JSON result for structure understanding

### `vision_ocr_read.py`
Python script for Azure AI Vision Read (OCR) practice.

This script:
- loads `VISION_ENDPOINT` and `VISION_KEY` from `.env`
- creates an `ImageAnalysisClient`
- reads `ocr_sample_generic_invoice.png`
- runs text extraction with `VisualFeatures.READ`
- prints extracted text line by line
- includes commented code for checking full JSON output and line object structure

### `AI102 - Vision API structure（tags / objects / result）.md`
Study notes about:
- tags
- objects
- boundingBox
- JSON structure
- difference between `result` and `response`

### `ocr_notes.md`
Study notes about:
- what JSON is
- what `result.read` means
- what `result.read.blocks` means
- difference between `print(line)` and `print(line.text)`

## Requirements
Install the required packages before running the scripts.

    pip install python-dotenv azure-ai-vision-imageanalysis

## Environment variables
Create a `.env` file in the project folder and add:

    VISION_ENDPOINT=your_vision_endpoint
    VISION_KEY=your_vision_key

## Sample image files
This project uses the following sample image files:

    test.png
    ocr_sample_generic_invoice.png

Make sure these files exist in the same folder as the Python scripts.

## How to run

### Run image analysis practice
    python vision_read.py

### Run OCR / Read practice
    python vision_ocr_read.py

## Example learning points
Through this practice, I learned that:

- Azure AI Vision returns structured data
- lists use index access such as `[0]`
- objects are accessed by attributes such as `.name`, `.confidence`, and `.text`
- `result.read` is the Read result container
- `line.text` is only one attribute inside a line object
- `result` and `response` are variable names, not API rules

## Notes
- The `.env` file should not be uploaded to GitHub.
- OCR / Read output may not be perfect depending on the image layout.
- This repository is for learning and structure understanding, not production use.