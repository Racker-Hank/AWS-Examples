# pip install amazon-s3-encryption-client-python   (Python 3.10+)
import boto3
from s3_encryption import S3EncryptionClient, S3EncryptionClientConfig
from s3_encryption.materials.kms_keyring import KmsKeyring

bucket = "encrypt-client-fun-rh"
object_key = "hello.txt"
# kms_key_id = "arn:aws:kms:ap-southeast-1:<account-id>:key/<key-id>"  # or an alias ARN
kms_key_id = "arn:aws:kms:ap-southeast-1:089972278094:key/d3154c8f-d89c-47c0-bbe2-19b2f1833c33"

s3_client = boto3.client("s3")
kms_client = boto3.client("kms")

# encryption client (replaces Aws::S3::EncryptionV2::Client)
keyring = KmsKeyring(kms_client, kms_key_id)
config = S3EncryptionClientConfig(keyring)
s3ec = S3EncryptionClient(s3_client, config)

# round-trip an object, encrypted/decrypted locally
s3ec.put_object(Bucket=bucket, Key=object_key, Body="handshake")
print("PUT")

resp = s3ec.get_object(Bucket=bucket, Key=object_key)["Body"].read().decode("utf-8")
print("GET WITH KEY")
print(resp)  # => handshake

# reading with a plain boto3 S3 client returns the ciphertext
plain_s3 = boto3.client("s3")   # brand-new client, never passed to S3EncryptionClient
raw = plain_s3.get_object(Bucket=bucket, Key=object_key)["Body"].read()
print(raw, len(raw))