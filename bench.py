import boto3, time, sys
s3=boto3.client("s3"); ddb=boto3.client("dynamodb")
def t(f):
    s=time.perf_counter(); f(); return (time.perf_counter()-s)*1000
print(f"first s3 create_bucket {t(lambda:s3.create_bucket(Bucket='emu-test')):.1f}ms")
print(f"first ddb create_table {t(lambda:ddb.create_table(TableName='emu-t',AttributeDefinitions=[{'AttributeName':'id','AttributeType':'S'}],KeySchema=[{'AttributeName':'id','KeyType':'HASH'}],BillingMode='PAY_PER_REQUEST')):.1f}ms")
ddb.get_waiter("table_exists").wait(TableName="emu-t",WaiterConfig={"Delay":0.2,"MaxAttempts":100})
def bench(name,f,n=900):
    ts=sorted(t(lambda:f(i)) for i in range(n))
    print(f"{name:8s} p50={ts[n//2]:.2f}ms p99={ts[int(n*.99)]:.2f}ms")
body=b"x"*1024
bench("s3 put",lambda i:s3.put_object(Bucket="emu-test",Key=f"k{i}",Body=body))
bench("s3 get",lambda i:s3.get_object(Bucket="emu-test",Key=f"k{i}")["Body"].read())
bench("ddb put",lambda i:ddb.put_item(TableName="emu-t",Item={"id":{"S":str(i)},"v":{"S":"x"*100}}))
bench("ddb get",lambda i:ddb.get_item(TableName="emu-t",Key={"id":{"S":str(i)}}))
