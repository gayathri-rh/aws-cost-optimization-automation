# AWS Cost Optimization Automation

## Overview

This project provides an automated solution for identifying and removing unused Amazon EBS snapshots to optimize cloud storage costs. The automation is designed to run in a serverless environment and can be scheduled to execute periodically.

The solution demonstrates cloud resource lifecycle management, operational automation, and cost optimization practices commonly used in production environments.

## Objectives

* Reduce unnecessary AWS storage costs
* Eliminate manual intervention in snapshot cleanup
* Improve operational efficiency through automation
* Provide a scalable and maintainable serverless solution

## High-Level Architecture

The automation can be deployed as an AWS Lambda function triggered by a scheduled event.

Workflow:

1. Retrieve all snapshots owned by the account
2. Identify snapshots associated with inactive or missing volumes
3. Delete orphaned snapshots
4. Log execution details for monitoring and auditing

## Key Design Considerations

* Idempotent execution to avoid unintended deletions
* Exception handling for missing resources
* Compatibility with serverless runtime environments
* Minimal operational overhead
* Extensibility for notification and monitoring integrations

## Technology Stack

* Python
* AWS Lambda
* Amazon EC2
* Boto3 SDK

## Repository Structure

```
src/             Application source code
screenshots/     Project output snaps
architecture.md/  The basic architecture flow
decision_Flow.md/ The Logic flow
requirements.txt Necessary library to run the source code
test_cases.txt   Test-cases
```
## Project Output

This section demonstrates the execution and results of the AWS EBS Snapshot Cleanup Automation project.

### 1. Lambda Execution
The Lambda function starts execution to identify and clean up unused EBS snapshots.

### 2. Timeout Error
Shows an example of a Lambda timeout error during execution, highlighting edge case handling.

### 3. Policy Error
Demonstrates what happens when the Lambda function lacks necessary permissions.

### 4. Policy Creation
Shows the IAM policy creation step that resolves permission issues for Lambda execution.

### 5. Running Instance
Confirms the Lambda function running successfully with proper permissions.


## Future Enhancements

* CloudWatch monitoring and metrics
* SNS or Slack notifications
* Infrastructure as Code deployment
* Automated testing pipeline

## Author

Gayathri Ravi

