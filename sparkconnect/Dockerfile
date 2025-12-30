FROM eclipse-temurin:17-jdk-jammy

ARG SPARK_VERSION=4.1.0
ARG HADOOP_VERSION=3

ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$SPARK_HOME/sbin:$PATH
ENV PYSPARK_PYTHON=python3

# System deps
RUN apt-get update && \
    apt-get install -y python3 python3-pip curl bash && \
    rm -rf /var/lib/apt/lists/*

# Copy and extract Spark
COPY spark-4.1.0-bin-hadoop3.tgz /tmp/

RUN mkdir -p /opt && \
    tar -xzf /tmp/spark-4.1.0-bin-hadoop3.tgz -C /opt && \
    mv /opt/spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION} ${SPARK_HOME} && \
    rm /tmp/spark-4.1.0-bin-hadoop3.tgz

# Spark Connect port
EXPOSE 15002

# Copy start script
COPY start-connect.sh /start-connect.sh
RUN chmod +x /start-connect.sh

CMD ["/start-connect.sh"]
