# API Test Template

## Objective
Template for generating API tests.

## Sections
1. Arrange - setup client and payload
2. Act - send request
3. Assert - verify status and body

## Example
def test_example(self, client):
    # Arrange
    payload = {"key": "value"}
    # Act
    response = client.post("/endpoint", data=payload)
    # Assert
    assert response.status == 200
