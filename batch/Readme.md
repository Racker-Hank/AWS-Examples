# Build Image
docker build -t  app .

# Register Job

aws batch register-job-definition \
--job-definition-name square-job \
--type container \
--container-properties '{
    "image": "089972278094.dkr.ecr.ap-southeast-1.amazonaws.com/square",
    "vcpus": 1, 
    "memory": 128
}'

https://docs.aws.amazon.com/cli/latest/reference/batch/register-job-definition.html#examples

# Create Compute Env

aws batch create-compute-environment \
  --compute-environment-name my-compute-env \
  --type MANAGED \
  --state ENABLED \
  --compute-resources '{
    "type": "EC2",
    "allocationStrategy": "BEST_FIT_PROGRESSIVE",
    "minvCpus": 0,
    "maxvCpus": 64,
    "instanceTypes": ["m4.16xlarge"],
    "subnets": ["subnet-12345678"],
    "securityGroupIds": ["sg-12345678"],
    "instanceRole": "arn:aws:iam::123456789012:instance-profile/ecsInstanceRole"
  }' \
  --service-role arn:aws:iam::123456789012:role/service-role/AWSBatchServiceRole

# Create Queue

aws batch create-job-queue \
--job-queue-name my-job-queue \
--state ENABLED \
--priority 1 \
--compute-environment-order '[
  {
    "order": 1,
    "computeEnvironment": "arn:aws:batch:ap-southeast-1:089972278094:compute-environment/ComputeEnvEC2"
  }
]'

# Submit Job

aws batch submit-job \
    --job-name my-job \
    --job-definition square-job \
    --job-queue my-job-queue

# Check Job Status
aws batch describe-jobs \
  --jobs cdacd94f-be7a-4b62-adb7-c0420bf82982 \
  --query 'jobs[0].[status,statusReason,container.reason]'

<!-- A job normally moves through SUBMITTED → PENDING → RUNNABLE → STARTING → RUNNING → SUCCEEDED or FAILED. -->

<!-- Compute environment’s instanceRole must have AmazonEC2ContainerServiceforEC2Role policy -->
aws iam attach-role-policy \
  --role-name EC2SSMRole \
  --policy-arn arn:aws:iam::aws:policy/service-role/AmazonEC2ContainerServiceforEC2Role