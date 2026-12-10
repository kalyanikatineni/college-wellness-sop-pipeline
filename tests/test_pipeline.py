from sop_pipeline.validation import validate_json_response, validate_content


def test_malformed_json():
    valid, issues = validate_json_response('{"chapter_id": "CH-01", "title":')
    assert valid is False
    assert "Invalid or incomplete JSON" in issues


def test_missing_required_field():
    valid, issues = validate_json_response('{"chapter_id": "CH-01", "title": "Test"}')
    assert valid is False
    assert any("Missing required fields" in issue for issue in issues)


def test_unresolved_placeholder():
    issues = validate_content("Reviewed by [INSERT NAME].")
    assert "Unresolved placeholders found" in issues


def test_empty_content():
    issues = validate_content("")
    assert "Content is empty" in issues


def test_truncated_json():
    valid, issues = validate_json_response('{"chapter_id":"CH-01","title":"Test","content":"Incomplete')
    assert valid is False
    assert issues
