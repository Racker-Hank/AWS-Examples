```sh
aws ec2 create-image --instance-id i-092e3c56a960f76f6 --name "MyAMI-000" --description "An AMI"

# Change region
aws ec2 copy-image \
    --source-image-id ami-0510747aef672e250 \
    --source-region ap-southeast-1 --region ap-southeast-2 \
    --name "Copied MyAMI-000" --description "An AMI" \
    --encrypted
```