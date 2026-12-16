## Create a bucket

aws s3 mb s3://encryption-fun-rh

### Create a file and Put Object with encrpytion SSE-S3

echo "Hello World" > hello.txt
aws s3 cp hello.txt  s3://encryption-fun-rh

### Put Object with encryption of SSE-KMS

aws s3api put-object \
--bucket encryption-fun-rh \
--key hello.txt \
--body hello.txt \
--server-side-encryption "aws:kms" \
--ssekms-key-id "4e34567f-4b87-4213-afc6-64581b289c50"

### Put Object with SSE-C [Failed Attempt]

export BASE64_ENCODED_KEY=$(openssl rand -base64 32)
echo  $BASE64_ENCODED_KEY

<!-- export MD5_VALUE=$(echo $BASE64_ENCODED_KEY | md5sum | awk '{print $1}' | base64 -w0) -->
export MD5_VALUE=$(echo -n "$BASE64_ENCODED_KEY" | base64 -d | openssl dgst -md5 -binary | base64)
echo  $MD5_VALUE

aws s3api put-object \
--bucket encryption-fun-rh \
--key hello2.txt \
--body hello2.txt \
--sse-customer-algorithm AES256 \
--sse-customer-key $BASE64_ENCODED_KEY \
#--sse-customer-key-md5 $MD5_VALUE

An error occurred (InvalidArgument) when calling the PutObject operation: The calculated MD5 hash of the key did not match the hash that was provided.

### Put Object with SSE-C via aws s3

https://catalog.us-east-1.prod.workshops.aws/workshops/aad9ff1e-b607-45bc-893f-121ea5224f24/en-US/s3/serverside/ssec


openssl rand -out ssec.key 32

aws s3 cp hello2.txt s3://encryption-fun-rh/hello2.txt \
--sse-c AES256 \
--sse-c-key fileb://ssec.key

aws s3 cp s3://encryption-fun-rh/hello2.txt hello2.txt --sse-c AES256 --sse-c-key fileb://ssec.key

https://docs.aws.amazon.com/cli/latest/reference/s3api/put-bucket-encryption.html


Disable customer provided encryption keys (SSE-C) for a bucket
aws s3api put-bucket-encryption \
  --bucket encryption-fun-rh \
  --server-side-encryption-configuration '{
    "Rules": [{
      "ApplyServerSideEncryptionByDefault": {
        "SSEAlgorithm": "AES256"
      },
      "BlockedEncryptionTypes": {
        "EncryptionType": ["NONE"]
      }
    }]
  }'

Delete KMS AWS managed keys

aws kms schedule-key-deletion \
  --key-id "4e34567f-4b87-4213-afc6-64581b289c50" \
  --pending-window-in-days 7