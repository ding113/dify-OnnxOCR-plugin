import base64
import requests
import time
from io import BytesIO
from PIL import Image
from typing import Optional, Dict, Any


def download_image_from_url(url: str, timeout: int = 10) -> bytes:
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        return response.content
    except Exception as e:
        raise Exception(f"Failed to download image from URL: {str(e)}")


def convert_image_to_base64(image_data: bytes) -> str:
    try:
        Image.open(BytesIO(image_data)).verify()
        
        base64_string = base64.b64encode(image_data).decode('utf-8')
        return base64_string
    except Exception as e:
        raise Exception(f"Failed to convert image to base64: {str(e)}")


def call_ocr_api(api_endpoint: str, base64_image: str, timeout: int = 10, max_retries: int = 2) -> Dict[str, Any]:
    url = f"{api_endpoint.rstrip('/')}/ocr"
    headers = {"Content-Type": "application/json"}
    data = {"image": base64_image}
    
    for attempt in range(max_retries + 1):
        try:
            response = requests.post(url, json=data, headers=headers, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            if attempt == max_retries:
                raise Exception(f"OCR API call failed after {max_retries + 1} attempts: {str(e)}")
            time.sleep(0.5 * (attempt + 1))


def format_ocr_results(ocr_response: Dict[str, Any], output_mode: str = "text") -> str:
    if output_mode == "json":
        import json
        return json.dumps(ocr_response, ensure_ascii=False, indent=2)
    
    elif output_mode == "text":
        results = ocr_response.get("results", [])
        if not results:
            return "No text detected in the image."
        
        texts = [item.get("text", "") for item in results]
        return "\n".join(texts)
    
    else:
        raise Exception(f"Unsupported output mode: {output_mode}")