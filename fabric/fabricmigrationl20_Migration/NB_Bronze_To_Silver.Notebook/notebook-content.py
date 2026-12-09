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
# META           "id": "91d41e92-838d-40ea-ab34-0f7d533dc73d"
# META         },
# META         {
# META           "id": "9e23fc51-9639-4380-a4e8-8b360c6e234f"
# META         }
# META       ]
# META     },
# META     "warehouse": {
# META       "known_warehouses": []
# META     }
# META   }
# META }

# CELL ********************

bronze_tables = spark.catalog.listTables()

for table in bronze_tables:
    print(table.name)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(
    mssparkutils.fs.ls("Files/")
)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.read.table("admissions")

display(df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

org_df = spark.read \
    .option("multiLine", "true") \
    .json("Files/GitHub_API/organizations_api_snapshot")

display(org_df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(mssparkutils.fs.ls("Files/"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

files = mssparkutils.fs.ls("Files/GitHub_API/")

for f in files:
    print("Name:", f.name)
    print("Path:", f.path)
    print("Is Directory:", f.isDir)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

org_df = spark.read \
    .option("multiLine", "true") \
    .json("Files/GitHub_API/organizations_api_snapshot")

display(org_df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.read.table("departments_api_snapshot")

print("Bronze record count:", df.count())

display(df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import col, trim

for column_name, data_type in df.dtypes:
    if data_type == "string":
        df = df.withColumn(
            column_name,
            trim(col(f"`{column_name}`"))
        )

df = df.dropDuplicates()

print("Cleaned record count:", df.count())

display(df)



# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

for column_name in df.columns:
    if column_name.startswith("data."):
        new_name = column_name.replace("data.", "")
        df = df.withColumnRenamed(column_name, new_name)

display(df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(df.limit(10))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print("Total records:", df.count())
display(df.limit(5))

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
