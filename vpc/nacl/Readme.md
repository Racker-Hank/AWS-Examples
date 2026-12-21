## Create NACL

```sh
aws ec2 create-network-acl --vpc-id vpc-00cc7b85ae5acbafe
```

## Add entry

```sh
aws ec2 create-network-acl-entry \
--network-acl-id acl-0804399d8c38b663e \
--ingress \
--rule-number 90 \
--protocol -1 \
--port-range From=0,To=65535 \
--cidr-block 116.14.196.86/32 \
--rule-action deny
```


## Get AMI for Amazon Linux 2

Gab the latest AML2 AMI
```sh
aws ec2 describe-images \
--owners amazon \
--filters "Name=name,Values=amzn2-ami-hvm-*-x86_64-gp2" "Name=state,Values=available" \
--query "Images[?starts_with(Name, 'amzn2')]|sort_by(@, &CreationDate)[-1].ImageId" \
--region ap-southeast-1 \
 --output text

MSYS_NO_PATHCONV=1 aws ssm get-parameters \
  --names /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 \
  --region ap-southeast-1 \
  --query "Parameters[0].Value" \
  --output text

MSYS_NO_PATHCONV=1  aws ec2 describe-images \
  --owners amazon \
  --filters 'Name=name,Values=al2023-ami-2023.*-x86_64' \
            'Name=state,Values=available' \
  --query 'sort_by(Images, &CreationDate)[-1].ImageId' \
  --output text \
  --region ap-southeast-1


```
