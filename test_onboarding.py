
from onboarding import generate_checklist

def test_software_developer_has_role_tasks():
    result = generate_checklist("Software Developer", "Technology", "2026-12-10")
    assert any("coding" in item.lower() for item in result["checklist"])

def test_hr_has_role_tasks():
    result = generate_checklist("HR Executive", "Human Resources", "2026-12-10")
    assert any("employee records" in item.lower() for item in result["checklist"])

def test_marketing_has_role_tasks():
    result = generate_checklist("Marketing Executive", "Marketing", "2026-12-10")
    assert any("brand" in item.lower() for item in result["checklist"])

def test_common_tasks_are_included():
    result = generate_checklist("Software Developer", "Technology", "2026-12-10")
    assert "Complete employee registration." in result["checklist"]

def test_input_details_are_returned():
    result = generate_checklist("HR Executive", "HR", "2026-12-10")
    assert result["department"] == "HR"
    assert result["joining_date"] == "2026-12-10"
