from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from utils.ocr_helper import (
    download_image_from_url,
    convert_image_to_base64,
    call_ocr_api,
    format_ocr_results
)


class OnnxOcrTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            image_url = tool_parameters.get("image_url", "").strip()
            api_endpoint = tool_parameters.get("api_endpoint", "http://127.0.0.1:5005").strip()
            timeout = tool_parameters.get("timeout", 30)
            
            if not image_url.strip():
                yield self.create_text_message("Error: Image URL is required.")
                return
                
            if not api_endpoint:
                yield self.create_text_message("Error: API endpoint is required.")
                return
            
            try:
                image_data = download_image_from_url(image_url, timeout=timeout)
                
                base64_image = convert_image_to_base64(image_data)
                
            except Exception as e:
                yield self.create_text_message(f"Error processing image: {str(e)}")
                return
            
            try:
                ocr_response = call_ocr_api(api_endpoint, base64_image, timeout=timeout, max_retries=2)
                
            except Exception as e:
                yield self.create_text_message(f"Error calling OCR API: {str(e)}")
                return
            
            try:
                text_result = format_ocr_results(ocr_response, "text")
                
                yield self.create_text_message(text_result)
                yield self.create_json_message(ocr_response)
                
                yield self.create_variable_message("extracted_text", text_result)
                yield self.create_variable_message("ocr_results", ocr_response)
                yield self.create_variable_message("processing_time", ocr_response.get("processing_time", 0))
                
            except Exception as e:
                yield self.create_text_message(f"Error formatting results: {str(e)}")
                return
                
        except Exception as e:
            yield self.create_text_message(f"Unexpected error: {str(e)}")
