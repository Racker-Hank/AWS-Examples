## Create Buckets

```sh
aws s3 mb s3://source-datasync-rh
aws s3 mb s3://dest-datasync-rh
```

# Upload File

```sh
touch hello.txt
aws s3 cp hello.txt s3://source-datasync-rh/data/hello.txt
```