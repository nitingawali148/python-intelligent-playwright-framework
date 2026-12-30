# V4 Self Healing

## Objective
Suggest alternative locators when a locator fails.

## Required Inputs
- Failed locator
- Page HTML
- Error message

## Instructions
- Inspect page evidence
- Suggest alternative locator
- Do not apply automatically

## Expected Output
Proposed locator and reason.

## Constraints
- Engineer must approve before applying

## Validation Criteria
- New locator is different from old
