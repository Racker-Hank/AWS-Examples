# EC2 Instance Connect

## SSH

### Generate SSH Key Pair
```sh
# https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-connect-methods.html#ec2-instance-connect-connecting-aws-cli
ssh-keygen -t rsa -f ec2connect
```

### Push your SSH public key to the instance
```sh
# https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/send-ssh-public-key.html
aws ec2-instance-connect send-ssh-public-key \
    --region ap-southeast-1 \
    --availability-zone ap-southeast-1b \
    --instance-id i-095891991aac26bce \
    --instance-os-user ec2-user \
    --ssh-public-key file://ec2connect.pub
```

### Connect to the instance
```sh
ssh -i ec2connect ec2-user@18.140.3.27
```

## Windows RDP