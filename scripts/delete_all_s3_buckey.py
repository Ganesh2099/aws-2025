cat delete_all_s3_buckey.py 
import boto3

s3 = boto3.resource("s3")
s3_client = boto3.client("s3")

def delete_all_objects(bucket_name):
    """Delete all objects, versions, and delete markers in a bucket."""
    bucket = s3.Bucket(bucket_name)

    # Delete all object versions (for versioned buckets)
    bucket.object_versions.delete()

    # Delete all regular objects
    bucket.objects.delete()

def delete_all_buckets():
    # List all buckets
    buckets = s3_client.list_buckets().get("Buckets", [])

    if not buckets:
        print("No buckets found.")
        return

    for bucket_info in buckets:
        bucket_name = bucket_info["Name"]
        print(f"\nDeleting bucket: {bucket_name}")

        try:
            delete_all_objects(bucket_name)
            s3_client.delete_bucket(Bucket=bucket_name)
            print(f"✔ Successfully deleted bucket: {bucket_name}")

        except Exception as e:
            print(f"❌ Error deleting {bucket_name}: {e}")

if _name_ == "_main_":
    delete_all_buckets()