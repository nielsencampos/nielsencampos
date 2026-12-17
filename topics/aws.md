---
topic: AWS
logo: logos/cloud.svg
links:
  - {title: "AWS documentation", url: "https://docs.aws.amazon.com/"}
  - {title: "What is AWS?", url: "https://aws.amazon.com/what-is-aws/"}
---
Amazon Web Services (AWS) is Amazon's public cloud platform, offering on-demand compute, storage, networking, databases, analytics and machine learning services billed by usage. It replaces up-front hardware purchases with elastic capacity that can be provisioned through an API in minutes, spread across geographic regions, each made of several isolated availability zones that allow highly available designs.

In data and backend work, typical building blocks are S3 for object storage and data lakes, EC2 and Lambda for compute, RDS and DynamoDB for operational databases, Glue, EMR and Athena for processing and querying, Redshift for warehousing, and Kinesis or MSK for streaming. Access is governed by IAM policies, and infrastructure is usually declared as code with CloudFormation, the CDK or Terraform. Key trade-offs involve choosing between managed and self-managed services, controlling data transfer and egress costs, and applying least-privilege permissions from the start.
