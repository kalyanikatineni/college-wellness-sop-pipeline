from sop_pipeline.validation import validate_json_response, validate_content

response = '{"chapter_id": "CH-01", "title": "Test", "content": "Valid content"}'

print("JSON Test:")
print(validate_json_response(response))

print("Placeholder Test:")
print(validate_content("[INSERT NAME]"))
