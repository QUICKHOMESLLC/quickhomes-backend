from storages.backends.s3boto3 import S3Boto3Storage


class SupabaseStorage(S3Boto3Storage):
    file_overwrite = False
    default_acl = "public-read"