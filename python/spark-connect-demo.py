# requires pyspark[connect]==3.5.0
import os

from pyspark.sql.types import StringType
import pyspark
print("client:", pyspark.__version__)
os.environ["PYARROW_IGNORE_TIMEZONE"] = "1"

from pyspark.sql import SparkSession
from pyspark.sql.functions import udf, col
import pandas as pd
print(f"Using pyspark version: {os.popen('pip show pyspark | grep Version').read().strip()}")
# Create Spark Connect session
spark = (
    SparkSession.builder
    .remote("sc://localhost:15002")  # Spark Connect URL
    .appName("Spark-Connect-UDF-Demo")
    .config("spark.sql.execution.pandas.inferPandasDictAsMap", "false" )
    .config("spark.sql.pyspark.legacy.inferMapTypeFromFirstPair.enabled", "false" )
    .getOrCreate()
)

# Input Pandas DataFrame
input_df = pd.DataFrame({"id": [0, 1, 2],
                         "f_name": ["Bharat", "Manish", "Ritu"],
                         "l_name": ["S", "A", "Y"]
                         })

# Convert to Spark DataFrame
sdf = spark.createDataFrame(input_df)


# Simple UDF
@udf("string", StringType())
def full_name(f_name, l_name):
    return f_name + " " + l_name


# Use only existing columns
df = sdf.select(
    col("id").alias("EMP_ID"),
    col("f_name").alias("FIRST_NAME"),
    col("l_name").alias("LST_NAME"),
    full_name(col("f_name"), col("l_name")).alias("FULL_NAME")
)

df.show(truncate=False)

spark.stop()
