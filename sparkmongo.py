from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("MongoDB Connection - SQL")\
    .config("spark.jars.packages", "org.mongodb.spark:mongo-spark-connector_2.12:10.3.0") \
    .config("spark.mongodb.read.connection.uri", "mongodb://127.0.0.1:27017") \
    .config("spark.mongodb.write.connection.uri", "mongodb://127.0.0.1:27017") \
    .config("spark.mongodb.read.database", "PU_BIG_DATA") \
    .config("spark.mongodb.read.collection", "RUMKIT") \
    .getOrCreate()

df = spark.read.format("mongodb").load()
df.show(1) #CEK KONEKSI BERHASIL
df.createOrReplaceTempView("RUMKIT_VIEW")
rumkit_summary= spark.sql("SELECT nama ,alamat FROM RUMKIT_VIEW where propinsi = 'Aceh'")
rumkit_summary.show()


rumkit_summary.write.format("mongodb").mode("overwrite").option("database", "PU_BIG_DATA").option("collection", "rumkit_aceh").save()
