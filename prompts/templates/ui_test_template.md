# UI Test Template

## Objective
Template for generating UI tests.

## Sections
1. Arrange - setup page and data
2. Act - perform action
3. Assert - verify result

## Example
def test_example(self, page):
    # Arrange
    page.goto("url")
    # Act
    page.click("button")
    # Assert
    assert page.is_visible("element")
