# Privacy Policy for OnnxOCR

**Last Updated:** 2025-01-01  
**Version:** 1.0

## Overview

OnnxOCR for Dify is designed to extract text from images using optical character recognition (OCR) technology. This privacy policy explains how the plugin handles data and protects user privacy.

## Data Collection

### Image Data
- **What we collect:** Image URLs provided by users for OCR processing
- **How we use it:** Images are downloaded temporarily, converted to base64 format, and sent to the configured OnnxOCR API endpoint for text extraction
- **Storage:** No images are permanently stored by this plugin. Images are processed in memory and discarded after processing

### Processing Data
- **API Requests:** The plugin makes HTTP requests to the configured OnnxOCR service endpoint
- **Response Data:** OCR results including extracted text, confidence scores, and bounding box coordinates are returned to the user
- **Logs:** Processing may generate temporary logs for error handling and debugging purposes

## Data Sharing

### Third-Party Services
- **OnnxOCR Service:** Image data is sent to the configured OnnxOCR API endpoint for processing. By default, this is `127.0.0.1:5005` (localhost)
- **No External Sharing:** The plugin does not share data with any other external services beyond the configured OCR endpoint

### User Control
- Users have full control over the OnnxOCR service endpoint configuration
- Users can run their own private OnnxOCR instance to maintain complete data control
- No data is sent to external servers unless explicitly configured by the user

## Data Security

### In Transit
- Data transmission depends on the configured endpoint (HTTP/HTTPS)
- For production use, HTTPS endpoints are recommended
- Image data is base64-encoded during transmission

### Processing
- Images are processed in memory without persistent storage
- No user data is cached or stored permanently by the plugin
- Processing is stateless - each request is independent

### Access Control
- Access to the plugin is controlled by Dify's authentication and authorization mechanisms
- Users can only process images they have access to

## Data Retention

### No Persistent Storage
- The plugin does not store any user data permanently
- Images are processed and immediately discarded from memory
- OCR results are returned to the user and not retained by the plugin

### Temporary Processing
- Images exist in memory only during the processing request
- Base64 conversion and API communication are temporary operations
- All temporary data is cleared when processing completes

## User Rights

### Data Control
- Users maintain full ownership of their images and data
- Users can choose their own OnnxOCR service endpoint
- Users can stop using the plugin at any time

### Transparency
- All processing operations are transparent and documented
- Users receive complete OCR results including confidence scores
- Error messages are provided for troubleshooting

## Third-Party Dependencies

### OnnxOCR Service
- **Purpose:** Provides the actual OCR processing capabilities
- **Data Flow:** Images are sent to this service for text extraction
- **Privacy:** Refer to the original [OnnxOCR project](https://github.com/jingsongliujing/OnnxOCR) for privacy information about the OCR service
- **Control:** Users can run their own private instance

### Python Libraries
- **Requests:** Used for HTTP communication with the OnnxOCR service
- **Pillow (PIL):** Used for image validation and processing
- **Base64:** Used for image encoding during transmission

## Compliance

### Data Minimization
- Only necessary data (image URLs) is processed
- No additional user data is collected or processed
- Processing is limited to the specific OCR functionality

### Purpose Limitation
- Data is used solely for OCR text extraction
- No data is used for any other purposes
- No analytics or tracking is performed

## Contact Information

For privacy-related questions or concerns about this plugin:

1. **Plugin Issues:** Open an issue in the plugin repository
2. **OnnxOCR Service Privacy:** Refer to the [original OnnxOCR project](https://github.com/jingsongliujing/OnnxOCR)
3. **Dify Platform Privacy:** Refer to your Dify instance administrator

## Changes to This Policy

This privacy policy may be updated to reflect changes in the plugin functionality or legal requirements. Users will be notified of significant changes through the plugin documentation.

## Recommendations for Users

### For Enhanced Privacy
1. **Use Local OCR Service:** Run your own OnnxOCR instance locally
2. **Use HTTPS:** Configure secure endpoints when possible
3. **Network Security:** Ensure proper network security measures
4. **Access Control:** Use Dify's access control features appropriately

### For Compliance
1. **Review OCR Service:** Understand the privacy practices of your chosen OnnxOCR service
2. **Data Classification:** Classify your images appropriately before processing
3. **Legal Review:** Consult legal counsel for compliance with applicable data protection laws
4. **Audit Trails:** Maintain appropriate audit trails as required by your organization

## Disclaimer

This plugin acts as an interface to the OnnxOCR service. The actual OCR processing is performed by the OnnxOCR service, which may have its own privacy practices and policies. Users are responsible for understanding and complying with the privacy practices of their chosen OnnxOCR service endpoint.