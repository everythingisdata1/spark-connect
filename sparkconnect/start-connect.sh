#!/bin/bash
set -e

echo "Starting Spark Connect Server..."

$SPARK_HOME/sbin/start-connect-server.sh \
  --host 0.0.0.0 \
  --port 15002 \
  --conf spark.sql.warehouse.dir=/tmp/spark-warehouse \
  --conf spark.ui.enabled=true

# Keep container alive
tail -f /dev/null
