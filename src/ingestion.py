import boto3
from pathlib import Path

BUCKET_NAME = "portifolio-aws-store"
FILE_PATH   = Path("data/vendas.csv")

def upload_to_s3():
    s3 = boto3.client("s3")

    s3.upload_file(
        str(FILE_PATH),
        BUCKET_NAME,
        "raw/vendas/vendas.csv"
    )

    print("Upload realizado com sucesso!")

if __name__ == "__main__":
    upload_to_s3()