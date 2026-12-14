## Create a bucket

aws s3 mb s3://bucket-policy-example-rh

## Create bucket policy

aws s3api put-bucket-policy --bucket bucket-policy-example-rh --policy file://policy.json

# In the other account access the bucket

touch bootcamp.txt
aws s3 cp bootcamp.txt s3://bucket-policy-example-rh
aws s3 ls s3://bucket-policy-example-rh


## Cleanup

aws s3 rm s3://bucket-policy-example-rh/bootcamp.txt
aws s3 rb s3://bucket-policy-example-rh