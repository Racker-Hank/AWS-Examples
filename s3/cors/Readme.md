# Create Website 1

## Create a bucket

```sh
aws s3 mb s3://cors-fun-rh
```

## Change block public access

```sh
aws s3api put-public-access-block \
--bucket cors-fun-rh \
--public-access-block-configuration "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=false,RestrictPublicBuckets=false"
```

## Create a bucket policy

```sh
aws s3api put-bucket-policy --bucket cors-fun-rh --policy file://bucket-policy.json
```

## Turn on static website hosting

```sh
aws s3api put-bucket-website --bucket cors-fun-rh --website-configuration file://website.json
```

## Upload our index.html file and include a resource that would be cross-origin

aws s3 cp index.html s3://cors-fun-rh

## View the website and see if the index.html is there.


It this for ca-central-1
http://cors-fun-rh.s3-website.ap-southeast-1.amazonaws.com

Other regions might ue a hyphen instead
http://cors-fun-rh.s3-website-ca-central-1.amazonaws.com

# Create Website 2

```sh
aws s3 mb s3://cors-fun2-rh
```

## Change block public access

```sh
aws s3api put-public-access-block \
--bucket cors-fun2-rh \
--public-access-block-configuration "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=false,RestrictPublicBuckets=false"
```

## Create a bucket policy

```sh
aws s3api put-bucket-policy --bucket cors-fun2-rh --policy file://bucket-policy2.json
```

## Turn on static website hosting

```sh
aws s3api put-bucket-website --bucket cors-fun2-rh --website-configuration file://website.json
```

## Upload our javascript file

aws s3 cp hello.js s3://cors-fun2-rh

## Create API Gateway with mock response and then test the endpoint


curl -X POST -H "Content-Type: application/json" https://wiajf507k8.execute-api.ap-southeast-1.amazonaws.com/prod/hello


## Set CORS on our bucket

aws s3api put-bucket-cors --bucket cors-fun-rh --cors-configuration file://cors.json