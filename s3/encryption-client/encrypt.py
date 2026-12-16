import boto3
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from s3_encryption import S3EncryptionClient, S3EncryptionClientConfig
from s3_encryption.materials.materials import CommitmentPolicy
from s3_encryption.materials.raw_rsa_keyring import RawRsaKeyring

# 1. Generate RSA key pair (corresponds to OpenSSL::PKey::RSA.new(1024) in Ruby)
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()

# Serialize to PEM format (for RawRsaKeyring)
private_pem = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)
public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

# 2. Create RSA Keyring
# Ruby's key_wrap_schema: :rsa_oaep_sha1 corresponds to padding_scheme here
keyring = RawRsaKeyring(
    key_namespace="my-rsa-key",
    key_name="rsa-2048",
    public_key=public_pem,
    private_key=private_pem,
    padding_scheme="OAEP_SHA1_MGF1"  # Corresponds to rsa_oaep_sha1
)

# 3. Configure encryption client
s3_client = boto3.client("s3", region_name="ap-southeast-1")
config = S3EncryptionClientConfig(
    keyring=keyring,
    # Ruby's security_profile: :v2 corresponds to V3 client behavior here
    # For new objects, default AES-GCM with key commitment is used
    commitment_policy=CommitmentPolicy.REQUIRE_ENCRYPT_REQUIRE_DECRYPT
)
s3ec = S3EncryptionClient(s3_client, config)

bucket = "encrypt-client-fun-ab-634232"
object_key = "hello.txt"

# 4. Encrypt and upload (round-trip PUT)
resp = s3ec.put_object(Bucket=bucket, Key=object_key, Body=b"handshake")
print("PUT")
print(resp)

# 5. Decrypt and download (GET WITH KEY)
resp = s3ec.get_object(Bucket=bucket, Key=object_key)["Body"].read()
print("GET WITH KEY")
print(resp)  # Should output: b'handshake'

# 6. Read ciphertext directly with regular S3 client (GET WITHOUT KEY)
plain_s3 = boto3.client("s3", region_name="ap-southeast-1")
cipher_resp = plain_s3.get_object(Bucket=bucket, Key=object_key)["Body"].read()
print("GET WITHOUT KEY")
print(cipher_resp)  # Should be ciphertext bytes, not plaintext