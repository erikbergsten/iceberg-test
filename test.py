from pyspark.sql import SparkSession
from pathlib import Path
import os

jar_path = "/opt/spark/jars"
jars = ",".join(map(str, Path(jar_path).iterdir()))
print("jars:", jars)
"""
"""

sqlite_path="catalog.sqlite"
warehouse_path="/tmp/warehouse"

bucket = "default"
data_path = "warehouse"

spark = SparkSession.builder \
    .appName("my-test123") \
    .config("spark.jars", jars) \
    .config("spark.driver.extraJavaOptions", "-Daws.region=us-east-1") \
    .config("spark.executor.extraJavaOptions", "-Daws.region=us-east-1") \
    .config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions") \
    .config("spark.sql.catalog.local", "org.apache.iceberg.spark.SparkCatalog") \
    .config("spark.sql.catalog.local.catalog-impl", "org.apache.iceberg.jdbc.JdbcCatalog") \
    .config("spark.sql.catalog.local.uri", f"jdbc:sqlite:{sqlite_path}") \
    .config("spark.sql.catalog.local.warehouse", f"s3://{bucket}/{data_path}/") \
    .config("spark.sql.catalog.local.io-impl", "org.apache.iceberg.aws.s3.S3FileIO") \
    .config("spark.sql.catalog.local.s3.endpoint", "http://rpi4b.home:9000") \
    .config("spark.sql.catalog.local.s3.path-style-access", "true") \
    .config("spark.sql.catalog.local.s3.access-key-id", "rustfsadmin") \
    .config("spark.sql.catalog.local.s3.secret-access-key", "rustfsadmin") \
    .config("spark.sql.catalog.local.s3.region", "us-east-1") \
    .getOrCreate()
