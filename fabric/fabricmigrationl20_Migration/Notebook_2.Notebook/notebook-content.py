# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "9e23fc51-9639-4380-a4e8-8b360c6e234f",
# META       "default_lakehouse_name": "poc_bronze_lakehouse",
# META       "default_lakehouse_workspace_id": "6dc749f1-3931-49f8-924e-5ea271d1d0fa",
# META       "known_lakehouses": [
# META         {
# META           "id": "9e23fc51-9639-4380-a4e8-8b360c6e234f"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

from pyspark.sql.functions import *
from pyspark.sql.types import *


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

    df= spark.read.format("parquet").option("header", "true").load("abfss://fabricmigration12@onelake.dfs.fabric.microsoft.com/poc_bronze_lakehouse.Lakehouse/Tables/dbo/raw")
    display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

file_path = "abfss://fabricmigration12@onelake.dfs.fabric.microsoft.com/poc_bronze_lakehouse.Lakehouse/Tables/dbo/raw/part-00000-ca4344af-cb4a-46b8-a5f3-e4db4530793f-c000.snappy.parquet"

df = spark.read.parquet(file_path)

display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
