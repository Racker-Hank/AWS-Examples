curl http://169.254.169.254/latest/meta-data
wget -qO - http://169.254.169.254/latest/meta-data

<!-- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html#instancedata-data-categories -->
curl http://169.254.169.254/latest/meta-data/public-ipv4

# Enable IMDSv2 for an EC2 instance
<!-- https://docs.aws.amazon.com/cli/latest/reference/ec2/modify-instance-metadata-options.html -->
```sh
aws ec2 modify-instance-metadata-options \
    --instance-id i-078d97abde6d70fdc \
    --http-tokens required \
    --region ap-southeast-1
```

## Get a token for IMDSv2
```sh
TOKEN=$(
    curl -X PUT "http://169.254.169.254/latest/api/token" \
    -H "X-aws-ec2-metadata-token-ttl-seconds: 21600" \
    --silent
)
echo $TOKEN

curl -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data
```

or

```sh
TOKEN=`curl -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 21600"` \
&& curl -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data
```